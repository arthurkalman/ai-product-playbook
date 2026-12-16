# Checkpoint and recovery protocol

Use one active cycle per product root. `.product/STATE.md` is the portable entry point. Paths inside state are relative to that root, including the `.product/` prefix where relevant. Never infer progress solely from history in a chat.

## Start

Read the [state template](../templates/workflow-state.md). Copy it only when starting a new writable cycle. Set the workflow, version from VERSION, starting stage, requested endpoint and next concrete action. Keep identifiers stable across languages. For `.product/DECISIONS.md` and `.product/EVIDENCE.md` use the [decision log](../templates/decision-log.md) and [evidence register](../templates/evidence-register.md) when needed. Optional `.product/config.yaml` belongs to the project. Preferences never establish authority.

Before storing sensitive material, use an approved private location. Keep `private/`, `raw/` and `captures/` under `.product/` out of version control. The source project's ignore rules do not travel with a skill. Prefer redacted notes. Never commit automatically.

## Resume before editing

1. Read the checkpoint and compare workflow, product root, installed version and requested scope. If another workflow owns the active cycle, offer to resume it or start a separate cycle. Never silently replace it. Preserve an earlier cycle and its artifacts before starting a replacement.
2. Read linked decisions, open questions, critical evidence and actual outputs. Check current working changes and revision if available. Compare the artifact versions and assumptions with those in the checkpoint. Re-check changed behavior before reusing earlier results.
3. Missing file, incomplete write or incompatible version? Recover from the last verifiable output, preserve conflicting records and reopen the first affected gate. Map stage IDs explicitly across versions. From 1.x to 2.0 in product-rethink: R0 to R4 are unchanged, R5 (gaps and alternatives) is new, 1.x R5 becomes R6 and 1.x R6 becomes R7. A 1.x cycle closed at R5 has not run the new R5. Pause only if the mapping or ownership is uncertain. If state is missing but work exists, reconstruct a proposed checkpoint from the artifacts. Do not repeat external actions without confirming their actual status.
4. For waiting states, check whether the dependency has cleared. For completed or stopped work, summarize the outcome unless a new scope was requested. A request to analyze new results reopens the relevant card, even when the previous endpoint was complete. Check `reopen_at` and the recorded trigger. Otherwise resume the next action. Do not edit the application during an audit-only cycle.

## Save

Write artifacts first. After each decision, stage or interruption, compare the state you read with the file on disk. Reconcile concurrent edits before replacing it. Write a complete temporary sibling and rename it over STATE.md where supported. Leave prior valid state intact on failure.

- `current_stage` names the next unresolved card, or the final card for a closed cycle. `completed` contains passes and reuse. Keep skips with reasons in the gate log. Remove stale completions and log why.
- `status` is one of `active`, `awaiting-decision`, `awaiting-evidence`, `blocked`, `stopped` or `complete`. Complete means the agreed scope was delivered. Record delivery and learning status independently.
- `endpoint` names the requested deliverable. `outcome_evidence` describes support for the primary product hypothesis, independently of task completion. Use `unassessed`, `planned`, `inconclusive`, `supported`, `mixed` or `contradicted`, citing evidence in the body. `reopen_at` is the first card to revisit when the named trigger occurs, or null. For an older checkpoint missing these fields infer only the scope from the log and default evidence to unassessed.
- A delivered validation plan may be `complete` with `outcome_evidence: planned` and `reopen_at: C3`. If asked to conduct validation, keep C3 at wait until results arrive. An audit may be complete with inconclusive evidence and a return to R3 when usage data arrives. Never treat a completed plan as authorization to build.
- Record the latest inspected revision or working snapshot, open risks, decision IDs, output paths and a precise next action. For partial work include what changed and which checks remain. Keep the log concise and use relative paths.
- If writes are prohibited or fail, return a copyable checkpoint and disclose that disk state was not saved.
