# Operations

Use one branch and checkout per writer. Back up local .harness records separately from tracked configuration. On interruption run `codex-harness recover`, inspect the diff and last evidence, and compare docs/STATE.md to machine phases. Revalidate completed prerequisites after source changes. Review partial writes against the backup before retrying. For a release, run the offline suite, install a wheel in an empty environment, test all examples, review the staged content and wait for CI. Only an authorized maintainer can publish.
