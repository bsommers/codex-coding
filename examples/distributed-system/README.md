# distributed-system

From the distribution root, use a fresh demo directory.

```sh
cp -R examples/distributed-system demo
codex-harness install demo --apply
codex-harness verify --project demo
```

Expect structure to pass. Compare event fields to consumer requirements before changing either service.
