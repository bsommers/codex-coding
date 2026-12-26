# First verified project

[Install the CLI](INSTALL.md), then use an unused directory.

```sh
codex-harness init demo
cd demo
codex-harness doctor
codex-harness validate
codex-harness status
codex-harness verify
```

Expect M01 followed by M02 and a passing structure result with a local evidence path. Missing Git or Bubblewrap does not prevent structure validation. Read docs/SPEC.md and replace the initial goals with your own measurable requirements. Follow the [daily workflow](docs/humans/daily-workflow.md). If demo already has files use [adoption](docs/humans/existing-project.md). See [maintenance](INSTALL.md) for rollback.
