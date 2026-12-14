# Contributing

Choose the smallest change that solves a demonstrated problem. Include a realistic request and the decision or observable behavior it should improve. Keep examples synthetic and redact local paths.

## Propose a provider

1. Check [existing coverage](registry/capabilities.yaml). Give a concrete reason to prefer the new provider for a particular context.
2. Add `registry/tools/<id>.md` with status, source, license, review date, tested version or explicit unknown, installation, host invocations, data requirements, side effects, limitations and a fallback.
3. Edit the capability lists using one line per key with bracketed provider IDs and `project` last. Keep tool names out of the method. Verify current upstream instructions before publishing. Do not copy third-party implementation files into the bundles.

## Change the method

Use a distinct decision as the unit of a card. Include Objective, Prerequisites, Capabilities, Request, Prompt, Deliverables, Validation and Transition. Link only portable resources inside methodology, templates or registry. Update routes, examples and the validator's expected stage graph together. Preserve stable IDs or document how old checkpoints migrate.

Edit each skill's SKILL.md and agents/openai.yaml directly when entry or routing behavior changes. Edit methodology, registry, templates, VERSION and LICENSE at the root. The copies under `skills/*/references/` and `skills/*/LICENSE` are generated and committed so that each skill installs independently through npx. Run the sync command below after any source change. If a source file was renamed or removed, review and remove only its obsolete generated copies.

## Commit messages

Follow [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/). Use an imperative summary and an optional scope, such as `feat(skills): bundle shared references`, `fix(registry): correct the fallback order`, `test(install): check host discovery` or `docs: explain migration`. Mark breaking changes with `!` and explain the migration in the commit body.

## Before submitting

Maintainers use Python 3.9+ with the standard library for packaging and validation. Run from the repository root and include the refreshed skill folders in your change.

```sh
python3 scripts/install.py --sync
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Run the affected [behavioral scenarios](tests/scenarios/README.md) and, when available, the [host discovery check](tests/compatibility/README.md). Include what was actually tested, outstanding limitations and any provider versions. Update VERSION and CHANGELOG.md for releases. Avoid silent changes in the meaning of completed stages.
