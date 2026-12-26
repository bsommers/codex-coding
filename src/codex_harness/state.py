import shutil
import subprocess

from .config import config
from .evidence import current
from .milestones import validate
from .workspace import fingerprint, read, safe, save, write

TRANSITIONS = {
    "Planned": ["Ready"],
    "Ready": ["InProgress"],
    "InProgress": ["Verifying", "Blocked"],
    "Verifying": ["InProgress", "Verified", "Blocked"],
    "Verified": ["Completed"],
    "Completed": ["Ready"],
    "Blocked": ["Ready"],
}


def status(root):
    order = validate(root)
    plan = read(root, "milestones.json")
    states = read(root, "state.json", {})
    stamp = fingerprint(root)
    required = [k for k, c in config(root)["checks"].items() if c.get("required", True)]
    done: set[str] = set()
    result = {}
    for k in order:
        m = plan[k]
        entry = states.get(k, {})
        phase = entry.get("phase", "Planned")
        if not set(m["dependencies"]) <= done:
            phase = "Planned"
        elif phase in ("Completed", "Verified") and not current(
            root, entry, stamp, m["checks"] + required
        ):
            phase = "Ready"
        if phase == "Completed":
            done.add(k)
        result[k] = phase
    git = (
        subprocess.run(
            ["git", "-C", str(root), "status", "--short"],
            capture_output=True,
            text=True,
        )
        if shutil.which("git")
        else None
    )
    return dict(
        phases=result,
        next=next((k for k in order if k not in done), None),
        git=git.stdout if git and not git.returncode else None,
        fingerprint=stamp,
        notes=safe(root, "docs/STATE.md").read_text(),
    )


def transition(root, key, phase, evidence=None, note=""):
    info = status(root)
    old = info["phases"][key]
    m = read(root, "milestones.json")[key]
    if phase not in TRANSITIONS[old] or any(
        info["phases"][k] != "Completed" for k in m["dependencies"]
    ):
        raise ValueError(f"{key} cannot enter {phase}")
    states = read(root, "state.json", {})
    entry = states.setdefault(key, m)
    if phase == "Verified" and not current(
        root,
        {"evidence": evidence},
        info["fingerprint"],
        m["checks"]
        + [k for k, c in config(root)["checks"].items() if c.get("required", True)],
    ):
        raise ValueError("missing passing evidence")
    if evidence:
        entry["evidence"] = evidence
    if phase == "Blocked":
        entry["blockers"].append(note)
    if note:
        entry["decisions"].append(note)
    if phase == "Completed":
        entry["remaining"] = []
        entry["files"] = (info["git"] or "").splitlines()
    entry["phase"] = phase
    save(root, "state.json", states)
    write(
        safe(root, "docs/STATE.md"),
        info["notes"] + f"\n- {key} {phase} {note} {entry.get('evidence', '')}\n",
    )
    return entry


def revalidate(root):
    """Refresh completed prerequisites only after rerunning their gates."""
    from .verification import verify

    states = read(root, "state.json", {})
    plan = read(root, "milestones.json")
    for key in validate(root):
        entry = states.get(key, {})
        if entry.get("phase") != "Completed":
            continue
        if (
            entry["acceptance"] != plan[key]["acceptance"]
            or entry["objective"] != plan[key]["objective"]
        ):
            raise ValueError("changed scope requires a new review")
        result = verify(root, key)
        if not result["passed"]:
            return result
        entry["evidence"] = result["record"]
        save(root, "state.json", states)
    return status(root)
