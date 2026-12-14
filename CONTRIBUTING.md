# Contributing

Choose the smallest change that solves a demonstrated problem. Include a realistic request and the decision or observable behavior it should improve. Keep examples synthetic and redact local paths.

## Propose a provider

1. Check [existing coverage](registry/capabilities.yaml). Give a concrete reason to prefer the new provider for a particular context.
2. Add `registry/tools/<id>.md` with status, source, license, review date, tested version or explicit unknown, installation, host invocations, data requirements, side effects, limitations and a fallback.
3. Edit the capability lists using one line per key with bracketed provider IDs and `project` last. Keep tool names out of the method. Verify current upstream instructions before publishing. Do not copy third-party implementation files into the bundles.

## Change the method

Use a distinct decision as the unit of a card. Include Objective, Prerequisites, Capabilities, Request, Prompt, Deliverables, Validation and Transition. Link only portable resources inside methodology, templates or registry. Update routes, examples and the validator's expected stage graph together. Preserve stable IDs or document how old checkpoints migrate.

Edit `skills/` only when entry or routing behavior changes. Bundles are generated from shared sources. Rebuild them after changing any published resource.

## Before submitting

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Run the affected [behavioral scenarios](tests/scenarios/README.md) and, when available, the [host discovery check](tests/compatibility/README.md). Include what was actually tested, outstanding limitations and any provider versions. Update VERSION and CHANGELOG.md for releases. Avoid silent changes in the meaning of completed stages.
