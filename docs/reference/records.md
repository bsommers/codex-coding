# Record formats

The configuration contains project.name, checks keyed by category, optional runner and instructions tables. The plan is a JSON object keyed by M plus two or more digits. Copy an existing milestone and update objective, scope, dependencies, deliverables, acceptance and checks. Update the corresponding PLAN and ACCEPTANCE declarations. Each ID starts a line once. Reference it later inside prose. Use FR, NFR, SEC, AC, CON, REV or ADR with a dash and at least three digits.

State is keyed by milestone. Evidence includes a snapshot hash, status, duration and exit per check. The fingerprint excludes runtime records, generated dependency trees, symlinks and docs/STATE.md. Manifests store previous managed versions for rollback. Keep all runtime files private. Use `codex-harness report` to inspect local state.
