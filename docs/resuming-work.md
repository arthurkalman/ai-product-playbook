# Move between sessions

The handoff unit is the product workspace. Preserve the current source revision, changes, `.product/STATE.md` and every referenced deliverable. For another device, transfer the reviewed files through an approved channel and install the matching playbook version. A fresh chat alone cannot recover files stored elsewhere.

A typical product root might contain the following.

```text
.product/
  STATE.md
  EVIDENCE.md
  DECISIONS.md
  config.yaml
  discovery/
  product/
  design/
  engineering/
  verification/
```

Only create what the task needs. Review any material before sharing it. Consider adding these lines to the **target project's** ignore rules before capturing private material.

```gitignore
.product/private/
.product/raw/
.product/captures/
```

## Handoff rehearsal

1. In a temporary blank project, start `/product-create` and request a validation plan only. Record a threshold and ask for a checkpoint. Close the session.
2. In Codex in that same project, invoke `$product-create Resume. What was decided, what is still unproven, and which observation would reopen the question?`
3. Supply the actual results if available. Ask the assistant to apply the previous decision rule. Check that it reads the referenced files, keeps negative evidence and does not jump from a delivered plan to implementation.
4. Repeat in reverse for an audit. Ask for the strongest reason to keep a feature. Check that audit-only scope is preserved.

If the next session sees an old revision, a missing spec, conflicting evidence or another active workflow, follow the [recovery protocol](../methodology/workflow-state.md). Preserve prior decisions when superseding them. Keep one writer per cycle. For separate simultaneous products use separate roots.
