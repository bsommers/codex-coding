# Installation and maintenance

Choose one installation method. Both expose the same command without environment activation. Python 3.11 or newer is required.

## Per-user installation with uv

Install the published wheel directly. No Git checkout is needed.

```sh
uv tool install https://github.com/bsommers/codex-coding/releases/download/v1.0.1/codex_harness-1.0.1-py3-none-any.whl
codex-harness --help
```

If the command is missing, run `uv tool update-shell` and open a new terminal. For a local checkout use `make install-uv` or `uv tool install .`. To refresh a local build run `uv tool install --reinstall .`. For a newer release use its wheel URL with `uv tool install --reinstall`. Remove the tool with `uv tool uninstall codex-harness`.

## System-wide installation on Linux or macOS

From a trusted checkout containing scripts/install-system.sh, use a machine-wide Python with the venv module, pip, Make and sudo. Check that both your shell and sudo resolve Python 3.11+ and that all users can access the interpreter. Some Linux distributions package venv separately.

```sh
make install-system
/usr/local/bin/codex-harness --help
```

Make builds a wheel as your account. Only the installer uses sudo. It creates a dedicated environment in `/usr/local/lib/codex-harness` and links the executable into /usr/local/bin. Keep /usr/local/bin on PATH. Run the CLI as your normal account. The installer refuses to overwrite an unrelated executable or unmanaged environment. Rerun the same Make target from an updated checkout to upgrade. The existing environment retains its Python interpreter.

For a writable custom prefix without sudo, run `make install-system SUDO= PREFIX="$HOME/.local"` and add its bin directory to PATH. To remove a shared installation, first check that the link points to the dedicated environment and that the .harness-install marker exists. Remove only that link and the dedicated environment. Project files are independent.

## Offline and pip installation

Download the [release wheel](https://github.com/bsommers/codex-coding/releases/tag/v1.0.1) or build one with `python3 -m pip wheel --no-deps . -w wheels` on a connected machine. Transfer the wheel to the target. Choose one of the following commands in the wheel directory. The shared option also needs the installer script from this checkout and a Python with bundled pip support.

```sh
uv tool install --offline ./codex_harness-1.0.1-py3-none-any.whl
# Alternatively, for a shared installation
sudo /path/to/scripts/install-system.sh ./codex_harness-1.0.1-py3-none-any.whl
```

For conventional pip installation in an activated virtual environment, use `python -m pip install ./codex_harness-1.0.1-py3-none-any.whl` or `python -m pip install .` from a clone.

## Verify the installation

From a writable directory outside the checkout, run the [quickstart](QUICKSTART.md). Expect a passing structure check. If multiple installations exist, use `command -v codex-harness` to see which one your shell selects.

## Upgrade or roll back a project

Save your working tree and local .harness records before upgrading. Install the new wheel, then preview and apply.

```sh
codex-harness upgrade demo --dry-run
codex-harness upgrade demo --apply
codex-harness validate --project demo
codex-harness rollback demo --dry-run
```

Only unchanged managed files are eligible for replacement. Inspect preserved conflicts manually. Use `codex-harness rollback demo --apply` to undo the last installation layer. Rollback refuses conflicting edits. Save newer work separately and restore the matching generated version first. Empty directories and runtime records can remain. Keep the manifest local. After cloning without it, existing files are treated as user-owned.

Minimal installs documents and checks. Standard also supplies skills. Advanced adds an ADR and GitHub workflow. Review workflow permissions before pushing. Personal defaults in templates/personal are opt-in.
