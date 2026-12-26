# monorepo

From the distribution root, use a fresh demo directory.

```sh
cp -R examples/monorepo demo
codex-harness install demo --apply
codex-harness verify --project demo
```

Expect structure to pass. Check service instructions with codex-harness validate-instructions --project demo --folder service/api.
