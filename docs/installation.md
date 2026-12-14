# Installation

Choose one installation scope. A project install keeps related files in the chosen workspace. A user install exposes the same skills across projects. Avoid installing at both levels because duplicate entries may appear.

| Host | Project directory | User directory | Invocation |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/product-create` or `/product-rethink` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` | `$product-create` or `$product-rethink` in CLI or IDE, or the skill picker |

Both use the [Agent Skills format](https://agentskills.io/specification). Each installed directory contains SKILL.md, host metadata, a private copy of the same versioned references and the license. The distributions work without the original source checkout or symlinks.

## From a checkout

Run with Python 3.9+ from the playbook folder. On Windows substitute `py -3` for `python3`. The target directory must already exist. Review the paths in the preview before applying.

```sh
python3 scripts/install.py --project "../my-product" --host both --dry-run
python3 scripts/install.py --project "../my-product" --host both
```

For a personal installation, use `python3 scripts/install.py --user --host codex` or change the host to `claude` or `both`. Check the host's scope constraints for managed environments.

## Portable ZIP without a runtime

Extract a prepared skills ZIP and place its two folders directly inside each chosen skills directory. Preserve the dotfile containing the integrity stamp. Do not merge over an existing directory. To build the ZIP locally, choose an unused filename.

```sh
python3 scripts/install.py --zip dist/product-skills.zip
```

The source `skills/` folder alone is insufficient. Shared resources are added during packaging. Manual packaging is also possible by copying `methodology/`, `templates/`, `registry/` and VERSION under each skill's `references/` and LICENSE into its root. Manage such unstamped copies manually.

## Verify and maintain

Start a fresh session in the target directory. Search the host's skill list for both names. Try “Show the first card and its prerequisites. Do not write files.” If missing, inspect the folder depth, project trust, host settings and duplicate installations. A host may require enabling local skills.

Re-run the same command from a newer reviewed checkout to update managed files. Use the same host and scope. The installer compares checksums, rejects foreign skills, edits and linked destinations, and preflights every selected target. A filesystem failure may leave only some directories updated. Correct the cause and rerun. Keep customizations in project settings or your source fork.

```sh
python3 scripts/install.py --project "../my-product" --uninstall --dry-run
python3 scripts/install.py --project "../my-product" --uninstall
```

Uninstall removes only unchanged, stamped skill directories. It never removes `.product/`. A missing stamp or local changes require manual reconciliation. The checksum detects local changes and does not authenticate a download.

The installer does not install plugins or inspect credentials. The active assistant identifies usable integrations at runtime. See [selection](tool-selection.md).
