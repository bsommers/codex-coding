import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from codex_harness.instructions import discover
from codex_harness.metrics import metrics
from codex_harness.review import review
from codex_harness.workflows import effort


class Core(unittest.TestCase):
    def test_instruction_root_under_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d).resolve()
            (base / "real/project").mkdir(parents=True)
            (base / "alias").symlink_to(base / "real", target_is_directory=True)
            root = base / "alias/project"
            (root / "AGENTS.md").write_text("local")
            self.assertEqual(discover(root), {"AGENTS.md": "local"})
            with self.assertRaises(ValueError):
                discover(root, "..")

    def test_instruction_order(self):
        with (
            tempfile.TemporaryDirectory() as d,
            tempfile.TemporaryDirectory() as home,
            patch.dict(os.environ, CODEX_HOME=home),
        ):
            r = Path(d)
            (r / "service/api").mkdir(parents=True)
            (Path(home) / "AGENTS.md").write_text("personal")
            for n in [
                "AGENTS.md",
                "service/AGENTS.md",
                "service/AGENTS.override.md",
                "service/api/RULES",
            ]:
                (r / n).write_text(n)
            self.assertEqual(
                list(
                    discover(
                        r,
                        "service/api",
                        {"project_doc_fallback_filenames": ["RULES"]},
                        True,
                    ).values()
                ),
                [
                    "personal",
                    "AGENTS.md",
                    "service/AGENTS.override.md",
                    "service/api/RULES",
                ],
            )
            with self.assertRaises(ValueError):
                discover(r, settings={"project_doc_max_bytes": 1})

    def test_metrics(self):
        self.assertEqual(metrics([dict(accepted=1, criteria=2)])["acceptance"], 0.5)
        self.assertIsNone(metrics([])["recovery"])

    def test_effort(self):
        self.assertEqual(effort("architecture", {}), "high")
        with self.assertRaises(ValueError):
            effort("architecture", {"supported_efforts": ["low"]})

    def test_review(self):
        with tempfile.TemporaryDirectory() as d:
            r = Path(d)
            item = dict(
                id="REV-001",
                severity="high",
                location="main",
                impact="failure",
                evidence="case 1",
                remediation="guard",
            )
            review(r, item)
            with self.assertRaises(ValueError):
                review(r, item)
            self.assertEqual(
                review(r, resolve="REV-001")["REV-001"]["status"], "resolved"
            )
