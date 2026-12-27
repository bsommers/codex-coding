# Changes

## Unreleased

- Prefer uv in Python project guidance and use locked runs in the Python verification example.
- Fixed instruction discovery under symlinked directories, including macOS temporary folders.
- Make check targets now use the checkout’s .venv when available.

## 1.0.1

- Added `make install-uv` for per-user installation and `make install-system` for a shared Python environment.
- Documented offline installation, upgrades and removal.
- Added CI checks for both methods, reinstallation and preservation of unrelated executables.

## 1.0.0

Initial distribution with Python CLI, reversible installation, project and retrofit templates, Codex skills, versioned prompts, evidence-backed milestones, controlled Responses workflows and offline evaluation fixtures.
