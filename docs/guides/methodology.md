# Engineering across sessions

A durable project record lets the next contributor challenge earlier claims. Keep stable rules in AGENTS.md, decisions in numbered ADRs, requirements in SPEC, boundaries in ARCHITECTURE, interfaces in CONTRACTS and measurable outcomes in ACCEPTANCE. PLAN describes intentions. STATE records observations.

1. Discover read-only. Reproduce the current build, inspect tests and list contradictions. Mark each statement as observed, inferred or confirmed.
2. Draw the smallest design satisfying confirmed goals. Map failure recovery, concurrency, resource limits, security and monitoring. Obtain approval before implementation.
3. Plan vertical slices with dependency IDs, owners, stop conditions, negative tests and an executable acceptance check. For example, verify duplicate delivery leaves exactly one stored event.
4. Implement the earliest ready slice within the approved scope. Keep unrelated edits intact.
5. Run gates and compare failures to the baseline. Repair regressions and repeat. Record the evidence even when blocked.
6. Ask a fresh reviewer to compare actual behavior with contracts. Assign each finding a reproducible case and owner.
7. Harden with regression tests and independent retesting. Review release evidence and seek separate publication approval.

Use prompts discovery and architecture together for analysis, planning for decomposition, execution for implementation, recovery for handoff and review for independent assessment. Avoid mixing design approval and changes in a single ambiguous request. Keep task prompts short and refer to the records. Change one variable per evaluation and keep the workload fixed.
