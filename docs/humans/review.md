# Review and remediation

Open a fresh session with `codex-harness prompt review`. Compare behavior against the approved matrix. Store one finding in finding.json.

```json
{"id":"REV-001","severity":"high","location":"app.py:8","impact":"wrong total","evidence":"empty input gives one","remediation":"remove offset"}
```

Run `codex-harness review --add finding.json`. Expect open status. Reproduce, add a test, repair and have another engineer rerun it. Use `codex-harness review --resolve REV-001` only after confirmation. Inspect `codex-harness report` before release. Keep confidential findings out of public files.
