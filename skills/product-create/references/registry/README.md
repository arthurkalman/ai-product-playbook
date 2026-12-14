# Resolving capabilities

The [map](capabilities.yaml) lists candidates in preference order for an otherwise unconfigured web project. Each ID selects `tools/<id>.md`. All integrations are optional.

1. Honor user constraints and the target project's authoritative tooling, components and commands. Inspect available skills, existing project scripts and optional `.product/config.yaml`. The latter can specify `language`, a `providers` map keyed by capability, `artifacts` mapping output names to project paths and a `constraints` list. Never infer availability or authorization from this list.
2. For each capability on the current card, pick **one** compatible provider. Use the first suitable installed candidate, or [project](tools/project.md). Prefer the existing stack when it already does the job. A named preference that is unavailable warrants a short disclosure and a fallback unless the user requires that provider.
3. Read just that provider's card. Adapt its example to the current **Request**, inputs, required output path and checks. Pass the smallest safe context. Ask for the specific subtask only. Retain the current workflow and stop at its endpoint. If an integration requires broader actions, use the fallback.
4. Save the outcome, provider, actual version if known, invocation, environment and evidence limitations in the relevant artifact. Reconcile conflicting advice against project constraints. Never mark a skipped test passed.

Install instructions are for deliberate setup. Some plugins register hooks, global settings or remote connections. Do not install them implicitly, transmit project material, or let a provider start a second workflow. Use reviewed releases and verify the host's available commands before invoking them.

## Provider index

| Default choice | Use |
| --- | --- |
| [Project](tools/project.md) | Local commands, direct prompts, manual protocols |
| [PM Skills](tools/pm-skills.md) | Discovery, hypotheses, scope and outcomes |
| [Impeccable](tools/impeccable.md) | Interface creation and critique |
| [EGM](tools/egm.md) | Specification review |
| [Superpowers](tools/superpowers.md) | Incremental implementation and checks |
| [Playwright](tools/playwright.md) | Browser scenarios, visual comparisons and optional axe checks |

Alternatives include [Figma](tools/figma.md), [Stitch](tools/stitch.md), [UI UX Pro Max](tools/ui-ux-pro-max.md) and [Frontend Design](tools/frontend-design.md). See the [selection notes](alternatives/selection.md).

**Recommended** indicates a preferred candidate based on documented fit. **Alternative** serves a different constraint. **Experimental** requires a trial before relying on its output. **Deprecated** entries are historical only. Documentation review and runtime verification are separate. A documentation date is not a tested release. Record a precise version and environment when running integration tests.
