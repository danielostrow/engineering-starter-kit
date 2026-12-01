# Engineering Starter Kit

A runner-neutral operating model for an engineering team: seven role cards, intake and delivery rules, independent review, release verification, and reusable handoff templates. No keys, connected accounts, deployment scripts, or application code are bundled.

## Set it up

1. **List your actual tools in [TOOL-MAP.md](TOOL-MAP.md).** Replace the FILL cells and mark unused tools Disabled. See the [recommended stack and reference stack](examples/tool-stacks.md) for ideas, not requirements. Fill in [TEAM-SETUP.md](TEAM-SETUP.md) separately for ownership and approval rules.
2. Start with **one repo, one tracker, and a disposable way to build and test**. Add CI, hosting, and observability before a managed release. Add billing only if the work involves billing. Leave unused services off.
3. Configure credentials, connectors, and enforcement **outside the kit** in your harness, CI, or secret manager. See the [runner contract](docs/engineering-team/harness-contract.md) for what the kit expects.
4. Give your runner the [project instructions](PROJECT-INSTRUCTIONS.txt), [working agreement](AGENTS.md), completed setup, tool map, and [playbook](docs/engineering-team/playbook.md). Start with [KICKOFF.md](KICKOFF.md) and one approved ticket. Use [role cards](roles/README.md) for delegated work.

## Pick any runner

Use Codex, Claude, Grok, a local model, or a mix. The core is Markdown and does not require agent spawning, MCP, or a specific filename convention. If your runner cannot read files, supply the relevant text. If it cannot delegate, start separate reviewer sessions or use human reviewers. If it cannot use a tool, have an approved operator take that step. No runner should pretend it did work it could not do.

The [optional Codex adapter](adapters/codex/README.md) packages the same roles in a format Codex can load. Other runners do not need that folder. See the [templates](docs/engineering-team/templates.md) for intake, reviews, handoffs, and release receipts.
