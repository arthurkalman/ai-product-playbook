# Compatibility record

On 2026-12-14, macOS with Node.js 22.22.3, skills 1.11.0, Claude Code 2.1.340 and Codex CLI 0.177.4, both skills were visible in each host's native discovery response after npx installation. The local matrix also checked a single Claude Code skill in copy mode and a single Codex skill.

Run the local matrix from the repository root with both CLIs and npx on PATH. The second command compares the published GitHub default branch with your checkout. Run it from a matching revision.

```sh
python3 tests/compatibility/discover.py
python3 tests/compatibility/discover.py --github
```

The test harness uses Python 3.9+ to run npx in disposable projects with temporary host homes. It checks the skill selection in the lockfile and compares every installed resource with the checkout before sending initialization and discovery requests. It does not submit a model prompt. The CLI protocols may change. Inspect host output and versions if a new release breaks the probe.

Separate agent exercises used synthetic briefs. One produced a validation plan from a Claude-layout bundle. A fresh agent read the project checkpoint from a Codex-layout bundle and applied the saved rule to five new histories. Another audited a low-usage export and preserved an unresolved finance dependency.

Those exercises test the instructions and handoff files. A live conversational round trip through two vendors' models, remote plugins, real customer outcomes, Windows and Linux remain unverified. For manual host-to-host testing use the [handoff rehearsal](../../docs/resuming-work.md).
