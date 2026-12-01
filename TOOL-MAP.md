# Tool map: fill this in first

**List your actual tools below.** This is the single source of truth for which services the team and its agents may use. The [recommended starter stack](examples/tool-stacks.md#recommended-starter-stack) and [reference stack](examples/tool-stacks.md#reference-stack) are references, not defaults or permission grants.

1. Replace every `FILL` cell for active rows. Use `Disabled` when a tool is not needed or not connected. Start with the tracker, repository, and disposable test environment.
2. For each active row, give the exact target and, when available, the connector/action name your runner uses. Add separate rows when staging and production have different targets or permissions.
3. Name the actual access owner, allowed actions and approval requirements. Verify access before relying on a tool. **Do not paste API keys, passwords, tokens, or connection strings here.** Your runner, CI, or vault supplies credentials outside the kit.

| Capability | When needed | **Your service and exact target** | **Your connector/action, access owner and permission** |
|---|---|---|---|
| Work tracking | First ticket | FILL: provider and project key | FILL: connector and owner; read, claim, update as allowed |
| Source control | First ticket | FILL: provider, org/repo and default branch | FILL: connector and owner; read, feature branch and draft PR as allowed |
| Build and test | First ticket | FILL: disposable workspace and test commands | FILL: runner and owner; approved tests on synthetic fixtures |
| PR checks and artifacts | Before shared merge | FILL: CI provider, workflows and required check names | FILL: actor and scope; report checks, protect default branch |
| Deploy and infrastructure | Before release | FILL: provider, staging and production targets | FILL: release owner, exact promotion action and approval |
| Observability | Before production verification | FILL: health dashboard and deployment evidence | FILL: read-only signals and access owner |
| Database and migrations | When applicable | FILL: engine, environment and migration path | FILL: read scope, migration owner and approval |
| Customer billing | Only for billing work | FILL: sandbox target, or Disabled | FILL: separate sandbox and live access; live money actions need authorization |
| Secrets and identity | When using credentialed tools | FILL: vault or workload identity reference | FILL: access owner and scoped injection method; no values |
| Other tools | As needed | FILL: design, docs, messaging, queues, email or integrations | FILL: owner and exact allowed actions, or Disabled |

**Sample row (fictional):** Work tracking → Jira, project `ENG` → Jira connector, Engineering Manager → read issues and update assigned tickets only; no admin access. The example `ENG` key is not part of your setup.

Missing or disabled tools stay unavailable. Do not silently use another account or service. See the [runner contract](docs/engineering-team/harness-contract.md).
