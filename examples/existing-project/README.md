# existing-project

From the distribution root, use a fresh demo directory.

```sh
cp -R examples/existing-project demo
codex-harness install demo --apply
codex-harness verify --project demo
```

Expect structure to pass. Compare the original and installed AGENTS.md.
