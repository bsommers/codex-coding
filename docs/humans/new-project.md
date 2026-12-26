# Start a project

Follow [Quickstart](../../QUICKSTART.md) with an empty target or freshly initialized Git repository. Use `codex-harness init services/billing --profile minimal` for a new component. Review parent rules before adding service instructions.

For a GitHub template copy, install the tool from that checkout and run `codex-harness bootstrap . --apply`. The starter/ subproject has separate configuration, skills and state. Keep the distribution for maintenance. Run `codex-harness validate --project starter` and expect two milestones. Roll back from the distribution root as described in [Install](../../INSTALL.md).
