import json

from .context import inspect
from .templates import render
from .workspace import digest, read, safe, save, write

MANIFEST = "manifests/install.json"


def install(
    root, profile=None, apply=False, legacy=False, rollback=False, bootstrap=False
):
    history = read(root, MANIFEST, [])
    last = history[-1] if history else {}
    owned = last.get("owned", {}).copy()
    profile = profile or last.get("profile", "standard")
    inventory = last.get("inventory") or (inspect(root) if legacy else None)
    if rollback and not history:
        raise ValueError("nothing to roll back")
    desired = last["before"] if rollback else render(root, profile, inventory)
    bootstrap = bootstrap or last.get("bootstrap", False)
    if bootstrap and not rollback:
        desired = {("starter/" + k): v for k, v in desired.items()}
        desired["starter/.harness/config.toml"] = desired[
            "starter/.harness/config.toml"
        ].replace(json.dumps(root.name), '"starter"')
    changes = {}
    conflicts = []
    for name, body in desired.items():
        p = safe(root, name)
        old = p.read_text() if p.exists() else None
        if old == body:
            continue
        if (
            old is not None
            and owned.get(name) != digest(old)
            or old is None
            and name in owned
        ):
            conflicts.append(name)
            continue
        changes[name] = old
        if body is not None:
            owned[name] = digest(body)
    report = {
        "bootstrap": bootstrap,
        "changes": list(changes),
        "preserved": conflicts,
        "profile": profile,
        "applied": False,
        "next": "Reconcile preserved files, validate, then confirm scope and checks.",
    }
    if apply and rollback and conflicts:
        raise ValueError(f"rollback would overwrite edits: {conflicts}")
    if apply and changes:
        if not rollback:
            history.append(
                dict(
                    bootstrap=bootstrap,
                    before=changes,
                    owned=owned,
                    profile=profile,
                    inventory=inventory,
                )
            )
        else:
            history.pop()
        for name, old in changes.items():
            path = safe(root, name)
            if (path.read_text() if path.exists() else None) != old:
                raise ValueError("concurrent edit")
            if desired[name] is None:
                path.unlink()
            else:
                write(path, desired[name])
        save(root, MANIFEST, history)
        report["applied"] = True
    return report
