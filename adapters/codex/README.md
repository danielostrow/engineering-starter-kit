# Optional Codex adapter

The role TOML files here package the portable role cards for Codex. From the kit root, point the installer at the root of a separate Git checkout you control on a feature branch:

```sh
python3 adapters/codex/install_into_repo.py "/path/to/checkout"
python3 adapters/codex/install_into_repo.py "/path/to/checkout" --apply
git -C "/path/to/checkout" status --short
```

Preview first. It preserves existing instructions and config, refuses conflicting files, and never commits or pushes. It copies the team setup and tool map into the target, so use only information approved for that repository. Review the diff, then open a fresh Codex session in the target and use its copied kickoff. Set up connectors and credentials separately. The adapter is not needed for the runner-neutral workflow.
