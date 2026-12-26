# Extended tasks

Agree on an end condition and cost budget first. Where supported, issue `/goal Verify the approved inventory and plan, record evidence and stop before changing product behavior`. Use one milestone per runner invocation. Run `codex-harness status` between slices. Pause at the next tool batch with the following billable command.

```sh
codex-harness run --mode direct --milestone M01 --file app.py --pause
```

Expect a paused result if tools are called. Interrupt with Ctrl-C. Only completed tool batches are checkpointed. Review checkpoints before [resuming](recovery.md). Turn limits apply per invocation. Enforce total spend separately.
