import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from codex_harness.execution import run
from codex_harness.install import install
from codex_harness.workspace import fingerprint


def final():
    return json.loads(
        (Path(__file__).parents[1] / "fixtures/response.json").read_text()
    )


def call(name="replace_file", **args):
    return dict(
        type="function_call", name=name, arguments=json.dumps(args), call_id="one"
    )


class Runner(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.r = Path(tmp.name)
        install(self.r, apply=True)
        self.args = (self.r, "M01", ["src/app.py"])
        self.change = call(path="src/app.py", content="print(2)\n")

    def test_modes(self):
        for mode in ["propose", "isolated", "direct"]:
            before = fingerprint(self.r)
            calls = [self.change]
            if mode != "propose":
                calls.append(call("verify"))
            replies = iter([dict(output=calls), final()])

            def transport(payload):
                if len(payload["input"]) > 1:
                    self.assertEqual(
                        payload["input"][-1]["type"], "function_call_output"
                    )
                return next(replies)

            out = run(*self.args, mode, transport)
            self.assertIn("+print(2)", out["diff"])
            self.assertEqual(before == fingerprint(self.r), mode != "direct")
        self.assertEqual((self.r / "src/app.py").read_text(), "print(2)\n")

    def test_resume(self):
        run(*self.args, "direct", lambda p: dict(output=[self.change]), pause=True)
        self.assertFalse((self.r / "src/app.py").exists())
        self.assertTrue(
            run(*self.args, "direct", lambda p: final(), resume=True)["applied"]
        )

    def test_denied(self):
        for c in [call("shell"), call("verify"), call(path="other.py", content="x")]:
            with self.assertRaises(ValueError):
                run(*self.args, transport=lambda p: dict(output=[c]))

    def test_concurrent(self):
        def transport(payload):
            (self.r / "other").write_text("edit")
            return final()

        with self.assertRaises(ValueError):
            run(*self.args, "direct", transport)

    def test_filtered(self):
        (self.r / "secrets").mkdir()
        (self.r / "secrets/password").write_text("private")
        (self.r / ".env").write_text("private")

        def check(root, *args, **kwargs):
            self.assertFalse((root / ".env").exists() or (root / "secrets").exists())
            return {"passed": False}

        replies = iter([dict(output=[self.change]), final()])
        with patch("codex_harness.execution.verify", check):
            self.assertFalse(
                run(*self.args, "direct", lambda p: next(replies))["applied"]
            )
        self.assertFalse((self.r / "src/app.py").exists())

    def test_read_only_proposal(self):
        def transport(payload):
            self.assertEqual(payload["tools"], [])
            self.assertIn("AGENTS.md", payload["input"][0]["content"])
            return final()

        self.assertEqual(run(self.r, "M01", [], transport=transport)["diff"], "")
