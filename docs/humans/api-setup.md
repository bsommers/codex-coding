# Controlled Responses runs

For an operator with approved API spend, a trusted project and an authorized file list. Set OPENAI_API_KEY through your environment's secret manager. Inspect the model in .harness/config.toml and confirm account access. Never put the key in that file. Run from the project directory with an approved M01 task.

```sh
codex-harness validate-instructions
codex-harness run --milestone M01 --file app.py
codex-harness run --mode isolated --milestone M01 --file app.py
codex-harness run --mode direct --milestone M01 --file app.py
```

The commands are separate examples. Each makes billable requests. Proposal returns a report and diff. Isolated also runs checks in a temporary copy. Direct authorizes replacing listed files after staged gates pass. Repeat --file for each permitted input and output. Use --workflow architecture for a design task in proposal mode. No push or deployment tool exists.

The client sends milestone data, applicable project instructions and selected file contents. Other documents named by a prompt are not loaded implicitly. Include essential constraints in the milestone. The model can request full text replacements and, outside proposal mode, verification. The host returns summaries and caps turns, tool calls and output. Check the diff and run local verification after review. Filtered evidence does not complete the milestone.

Override settings inside the existing runner table, then add the effort table.

```toml
[runner]
model = "gpt-5"
max_turns = 4
supported_efforts = ["low", "medium", "high"]

[runner.effort]
execution = "medium"
architecture = "high"
```

If rejected, confirm model access, reasoning and function support. Use low for boilerplate, medium for routine implementation, high for debugging, distributed work, concurrency, architecture, security and review. See [security](../SECURITY.md), [recovery](recovery.md) and the [function calling guide](https://developers.openai.com/api/docs/guides/function-calling/).

Omit --file for milestone analysis with the root instructions and no replacement authority. In isolated and direct modes this still authorizes running the configured checks.
