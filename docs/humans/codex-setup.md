# Codex setup

In an installed project, review AGENTS.md and the skills under .agents/skills. Optionally copy selected guidance from templates/personal/AGENTS.md into your own ~/.codex/AGENTS.md after reviewing existing defaults. The installer never edits your home directory.

```sh
codex-harness validate-instructions --personal
codex-harness prompt discovery
```

Expect file sizes and a read-only discovery prompt. Paste the prompt into Codex, or ask it to use $project-discovery. Inspect the resulting evidence before approving architecture. With a service/api directory, repeat the first command with --folder service/api. The personal layer precedes repository, service and API rules. More specific rules take precedence. At each directory the harness selects the first nonempty AGENTS.override.md, AGENTS.md or configured fallback. The runner excludes personal files.

```toml
[instructions]
project_doc_fallback_filenames = ["TEAM.md"]
project_doc_max_bytes = 32768
```

These settings in .harness/config.toml control the harness. Shorten long instructions by linking specifications. Review [Codex instructions](https://developers.openai.com/codex/guides/agents-md/) and [skills](https://developers.openai.com/codex/skills/) when configuring the interactive client.
