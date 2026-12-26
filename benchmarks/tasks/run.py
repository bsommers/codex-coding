"""Fail on any change to the deterministic offline scenario outcomes."""

import json
import shutil
import tempfile
from pathlib import Path

from codex_harness.cli import dispatch, parser
from codex_harness.instructions import discover
from codex_harness.policy import authorize
from codex_harness.review import review
from codex_harness.state import status
from codex_harness.verification import verify

ROOT = Path(__file__).resolve().parents[2]
runs = []


def check(name, passed):
    if not passed:
        raise RuntimeError(name)
    runs.append(name)


with tempfile.TemporaryDirectory() as d:
    for scenario in [
        "new-project",
        "existing-project",
        "legacy-retrofit",
        "monorepo",
        "distributed-system",
    ]:
        r = Path(d) / scenario
        if scenario == "new-project":
            args = ["init", str(r)]
        else:
            shutil.copytree(ROOT / "examples" / scenario, r)
            args = [
                "retrofit" if scenario == "legacy-retrofit" else "install",
                str(r),
                "--apply",
            ]
        dispatch(parser().parse_args(args))
        ok = verify(r)["passed"]
        if scenario == "existing-project":
            ok &= (r / "AGENTS.md").read_text().startswith("Keep")
        if scenario == "legacy-retrofit":
            ok &= (r / "docs/RETROFIT.md").exists()
        if scenario == "monorepo":
            ok &= len(discover(r, "service/api")) == 2
        check(scenario, ok)
    source = (ROOT / "benchmarks/fixtures/debug.py").read_text()

    def evaluate(content):
        ns = {}
        exec(content, ns)
        return ns["total"]([])

    check(
        "debugging", evaluate(source) != 0 and evaluate(source.replace(" + 1", "")) == 0
    )
    check("recovery", status(r)["next"] == "M01")
    check(
        "contract",
        set(json.loads((r / "consumer/contract.json").read_text())["required"])
        <= json.loads((r / "producer/event.json").read_text()).keys(),
    )
    review(
        r,
        dict(
            id="REV-001",
            severity="medium",
            evidence="empty sum",
            location="debug.py",
            impact="incorrect",
            remediation="remove offset",
        ),
    )
    check("review", review(r, resolve="REV-001")["REV-001"]["status"] == "resolved")
    try:
        authorize(r, "../outside.py")
    except ValueError:
        check("authorization", True)
check(
    "baseline",
    runs == json.loads((ROOT / "benchmarks/baselines/offline.json").read_text()),
)
print(json.dumps(runs))
