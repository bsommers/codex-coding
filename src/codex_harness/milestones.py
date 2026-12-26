import re

from .config import config
from .instructions import discover
from .templates import DOCS
from .workspace import read, safe

ID = r"\b(?:(?:N?FR|SEC|CON|AC|ADR|REV)-\d{3,}|M\d{2,})\b"


def validate(root):
    cfg = config(root)
    plan = read(root, "milestones.json")
    if not plan:
        raise ValueError("empty plan")
    if not discover(root, settings=cfg.get("instructions")):
        raise ValueError("missing instructions")
    docs = [safe(root, f"docs/{k}.md") for k in DOCS]
    docs.extend((root / "docs/adr").glob("*.md"))
    definitions = set()
    refs = set()
    for p in docs:
        body = safe(root, p.relative_to(root).as_posix()).read_text()
        if not body.strip():
            raise ValueError(f"empty {p}")
        refs.update(re.findall(ID, body))
        for key in re.findall("^(" + ID + ")", body, re.MULTILINE):
            if key in definitions:
                raise ValueError(f"duplicate {key}")
            definitions.add(key)
    if refs - definitions:
        raise ValueError(f"missing definitions {refs - definitions}")
    if {k for k in definitions if k.startswith("M")} != set(plan):
        raise ValueError("PLAN and milestones disagree")
    ordered = []

    def visit(key, path):
        if key in ordered:
            return
        if key in path or key not in plan:
            raise ValueError(f"invalid dependency {key}")
        m = plan[key]
        for field in ("checks", "acceptance", "dependencies", "deliverables"):
            values = m[field]
            if (
                not isinstance(values, list)
                or not all(isinstance(v, str) and v for v in values)
                or len(set(values)) != len(values)
            ):
                raise ValueError(f"invalid {field} in {key}")
        if (
            not re.fullmatch("M[0-9]{2,}", key)
            or key not in definitions
            or not m["objective"]
            or not m["scope"]
            or not m["deliverables"]
            or not m["acceptance"]
            or any(
                a not in definitions or not a.startswith("AC-") for a in m["acceptance"]
            )
            or not m["checks"]
            or set(m["checks"]) - cfg["checks"].keys()
        ):
            raise ValueError(f"invalid milestone {key}")
        for dep in m["dependencies"]:
            visit(dep, path + [key])
        ordered.append(key)

    for key in plan:
        visit(key, [])
    return ordered
