#!/usr/bin/env python3
"""Install only the starter's allowlisted files; preview unless --apply is supplied."""
import argparse
from pathlib import Path
import subprocess

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("checkout", type=Path)
p.add_argument("--apply", action="store_true")
a = p.parse_args()
adapter = Path(__file__).resolve().parent
src = adapter.parent.parent
dst = a.checkout.resolve()

def git(*args):
    return subprocess.run(["git", "-C", str(dst), *args],
                          capture_output=True, text=True)

root = git("rev-parse", "--show-toplevel")
if dst == src or root.returncode or Path(root.stdout.strip()).resolve() != dst:
    p.error("Supply the root of a separate Git checkout.")
branch = git("symbolic-ref", "--short", "HEAD").stdout.strip()
remote_head = git("symbolic-ref", "--short", "refs/remotes/origin/HEAD").stdout.strip()
default = remote_head.removeprefix("origin/")
if not branch or branch in {"main", "master", default}:
    p.error("Use a named feature branch, not the default or a detached branch.")

guide = Path("AGENTS.md")
config = Path(".codex/config.toml")
roles = ("coordinator", "engineering_manager", "implementation", "qa_review",
         "security_review", "release_reliability", "platform")
targets = [Path(f".codex/agents/{role}.toml") for role in roles]
targets += list(map(Path, ("TEAM-SETUP.md", "KICKOFF.md", "TOOL-MAP.md", "examples/tool-stacks.md",
                          "docs/engineering-team/harness-contract.md",
                          "docs/engineering-team/playbook.md",
                          "docs/engineering-team/templates.md")))
for rel in [guide, config, *targets]:
    for i, part in enumerate(rel.parts, 1):
        path = dst.joinpath(*rel.parts[:i])
        parent = i < len(rel.parts)
        if path.is_symlink() or (path.exists() and
                not (path.is_dir() if parent else path.is_file())):
            p.error(f"Unsafe destination: {path.relative_to(dst)}")
if not (dst / config).exists():
    targets.append(config)

pending = {}
for rel in targets:
    source = (adapter if rel.parts[0] == ".codex" else src) / rel
    if not source.is_file() or source.is_symlink():
        p.error(f"Missing or unsafe starter file: {rel}")
    data = source.read_bytes()
    target = dst / rel
    if target.exists():
        if target.read_bytes() != data:
            p.error(f"Conflict at {rel}; nothing changed. Reconcile manually.")
    else:
        pending[rel] = data

pointer = b"\n\n## Engineering team playbook\n\nRead [team setup](TEAM-SETUP.md) and the [operating playbook](docs/engineering-team/playbook.md) and the [tool map](TOOL-MAP.md) alongside these repository instructions.\n"
target_guide = dst / guide
had_guide = target_guide.exists()
guide_data = target_guide.read_bytes() if had_guide else (src / guide).read_bytes()
add_pointer = had_guide and pointer not in guide_data
if not had_guide:
    pending[guide] = guide_data

print(f"{'Apply' if a.apply else 'Dry run'}: {branch}")
for rel in pending:
    print(f"  create {rel}")
if add_pointer:
    print("  append playbook link to AGENTS.md")
if not pending and not add_pointer:
    print("  no changes")
print("Existing config preserved. No commit, push, credential, or connector changes.")
if a.apply:
    for rel, data in pending.items():
        target = dst / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as out:
            out.write(data)
    if add_pointer:
        with target_guide.open("ab") as out:
            if out.tell() != len(guide_data):
                p.error("AGENTS.md changed during install; inspect the working tree.")
            out.write(pointer)
