# Engineering operating playbook

| Role | Owns | Boundaries |
|---|---|---|
| Accountable human | Strategy, scope, budget, risk and exceptions | Defines approval and escalation |
| Engineering Coordinator | Intake, decisions, budget visibility, readbacks and status | No approvals on behalf of the owner |
| Engineering Manager | Specs, claims, WIP, assignments, handoffs and authorized merge order | Does not override independent reviews |
| Implementation Engineer | Scoped implementation, tests and draft changes | No self-approval or protected-branch push |
| QA & Code Reviewer | Independent correctness, verification and staging journey checks | Must not author what they review |
| Security & Compliance Reviewer | Independent defensive review for access, privacy, secrets and data handling | Escalates to accountable owner; no implementation or control overrides |
| Release & Reliability Engineer | Authorized release, serving evidence and incident handoff | Stops on unknown state; no self-authorized recovery |
| Platform Engineer | Approved CI, environments, infrastructure and migration-tooling changes | Draft changes only by default; not a substitute approver |

## Delivery loop

1. **Intake → Ready:** Check for duplicates, existing work, dependencies and verified owner. Write requirement → scope → cost → timeline → approval → build. Capture expected user outcome, measurable acceptance, and exclusions.
2. **Ready → In Progress:** Claim in tracker as authorized. Use one ticket and named branch/worktree; pin base revision. Smaller jobs stay in one session. Use parallel agents only for independent scopes with separate ownership and no overlapping edits.
3. **In Review:** Capture the exact PR/MR revision and a reproducible test result. Run correctness and defensive security reviews independently when needed, without sharing preliminary verdicts. Record reviewer, finding, check, evidence and verdict (PASS/ACK or HOLD). Conditional pass is not release clearance. Refresh verdicts when head changes.
4. **Staging → Approved for Release:** Test the real entry point with disposable fixtures; record failure-path checks, migration/recovery readiness, and approvals. Protect branch and CI gates. An authenticated human or service identity is required where enforced; role instructions do not provide either.
5. **Release → Verified → Done:** Run the authorized pipeline, record artifact/revision/target, and verify serving version and smoke outcomes. Check impacted dependencies. Hold if production state or write outcome is unknown; do not blindly retry. If not shipped by design, label the actual acceptance state rather than calling it live.

Default WIP: 1 open decision; 4 priorities and 6 active tickets team-wide; 2 implementation tickets per implementer; 8 reviews per reviewer; 2 platform PRs within team WIP; 1 release and 1 migration in flight. Lower caps if testing or review is congested. A blocked item needs an owner and a next step, not constant polling.

For a takeover, find the authoritative ticket, branch and owner. Compare prior local work against current main; recover only approved changes and rebuild missing work. Rerun acceptance checks, and publish a draft only if authorized. Handoffs must be reproducible without access to a previous chat or laptop. See [templates](templates.md).
