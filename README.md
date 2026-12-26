# Codex Engineering Harness

Turn a requirement into a tested milestone with a record another engineer can resume. Adopt the workflow in an empty directory, preserve an existing team's conventions, or document a legacy system before changing it. Python 3.11+ runs the core offline. The Responses runner is optional.

```sh
python3 -m pip install git+https://github.com/bsommers/codex-coding.git
codex-harness init demo
cd demo
codex-harness doctor
codex-harness verify
```

The first check verifies project structure. Add application tests before claiming product acceptance.

| Goal | Start here |
|---|---|
| Understand the lifecycle | [Methodology](docs/guides/methodology.md) |
| Create a project | [Quickstart](QUICKSTART.md) |
| Adopt in place | [Existing projects](docs/humans/existing-project.md) |
| Recover undocumented behavior | [Retrofit](docs/humans/retrofit.md) |
| Configure Codex | [Instructions and skills](docs/humans/codex-setup.md) |
| Run the Responses API | [Runner](docs/humans/api-setup.md) |
| Resume work | [Recovery](docs/humans/recovery.md) |
| Start an agent | [Agent entry point](docs/agents/START-HERE.md) |
| Set authority | [Governance](docs/GOVERNANCE.md) |
| Explore the distribution | [Documentation index](docs/INDEX.md) · [Examples](docs/tutorials/examples.md) · [Install](INSTALL.md) |

```mermaid
flowchart LR
 Discovery --> Architecture --> Planning --> Implementation --> Verification --> Review --> Hardening --> Release
 Verification -->|Failures| Implementation
 Review -->|Findings| Implementation
```

Use a trusted, single-writer checkout. Read the [security model](docs/SECURITY.md) before enabling automation or running commands from a repository. MIT licensed. Contributions welcome via [CONTRIBUTING.md](CONTRIBUTING.md).
