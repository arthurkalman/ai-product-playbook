# Compatibility record

On 2026-12-14, macOS with Python 3.9.6, Claude Code 2.1.340 and Codex CLI 0.177.4, both installed skills were visible in each host's native discovery response. The Codex skill metadata validator also accepted both entry points. Run the optional local check with both CLIs already available on PATH.

```sh
python3 tests/compatibility/discover.py
```

The check installs into a disposable project, uses temporary host homes and sends only initialization and discovery requests. It does not submit a model prompt. The CLI protocols may change. Inspect host output and versions if a new release breaks the probe.

Separate agent exercises used synthetic briefs. One produced a validation plan from a Claude-layout bundle. A fresh agent read the project checkpoint from a Codex-layout bundle and applied the saved rule to five new histories. Another audited a low-usage export and preserved an unresolved finance dependency.

Those exercises test the instructions and handoff files. A live conversational round trip through two vendors' models, remote plugins, real customer outcomes, Windows and Linux remain unverified. For manual host-to-host testing use the [handoff rehearsal](../../docs/resuming-work.md).
