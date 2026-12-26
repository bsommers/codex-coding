import sys
import tempfile
import unittest
from pathlib import Path

from codex_harness.install import install
from codex_harness.milestones import validate
from codex_harness.state import revalidate, status, transition
from codex_harness.verification import verify
from codex_harness.workspace import read, save


class Project(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.r = Path(tmp.name)

    def test_install(self):
        r = self.r
        (r / "AGENTS.md").write_text("custom")
        self.assertIn("AGENTS.md", install(r)["preserved"])
        self.assertFalse((r / "docs").exists())
        install(r, "minimal", True)
        self.assertFalse(install(r, apply=True)["changes"])
        install(r, "standard", True)
        self.assertTrue((r / ".agents/skills/verification/SKILL.md").exists())
        install(r, apply=True, rollback=True)
        self.assertEqual((r / "AGENTS.md").read_text(), "custom")
        (r / "docs/SPEC.md").write_text("edited")
        self.assertIn("docs/SPEC.md", install(r, apply=True)["preserved"])
        with self.assertRaises(ValueError):
            install(r, apply=True, rollback=True)
        self.assertEqual((r / "docs/SPEC.md").read_text(), "edited")

    def test_retrofit(self):
        r = self.r
        install(r, apply=True, legacy=True)
        self.assertEqual(validate(r)[-1], "M03")
        self.assertFalse(verify(r, "M03")["passed"])
        self.assertFalse(install(r, apply=True, legacy=True)["changes"])

    def test_state(self):
        r = self.r
        install(r, apply=True)
        with self.assertRaises(ValueError):
            transition(r, "M02", "Ready")
        for phase in ["Ready", "InProgress", "Verifying"]:
            transition(r, "M01", phase)
        transition(r, "M01", "Verified", verify(r)["record"])
        transition(r, "M01", "Completed")
        self.assertEqual(status(r)["next"], "M02")
        (r / "x").write_text("changed")
        self.assertEqual(status(r)["next"], "M01")
        self.assertEqual(revalidate(r)["next"], "M02")

    def test_invalid(self):
        r = self.r
        install(r, apply=True)
        plan = read(r, "milestones.json")
        plan["M01"]["dependencies"] = ["M02"]
        save(r, "milestones.json", plan)
        with self.assertRaises(ValueError):
            validate(r)

    def test_failures(self):
        r = self.r
        install(r, apply=True)
        p = r / ".harness/config.toml"
        base = p.read_text()
        for cmd in [
            ["missing-command-xyz"],
            [sys.executable, "-c", "exit(3)"],
            [sys.executable, "-c", "import time;time.sleep(1)"],
        ]:
            p.write_text(
                base + f"\n[checks.unit]\ncommand = {cmd!r}\ntimeout_seconds=0.05\n"
            )
            self.assertFalse(verify(r)["passed"])
