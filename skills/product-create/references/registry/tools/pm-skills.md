# PM Skills · Recommended

[Upstream and installation](https://github.com/phuryn/pm-skills) · MIT · Docs reviewed 2026-12-14 · Runtime unverified.

Use [discovery skills](https://github.com/phuryn/pm-skills/tree/main/pm-product-discovery) for interviews, hypothesis ranking and experiments. Select only the relevant pack. Choose the terminal commands for your host if you want to set up the marketplace.

```sh
claude plugin marketplace add phuryn/pm-skills
claude plugin install pm-product-discovery@pm-skills
```

```sh
codex plugin marketplace add phuryn/pm-skills
codex plugin add pm-product-discovery@pm-skills
```

**Claude Code** — `/pm-product-discovery:identify-assumptions-existing Challenge the need for the export redesign using the attached inventory.`

**Codex** — select `identify-assumptions-existing` from `/skills` and give the same task. For C3 use `identify-assumptions-new` and, if needed, `brainstorm-experiments-new`. Use individual skills rather than depending on host-specific workflow commands.

For non-discovery tasks use an already installed `pm-market-research`, `pm-product-strategy`, `pm-execution` or `pm-data-analytics` module only when relevant. Ask it to return options, evidence and a decision rule. Keep roadmap and scope decisions in the project log. If the relevant module is absent, use the [project prompt](project.md). Generated assumptions never establish demand.
