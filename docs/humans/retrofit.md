# Legacy adoption

Work in a backed-up branch. Capture existing test results before installing anything.

```sh
codex-harness retrofit legacy --discover
codex-harness retrofit legacy --plan
codex-harness retrofit legacy --apply
cd legacy
codex-harness baseline
```

Inspect docs/RETROFIT.md. Confirm inferred interfaces with maintainers. Document the observed build, dependencies and failures. Replace @pending in .harness/config.toml with a characterization test command. Capture normal, empty and error inputs. Re-run baseline after mapping the check, before changing code. Existing failures remain in .harness/baseline. Compare results with `codex-harness verify --milestone M03`. Resolve unknown requirements before modernizing one boundary at a time. See [rollback](../../INSTALL.md).
