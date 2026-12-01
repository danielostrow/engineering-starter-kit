# Team setup

Fill this in once per shop. Use role handles or team aliases where possible. Use references to approved secret storage, never values. Leave optional tools N/A. Unset policy or access means the agent must not assume authority.

| Setting | Fill in |
|---|---|
| Team, product, current priority, out of scope | <TEAM_AND_SCOPE> |
| Accountable engineering owner and escalation route | <OWNER_AND_ROUTE> |
| Owners for coordination, engineering, QA, security, release, platform | <ROLE_OWNERS_OR_APPROVED_HANDLES> |
| Branch/merge policy and code ownership | <BRANCH_AND_CODE_OWNERSHIP_POLICY> |
| Tracker statuses and ticket claim process | <TRACKER> |
| Build, lint, unit, integration and UI test commands | <TEST_COMMANDS> |
| CI checks and merge method | <REQUIRED_CHECKS_AND_MERGE_POLICY> |
| Dev/staging/prod separation and disposable test assets | <ENVIRONMENTS> |
| Production release process, deploy/rollback authority and stop signals | <RELEASE_POLICY> |
| Database, migration registry and allowed recovery path | <DATA_POLICY> |
| Observability, incident channel and health thresholds | <OPERATIONS> |
| Rules for optional integrations (list services in TOOL-MAP.md) | <OPTIONAL_TOOL_POLICY_OR_NONE> |
| Privacy, retention, access, and secret-store references | <SECURITY_BOUNDARIES> |
| Budget, risk limits and WIP overrides | <LIMITS> |
| Which actions can run without per-action approval | <STANDING_AUTHORIZATION_OR_NONE> |

Assign a real decision owner for each permission. For every connected tool, document the environment, approved account, read/write scope and who's allowed to use it. An agent name is not a login, signer, or app connection.

For the service-to-tool mapping, use [TOOL-MAP.md](TOOL-MAP.md). Configure authorization and credential injection outside the kit as described in the [runner contract](docs/engineering-team/harness-contract.md). No secret values belong in either form.
