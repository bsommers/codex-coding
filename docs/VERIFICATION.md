# Verification

Use `uv venv` if needed, then `uv pip install -e '.[dev]'`. Without uv, install development tools with `python3 -m pip install '.[dev]'` in an active virtual environment. Run `make verify` at the distribution root. The CLI equivalent is `codex-harness verify`. Each Make target has the same CLI name. See Makefile for categories. Inspect .harness/config.toml for exact arguments and rerun individual commands interactively for raw diagnostics. Logs retain outcome summaries only.

For a downstream Python project with a committed uv.lock, install uv locally and in CI, then append this table to .harness/config.toml after adding discoverable tests. For other environments, keep the existing test command.

```toml
[checks.unit]
command = ["uv", "run", "--locked", "python", "-m", "unittest", "discover", "-s", "tests"]
required = true
timeout_seconds = 120
```

Use an argument array without shell syntax. Verify that the suite discovers real tests. Run `codex-harness baseline` before changes. Each later verify reports failed checks that previously passed. Inspect baseline failures separately. Exit 124 indicates timeout, 125 pending setup and 127 unavailable or invalid. Optional checks become mandatory when listed by the selected milestone. Review behavioral acceptance manually before completion.

The acceptance map reports whether each milestone's listed checks and applicable required gates passed on this snapshot. A true value measures check coverage only. Confirm the assertions actually exercise the criterion and obtain any required external approvals before advancing state.
