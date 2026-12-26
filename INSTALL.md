# Installation and maintenance

Use Python 3.11 or later with pip and Git. On POSIX systems create an environment outside the target. On Windows activate the environment with Scripts/activate.

```sh
python3 -m venv env
. env/bin/activate
python -m pip install git+https://github.com/bsommers/codex-coding.git
codex-harness --help
```

Expect subcommands including init and inspect. From a local clone use `python -m pip install .`. For offline machines prepare a wheel on a connected builder with `python -m pip wheel . -w wheels`, then install with `python -m pip install --no-index --find-links wheels codex-harness`.

Save your working tree and local .harness records before upgrading. Install the new wheel, then preview and apply.

```sh
codex-harness upgrade demo --dry-run
codex-harness upgrade demo --apply
codex-harness validate --project demo
codex-harness rollback demo --dry-run
```

Only unchanged managed files are eligible for replacement. Inspect preserved conflicts manually. Use `codex-harness rollback demo --apply` to undo the last installation layer. Rollback refuses conflicting edits. Save newer work separately and restore the matching generated version first. Empty directories and runtime records can remain. Keep the manifest local. After cloning without it, existing files are treated as user-owned. Remove the tool with `python -m pip uninstall codex-harness`.

Minimal installs documents and checks. Standard also supplies skills. Advanced adds an ADR and GitHub workflow. Review workflow permissions before pushing. Personal defaults in templates/personal are opt-in.
