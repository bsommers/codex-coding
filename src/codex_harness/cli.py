import argparse
import json
import shutil
import sys
from pathlib import Path

from .config import config
from .context import inspect
from .execution import run
from .install import install
from .instructions import discover
from .metrics import metrics
from .milestones import validate
from .policy import ownership
from .review import review
from .state import TRANSITIONS, status, transition
from .verification import verify
from .workflows import prompt
from .workspace import read, safe

GATES = "lint typecheck test-unit test-integration test-contract test-security test-e2e benchmark".split()


def parser():
    p = argparse.ArgumentParser(prog="codex-harness")
    sub = p.add_subparsers(dest="action", required=True)
    for name in (
        GATES
        + "init install upgrade rollback inspect retrofit bootstrap validate validate-plan validate-docs validate-instructions doctor status recover revalidate verify verify-harness baseline report review ownership metrics prompt run cancel transition".split()
    ):
        s = sub.add_parser(name)
        s.add_argument("--project", type=Path, default=Path.cwd())
        if name in (
            "init",
            "install",
            "upgrade",
            "rollback",
            "inspect",
            "retrofit",
            "bootstrap",
        ):
            s.add_argument("path", nargs="?", type=Path)
            s.add_argument("--profile", choices=["minimal", "standard", "advanced"])
            mode = s.add_mutually_exclusive_group()
            for flag in ("apply", "dry-run", "discover", "plan"):
                mode.add_argument("--" + flag, action="store_true")
        if name in ("run", "transition", "verify", "cancel"):
            s.add_argument("--milestone", required=name != "verify")
        if name == "run":
            s.add_argument(
                "--mode", choices=["propose", "isolated", "direct"], default="propose"
            )
            s.add_argument("--file", dest="files", action="append", default=[])
            s.add_argument("--workflow", default="execution")
            s.add_argument("--resume", action="store_true")
            s.add_argument("--pause", action="store_true")
        if name == "transition":
            s.add_argument("phase", choices=list(TRANSITIONS))
            s.add_argument("--note", default="")
        if name == "validate-instructions":
            s.add_argument("--folder", default=".")
            s.add_argument("--personal", action="store_true")
        if name == "review":
            s.add_argument("--add", type=Path)
            s.add_argument("--resolve")
        if name in ("ownership", "metrics", "prompt"):
            s.add_argument("input")
    return p


def dispatch(a):
    root = (getattr(a, "path", None) or a.project).resolve()
    act = a.action
    if act == "prompt":
        return prompt(a.input)
    if act in ("ownership", "metrics"):
        return (ownership if act == "ownership" else metrics)(
            json.loads(Path(a.input).read_text())
        )
    if act == "init":
        if root.exists() and any(p.name != ".git" for p in root.iterdir()):
            raise ValueError("use install for existing projects")
        if not a.dry_run:
            root.mkdir(parents=True, exist_ok=True)
    elif not root.is_dir():
        raise ValueError("missing project")
    if act == "inspect":
        return dict(inspect(root), adoption=install(root, a.profile))
    if act in ("init", "install", "upgrade", "retrofit", "rollback", "bootstrap"):
        if a.discover:
            return inspect(root)
        result = install(
            root,
            a.profile,
            a.apply or (act == "init" and not a.dry_run),
            act == "retrofit",
            act == "rollback",
            act == "bootstrap",
        )
        if act == "retrofit":
            result.update(
                inventory=inspect(root),
                stages=[
                    "inventory",
                    "baseline",
                    "reconstruct",
                    "gaps",
                    "characterize",
                    "govern",
                    "adopt",
                    "modernize",
                ],
            )
        if result["applied"] and act != "rollback":
            result["order"] = validate(
                root / "starter" if result["bootstrap"] else root
            )
        return result
    if act == "doctor":
        return dict(
            python=sys.version,
            git=shutil.which("git"),
            bubblewrap=shutil.which("bwrap"),
            checks=list(config(root)["checks"]),
            order=validate(root),
        )
    if act == "validate-instructions":
        return {
            k: len(v.encode())
            for k, v in discover(
                root, a.folder, config(root).get("instructions"), a.personal
            ).items()
        }
    if act.startswith("validate"):
        return validate(root)
    if act in ("status", "recover"):
        return status(root)
    if act == "revalidate":
        from .state import revalidate

        return revalidate(root)
    if act == "review":
        return review(root, json.loads(a.add.read_text()) if a.add else None, a.resolve)
    if act == "report":
        return dict(
            status=status(root),
            records=read(root, "state.json", {}),
            reviews=review(root),
            evidence=[x.name for x in (root / ".harness/evidence").glob("*.json")],
        )
    if act == "run":
        return run(
            root,
            a.milestone,
            a.files,
            a.mode,
            resume=a.resume,
            pause=a.pause,
            workflow=a.workflow,
        )
    if act == "cancel":
        if a.milestone not in validate(root):
            raise ValueError("unknown milestone")
        safe(root, f".harness/runs/{a.milestone}.json").unlink()
        return "cancelled"
    if act == "transition":
        if a.phase == "Verified":
            if status(root)["phases"][a.milestone] != "Verifying":
                raise ValueError("enter Verifying first")
            result = verify(root, a.milestone)
            if not result["passed"]:
                return result
            return transition(root, a.milestone, a.phase, result["record"], a.note)
        return transition(root, a.milestone, a.phase, note=a.note)
    return verify(
        root,
        getattr(a, "milestone", None),
        act if act in GATES else None,
        baseline=act == "baseline",
    )


def main():
    try:
        result = dispatch(parser().parse_args())
        print(result if isinstance(result, str) else json.dumps(result, indent=2))
        if isinstance(result, dict) and (
            result.get("passed") is False
            or (result["checks"] if isinstance(result.get("checks"), dict) else {}).get(
                "passed"
            )
            is False
        ):
            sys.exit(1)
    except (ValueError, OSError, TypeError, KeyError, AttributeError) as e:
        sys.exit(f"harness: {e}")


if __name__ == "__main__":
    main()
