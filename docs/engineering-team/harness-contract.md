# What belongs in the runner, not the kit

**The kit describes how the team works.** It provides roles, evidence formats, handoffs and approval points. The shop supplies the service map and policy. Its execution harness owns identity, credential storage, tool access, isolation and enforcement. That harness can be a CLI, an agent platform, CI, or a human-operated checklist.

| The kit specifies | The harness or approved operator enforces |
|---|---|
| Who should own a task and what proof to produce | Separate authenticated identities where required, permission scopes, action logs |
| Use a scoped checkout and test environment | Filesystem/network boundaries, branch protections, isolated dev/staging/prod |
| Limit writes and get approval for high-risk actions | Read-only tools by default, per-action allowlists and approval enforcement |
| Never put keys in task or agent context | OAuth, workload identity, CI secrets, or vault injection at execution time; short-lived scoped credentials when possible |
| Stop when a release outcome is unknown | Gate checks, target/revision binding, logs, and verified retry or recovery procedure |

Use approved, scoped identities per environment; prefer read-only access initially. Keep credential **values** out of this folder, Git, prompts, model-visible environment output, screenshots and logs. Store and rotate them in the shop's approved secret manager. Prefer letting a connector authenticate away from the model rather than placing tokens in the agent's shell. Do not copy personal or production credentials into a different runner. Confirm provider data handling before giving a hosted model access to private source.

## Minimum qualification

- In a disposable repo or nonproduction environment, prove the approved identity can read one ticket and its exact revision.
- Run a named test locally or in staging and record the result. If permitted, open a test draft on a designated branch and verify the evidence is accessible to the next operator.
- Confirm effective access and branch protections through provider settings or a disposable environment. Do not attempt prohibited actions on production to test permission boundaries.
- Before enabling a managed release, verify required checks, authorized approver identities, target separation, serving-version readback and recovery owner. Leave billing and production write tools disabled unless explicitly scoped.

One session can coordinate; independent review still needs separate reviewers or sessions on the exact revision. A simulated reviewer is advice, not an authenticated approval. If a capability is missing, stop that step and hand it to the documented owner.
