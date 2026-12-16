# Changelog

## 2.1.0 · 2026-12-16

- R4 judges the design itself: composition, typography, color and its meaning, the component inventory and fit with the principles and brand the product declares. The experience audit grid gains 4 design rows and sections for declared intent, component inventory and design dimensions judged. R4 runs the `design.critique` provider for findings only, or records why not and does the same review by hand.
- R6 challenges every screen and component family with the same 7 options. A non-Keep names a concrete alternative, and the 2 or 3 weakest screens get a mockup. The feature assessment template gains a screens and components section.
- An audit without design verdicts is called a conformance review; calling it a complete UI or UX audit fails the gate. The hand-over starts with the design dimensions not judged.
- Completed 2.0 checkpoints stay valid. Reopen R4 to add the design rows, then R6 for screens and components, only when the design is in scope.

## 2.0.0 · 2026-12-16

- **Breaking**: product-rethink gains R5, gaps and alternatives. 1.x R5 (functional challenge) becomes R6 and 1.x R6 (target and transition) becomes R7. R0 to R4 keep their IDs. A 1.x cycle closed at R5 has not run the new R5. See [stage mapping](methodology/workflow-state.md).
- R0 lists the axes of a broad population and counts not having the product among the options. R2 always includes the critical journey of the confirmed purpose, and R4 cannot pass on a journey that was never replayed.
- R4 fills an experience audit grid: every criterion on every screen in scope is passed, failed, untested or inapplicable, with evidence. New template `templates/experience-audit.md`.
- R6 compares the whole product with at least two alternatives and with not having it, weighs all 7 options per capability with the reason each rejected option lost, and states its evidence status. A decision resting on code only cannot be a confident Keep.
- Every hand-over starts with what the cycle did not do: untested dimensions, journeys not replayed, population axes not checked, gaps not searched and how thin the evidence is.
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
