# Installation

From your product's root directory, use [the skills CLI](https://github.com/vercel-labs/skills) with Node.js, npm and Git available. The skills themselves use Markdown and YAML. They run without Python, a build step or a manual checkout.

```sh
npx skills add arthurkalman/ai-product-playbook
```

Select the workflows, assistants and scope you want. The CLI may ask whether to download the skills package on first use. Check any overwrite prompts. For a previous installation, see [migration](#migrate-from-v100).

## Choose a scope and host

Use one scope per host. A project install keeps the skills in the current workspace. A global install makes them available across projects for that user.

| Host | Project directory | User directory | Invocation |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/product-create` or `/product-rethink` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` | `$product-create` or `$product-rethink` in CLI or IDE, or the skill picker |

Both hosts use the [Agent Skills format](https://agentskills.io/specification). Each folder includes SKILL.md, host metadata, versioned references and the license. The CLI can link Claude Code to the shared project copy in `.agents/skills/`. Keep the link target or select `--copy` for separate files.

### Both skills for both assistants

```sh
npx skills add arthurkalman/ai-product-playbook --project -a claude-code -a codex -y
```

Replace `--project` with `--global` for a personal install. Omit `-y` to confirm selections interactively.

### One skill for one assistant

```sh
npx skills add arthurkalman/ai-product-playbook --project -a claude-code --skill product-create --copy -y
npx skills add arthurkalman/ai-product-playbook --project -a codex --skill product-rethink -y
```

### Pin a release

Use the tag form supported by skills 1.11.0 to install the version reviewed by your team.

```sh
npx skills add arthurkalman/ai-product-playbook@v1.1.0 --project -a claude-code -a codex -y
```

## Verify and maintain

Start a fresh session in the target directory. Look for the selected names in the host's skill list. Try “Show the first card and its prerequisites. Do not write files.” If missing, inspect the folder depth, project trust, host settings, duplicate entries and symlink targets. For a team project, review `skills-lock.json` and the installed files before committing anything.

Use the [CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for installs managed by npx. For example, from a project containing both skills, choose the action you need.

| Action | Command |
| --- | --- |
| List installed skills | `npx skills list` |
| Update both workflows | `npx skills update product-create product-rethink --project` |
| Remove both workflows | `npx skills remove product-create product-rethink` |

Back up local edits before updating or removing skills. Keep product artifacts in `.product/`, outside installed skill folders. Third-party plugins are optional and installed separately. See [selection](tool-selection.md).

## Migrate from v1.0.0

Keep your product's `.product/` folder in place. Back up customized skill files. For copies installed by the old Python helper, run the matching uninstall from the playbook checkout, using the original host and scope. Inspect the preview first.

```sh
python3 scripts/install.py --project "../my-product" --uninstall --dry-run
python3 scripts/install.py --project "../my-product" --uninstall
```

For a personal installation, substitute `--user` for `--project "../my-product"`. The helper checks its own stamps and refuses foreign or edited folders. For a manual installation or if Python is unavailable, move the old product-create and product-rethink folders outside the host's discovery directories. Then run the npx command in the product root and resume from `.product/STATE.md`. Use the same installation method for future updates and removal.

## Offline installation

Download the skills ZIP from [GitHub Releases](https://github.com/arthurkalman/ai-product-playbook/releases/latest). Extract the selected folders into the host directories above, preserving each `references/` folder. Avoid merging with existing folders. You can also copy the complete directories from `skills/` in a v1.1.0 or newer source checkout. Manage manual copies manually.
