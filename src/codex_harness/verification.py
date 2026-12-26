import os
import shutil
import signal
import subprocess
import time

from .config import config
from .evidence import record
from .milestones import validate
from .workspace import fingerprint, read


def execute(root, cmd, timeout, restricted=False):
    env = {
        "PATH": os.defpath if restricted else os.environ.get("PATH", os.defpath),
        "LANG": "C.UTF-8",
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    if restricted:
        if not shutil.which("bwrap"):
            raise OSError("Bubblewrap unavailable")
        args = [
            "bwrap",
            "--die-with-parent",
            "--unshare-all",
            "--new-session",
            "--ro-bind",
            "/usr",
            "/usr",
            "--dev",
            "/dev",
            "--proc",
            "/proc",
            "--tmpfs",
            "/tmp",
            "--ro-bind",
            str(root),
            "/work",
            "--chdir",
            "/work",
        ]
        for d in ("bin", "lib", "lib64"):
            if os.path.exists("/usr/" + d):
                args.extend(["--symlink", "usr/" + d, "/" + d])
        cmd = args + ["--"] + cmd
    p = subprocess.Popen(
        cmd,
        cwd=root,
        env=env,
        start_new_session=True,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        return p.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.wait()
        return 124


def verify(root, key=None, only=None, restricted=False, persist=True, baseline=False):
    cfg = config(root)
    stamp = fingerprint(root)
    plan = read(root, "milestones.json", {})
    mandatory = set(plan[key]["checks"]) if key else set()
    if mandatory - cfg["checks"].keys():
        raise ValueError("missing milestone checks")
    results = {}
    passed = True
    for name, c in cfg["checks"].items():
        if only and name != only:
            continue
        required = c.get("required", True) or name in mandatory or bool(only)
        start = time.monotonic()
        cmd = c["command"]
        try:
            if cmd == ["@validate"]:
                validate(root)
                code = 0
            elif cmd == ["@pending"]:
                code = 125
            else:
                code = execute(root, cmd, c.get("timeout_seconds", 60), restricted)
            summary = {0: "passed", 124: "timeout", 125: "pending configuration"}.get(
                code, "command failed"
            )
        except (OSError, ValueError, KeyError) as exc:
            code = 127
            summary = type(exc).__name__ + " unavailable or invalid"
        results[name] = dict(
            exit=code,
            summary=summary,
            seconds=time.monotonic() - start,
            required=required,
        )
        if required and code:
            passed = False
    passed = bool(results) and passed and stamp == fingerprint(root)
    acceptance = {}
    for mid, m in plan.items():
        if key and mid != key:
            continue
        gates = m["checks"]
        satisfied = (
            passed
            and bool(gates)
            and all(results.get(g, {}).get("exit") == 0 for g in gates)
        )
        acceptance[mid] = {criterion: satisfied for criterion in m["acceptance"]}
    report = dict(
        fingerprint=stamp, results=results, passed=passed, acceptance=acceptance
    )
    if persist:
        report["record"] = record(root, report, "baseline" if baseline else "evidence")
        if baseline:
            from .workspace import save

            save(root, "baseline/latest.json", report)
        else:
            previous = read(root, "baseline/latest.json", {}).get("results", {})
            report["regressions"] = [
                k
                for k, v in results.items()
                if v["exit"] and previous.get(k, {}).get("exit") == 0
            ]
    return report
