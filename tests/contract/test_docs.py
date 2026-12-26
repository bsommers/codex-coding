import re
import tempfile
import tomllib
import unittest
from pathlib import Path

from codex_harness.cli import parser
from codex_harness.install import install
from codex_harness.milestones import validate

R = Path(__file__).resolve().parents[2]


class Contract(unittest.TestCase):
    def test_assets(self):
        skills = list((R / "templates/skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 13)
        for p in skills:
            self.assertTrue(
                p.read_text().startswith(
                    "---\nname: " + p.parent.name + "\ndescription: "
                )
            )
        for p in (R / "prompts").glob("*.md"):
            self.assertIn("v1", p.read_text())
        for p in (R / "templates").rglob("*.toml"):
            tomllib.loads(p.read_text().replace("PROJECT_NAME", '"demo"'))

    def test_links(self):
        commands = parser()._subparsers._group_actions[0].choices
        for path in [*R.glob("*.md"), *(R / "docs").rglob("*.md")]:
            body = path.read_text()
            for link in re.findall(r"\]\(([^)#]+)", body):
                if "://" not in link:
                    self.assertTrue((path.parent / link).exists(), link)
            for command in re.findall(r"codex-harness ([a-z-]+)", body):
                self.assertIn(command, [*commands, "--help"])

    def test_ids(self):
        with tempfile.TemporaryDirectory() as d:
            r = Path(d)
            install(r, apply=True)
            p = r / "docs/SPEC.md"
            original = p.read_text()
            for bad in ["FR-001 duplicate", "See SEC-999"]:
                p.write_text(original + "\n" + bad)
                with self.assertRaises(ValueError):
                    validate(r)
