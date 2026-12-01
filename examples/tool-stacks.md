# Example tool stacks

Neither stack is required or wired up. Add only the products your team actually uses to [TOOL-MAP.md](../TOOL-MAP.md). Keep account names, secrets and production identifiers out of this example.

## Recommended starter stack

| Job | Suggested tool | What it owns |
|---|---|---|
| Track work | [Jira](https://support.atlassian.com/jira-software-cloud/docs/configure-development-tools/) | Ticket, owner, acceptance criteria and status |
| Store and review code | [GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) | Repositories, PRs, review history and protected branches |
| Run PR checks | GitHub Actions | Unit, integration and other required checks tied to the reviewed revision |
| Build and deploy Workers | [Cloudflare Workers Builds](https://developers.cloudflare.com/workers/ci-cd/) | Build, preview and deploy Workers from Git. Keep one release path per service and explicitly separate preview/staging from production. |
| Customer billing | Stripe, if needed | Start in a sandbox; no billing connector is needed for an ordinary code pilot |
| Credentials | An approved vault or provider-managed secrets | Scoped credentials delivered through the harness, not agent instructions |

For a Worker app, I'd use GitHub Actions for required PR checks and Workers Builds for delivery. Use whichever path you actually enforce for releases; don’t set up two deployers for the same production target. For a non-Workers app, keep the host and deployment system that fit it.

## Reference stack

An optional example for an analytics platform. It shows how the same operating model works with a different repository, data and integration stack.

| Job | Reference stack |
|---|---|
| Work tracking | Jira |
| Source control and review | GitLab, with merge requests |
| Build, release and hosting | Cloudflare Workers Builds, Workers and Pages |
| Transactional data | PlanetScale Postgres |
| Analytics | ClickHouse |
| Streaming and queues | Confluent and Cloudflare Queues |
| Observability | Grafana Cloud and Cloudflare observability |
| Customer billing | Stripe |
| Integration connections | Nango |
| Transactional email | Resend |
| Design | Figma |

The key difference: the recommended example uses **GitHub**; the analytics example uses **GitLab**. The same roles, review rules and handoff formats work with either.
