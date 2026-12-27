# Release work

The distribution includes adoption, runner, validation, review and benchmark workflows. The independent review identified checkpoint replay, verification exposure and stale prerequisite handling. The runner rebuilds requests from selected files, verifies inside the filtered copy and keeps its evidence separate from full local checks. Revalidate refreshes earlier gates. See CI for current release results. Live API calls require a separate usage budget.

The first public CI run passed on Python 3.11 through 3.14 including a real Bubblewrap check on Linux. Clean-clone testing exposed an upgrade path issue in GitHub template copies. Installation history now preserves the starter destination. A regression test exercises upgrades and rollback against a protected distribution skills directory.

Installation checks cover uv tool installation and a shared environment under a temporary prefix, including reinstallation and refusal to replace an unrelated executable. The system installer uses a dedicated environment to preserve OS-managed Python. Run tests/install.sh from the repository root with uv, pip and Make available.

Local macOS verification on Python 3.14 reproduced failures in the benchmark, unit, integration and end-to-end checks. Instruction discovery now resolves the project root before checking containment. The symlink regression failed before the fix and passed afterward, including rejection of parent traversal. All nine checks passed for AC-001 through AC-021 in the development environment. Make check targets use the checkout's .venv when present so child processes can import the installed package and find Ruff and mypy. Other platforms remain for CI.

Python bootstrap guidance now prefers uv across all three profiles while preserving existing project tooling. The profile regression failed before the change and passed afterward. A temporary project created with the refreshed CLI passed the locked unit check and failed after an incompatible manifest edit. All nine repository checks passed locally. Downstream projects still need to configure their own application checks and provision uv in CI when using the locked example.
