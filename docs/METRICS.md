# Evaluation

Run `make benchmark` for deterministic fixture assertions. Replay identical projects in clean directories for model comparisons. Fix the model, reasoning effort, prompt revision, milestone size, selected files and verification feedback, then vary only one factor. Save a JSON array like this to results.json for each group.

```json
[{"accepted":3,"criteria":4,"first_pass":0,"regressions":1,"scope_violations":0,"interventions":1,"findings":2,"repairs":1,"attempts":2,"tokens":600,"verified":1,"recovered":1,"interruptions":1,"seconds":30}]
```

Run `codex-harness metrics results.json`. Expect acceptance 0.75 and rework 0.5. One row represents one task. First pass is a binary outcome. Recovery and token cost divide by interruption and verified counts respectively. Undefined ratios are null. Use observed API usage, wall time and review records. Offline fixtures measure harness behavior only.
