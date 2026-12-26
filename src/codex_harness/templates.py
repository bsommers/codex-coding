import json
from pathlib import Path

BASE = Path(__file__).parent / "templates"
DOCS = {
    "INDEX": "Start with SPEC and CONTRACTS. Check PLAN, STATE and VERIFICATION before editing.",
    "SPEC": "FR-001 Inventory user goals and observable interfaces.\nNFR-001 Maintain repeatable offline verification.",
    "ARCHITECTURE": "Map inputs → components → storage → outputs. Identify concurrency, failures and alternatives.",
    "CONTRACTS": "CON-001 Preserve documented public behavior. List inputs, outputs, error cases and version policy.",
    "PLAN": "M01 Discover scope and baseline.\nM02 Agree on contracts and plan a tested vertical slice after M01.",
    "STATE": "Discovery pending. Record evidence, decisions, risks, blockers and next action.",
    "ACCEPTANCE": "AC-001 FR-001 Inventory documents exist and references resolve.\nAC-002 CON-001 Plan dependencies validate. Add product checks before implementation.",
    "SECURITY": "SEC-001 Keep secrets outside inputs. Map untrusted data, privilege boundaries and failure handling.",
    "GOVERNANCE": "Implement approved internal changes. Log tradeoffs. Ask before breaking contracts, publishing, deleting or deploying.",
    "VERIFICATION": "Run codex-harness verify after reviewing config. Structure checks cover scaffolding only. Add required behavior checks.",
}


def milestone(title, dependencies, criteria, checks):
    return dict(
        objective=title,
        scope=title,
        dependencies=dependencies,
        deliverables=[title],
        acceptance=criteria,
        checks=checks,
        files=[],
        decisions=[],
        blockers=[],
        limitations=[],
        remaining=[title],
    )


def render(root, profile, legacy=None):
    items = {
        "README.md": (BASE / "minimal/README.md").read_text(),
        "AGENTS.md": (BASE / "standard/AGENTS.md").read_text(),
        ".harness/config.toml": (BASE / "standard/config.toml")
        .read_text()
        .replace("PROJECT_NAME", json.dumps(root.name)),
        ".harness/.gitignore": "*\n!.gitignore\n!config.toml\n!milestones.json\n",
    }
    items.update({f"docs/{k}.md": f"# {k}\n\n{v}\n" for k, v in DOCS.items()})
    plan = {
        "M01": milestone("Inventory", [], ["AC-001"], ["structure"]),
        "M02": milestone("Plan", ["M01"], ["AC-002"], ["structure"]),
    }
    if profile != "minimal":
        for f in (BASE / "skills").glob("*/SKILL.md"):
            items[".agents/skills/" + f.parent.name + "/SKILL.md"] = f.read_text()
    if profile == "advanced":
        items["docs/adr/001.md"] = (BASE / "advanced/001.md").read_text()
        items[".github/workflows/harness.yml"] = (BASE / "ci/verify.yml").read_text()
    if legacy:
        items["docs/RETROFIT.md"] = (
            "Observed inventory\n\n"
            + json.dumps(legacy, indent=2)
            + "\nInferred: detected components may define external contracts.\nConfirmed: pending owner review.\nRecord failing cases with baseline before edits. Capture representative inputs, outputs and error cases in characterization tests. Modernize one boundary at a time after parity.\n"
        )
        items["docs/SPEC.md"] += (
            "\nObserved artifacts listed in RETROFIT.md. Inferred requirements require confirmation.\n"
        )
        items["docs/ARCHITECTURE.md"] += (
            "\nObserved component candidates: " + ", ".join(legacy["observed"]) + "\n"
        )
        plan["M03"] = milestone(
            "Confirm behavior and add characterization tests",
            ["M02"],
            ["AC-003"],
            ["characterization"],
        )
        items["docs/PLAN.md"] += "M03 Characterize behavior before modernization.\n"
        items["docs/ACCEPTANCE.md"] += (
            "AC-003 Existing behavior matches approved baseline fixtures.\n"
        )
        items[".harness/config.toml"] += (
            '\n[checks.characterization]\ncommand = ["@pending"]\nrequired = false\n'
        )
    items[".harness/milestones.json"] = json.dumps(plan, indent=2) + "\n"
    return items
