# Google Elephant–Goldfish Model · Recommended

[Upstream](https://github.com/google/elephant-goldfish-model) · Apache-2.0 · Docs reviewed 2026-12-14 · Runtime unverified.

Use for consequential software specifications and compatibility review. In a terminal, choose the corresponding pair.

```sh
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
```

```sh
codex plugin marketplace add google/elephant-goldfish-model
codex plugin add egm@egm
```

**Claude Code** — `/egm:egm-review .product/engineering/design.md`

**Codex** — select `egm-review` from `/skills` with the same file. For drafting, select `egm-draft` only when a specification does not already exist.

Ask for counterexamples to the migration and permission model, ranked by severity with evidence from code. Review requires fresh subagents and permission to delegate. Check whether the installed workflow writes files. If independent review is unavailable, use a separate human review or record the [local review](project.md) as self-review. For implementation diffs choose the code review provider instead.
