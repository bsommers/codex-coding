# Resume interrupted work

Run `codex-harness recover` and `git status --short` in the same checkout. Compare current evidence with docs/STATE.md. Resolve unexpected edits with their owners. Revalidate completed gates after drift. Missing evidence reopens work.

For a paused direct run, use the same milestone, files and workflow.

```sh
codex-harness run --mode direct --milestone M01 --file app.py --resume
```

Expect a new API request built from selected inputs and staged edits. If stale, inspect the local checkpoint and save needed work, then use `codex-harness cancel --milestone M01`. Cancellation discards the pending checkpoint only. To undo applied edits, review the diff and restore just those hunks from the known baseline.
