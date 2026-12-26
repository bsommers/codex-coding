# Release work

The distribution includes adoption, runner, validation, review and benchmark workflows. The independent review identified checkpoint replay, verification exposure and stale prerequisite handling. The runner rebuilds requests from selected files, verifies inside the filtered copy and keeps its evidence separate from full local checks. Revalidate refreshes earlier gates. See CI for current release results. Live API calls require a separate usage budget.

The first public CI run passed on Python 3.11 through 3.14 including a real Bubblewrap check on Linux. Clean-clone testing exposed an upgrade path issue in GitHub template copies. Installation history now preserves the starter destination. A regression test exercises upgrades and rollback against a protected distribution skills directory.

Installation checks cover uv tool installation and a shared environment under a temporary prefix, including reinstallation and refusal to replace an unrelated executable. The system installer uses a dedicated environment to preserve OS-managed Python. Run tests/install.sh from the repository root with uv, pip and Make available.
