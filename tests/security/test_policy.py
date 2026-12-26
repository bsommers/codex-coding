import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from codex_harness.install import install
from codex_harness.policy import authorize, clean, ownership
from codex_harness.verification import execute


class Security(unittest.TestCase):
    def test_paths(self):
        with tempfile.TemporaryDirectory() as d:
            r = Path(d)
            (r / "docs").symlink_to(r)
            with self.assertRaises(ValueError):
                install(r, apply=True)
            for n in [
                "../x.py",
                "/x.py",
                ".git/config",
                ".env",
                "AGENTS.md",
                "docs/x.py",
                "credentials/key.txt",
            ]:
                with self.assertRaises(ValueError):
                    authorize(r, n)

    def test_overlap(self):
        self.assertTrue(ownership({"a": ["src"], "b": ["tests"]}))
        with self.assertRaises(ValueError):
            ownership({"a": ["src"], "b": ["src/lib"]})

    def test_sensitive(self):
        with self.assertRaises(ValueError):
            clean("password=synthetic-value")

    def test_missing_isolation(self):
        with patch("shutil.which", return_value=None), self.assertRaises(OSError):
            execute(Path.cwd(), ["true"], 1, True)

    @unittest.skipUnless(os.getenv("HARNESS_SANDBOX_TEST"), "requires user namespaces")
    def test_sandbox(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(
                execute(
                    Path(d),
                    [
                        "python3",
                        "-c",
                        'import os; assert not os.access("/work",os.W_OK) and not os.path.exists("/home")',
                    ],
                    5,
                    True,
                ),
                0,
            )
