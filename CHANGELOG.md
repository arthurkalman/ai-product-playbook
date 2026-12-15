# Changelog
## 1.2.0 · 2026-12-15
- R0 records the product's purpose in one sentence and how far the review may go, both confirmed by the accountable person.
- R5 starts with the whole product: its current shape against at least two alternatives, judged against the confirmed purpose and the intended population.
- The product brief and feature assessment templates carry these fields. Completed R0 and R5 checkpoints stay valid; reopen them only to add the missing purpose or whole-product comparison.

## 1.1.0 · 2026-12-14

- Install either skill or both through `npx skills add arthurkalman/ai-product-playbook`.
- Ship self-contained skill directories with their guides, templates, registry and license. A validation check detects drift from the shared sources.
- Test file integrity, project lockfile selection and native discovery in Claude Code and Codex after npx installation.
- Keep existing checkpoints, offline ZIPs and the legacy installer compatible. See [migration guidance](docs/installation.md#migrate-from-v100).

## 1.0.0 · 2026-12-14

- Introduced product-create and product-rethink, 22 decision cards and eight templates.
- Separated tool selection and host commands from the methodology.
- Added portable checkpoints with independent delivery and evidence status.
- Added offline installation, update, removal, ZIP packaging and validation.
- Included two illustrated product cycles, handoff scenarios and host discovery tests.

This initial release targets web and SaaS examples. Other platforms use their existing testing and delivery practices. See the [compatibility record](tests/compatibility/README.md) for what was exercised.
