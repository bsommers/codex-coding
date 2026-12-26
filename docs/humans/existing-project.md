# Add to an existing repository

With a saved baseline and a trusted checkout, run from its parent.

```sh
codex-harness inspect app
codex-harness install app --dry-run
codex-harness install app --apply
codex-harness validate --project app
```

Review inventory signals and preserved paths. The installer leaves existing instructions and check configuration in place. Reconcile document IDs, milestone check names and policies manually if validation fails. Map the team's commands using [Verification](../VERIFICATION.md). Reapply to confirm no unexpected changes. See [maintenance](../../INSTALL.md) for undo.
