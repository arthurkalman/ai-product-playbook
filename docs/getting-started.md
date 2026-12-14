# First session

1. [Install](installation.md) and open the product root. Decide whether the goal is a decision, prototype, working release candidate or measured rollout.
2. Choose `product-create` for a new product or `product-rethink` for an existing experience. Include the audience, hard constraints and sources you can actually provide. A short idea is enough.
3. State the boundary. For example, “Audit only. Save a report, keep application files untouched and use no external services.” To avoid any disk writes, ask for a read-only session and copyable checkpoint.
4. Review the first meaningful decision. You can ask “What evidence would reverse this decision?” or “Which existing deliverable can we reuse?”
5. For a longer session, inspect `.product/STATE.md`. Share sanitized notes with the next assistant using the [handoff guide](resuming-work.md).

## Direct entry

```text
/product-rethink R4 Audit keyboard recovery and mobile errors in checkout. Use the existing journey map and baseline.
```

```text
$product-create S6 Implement only the first approved slice. Reuse the repository's tests and stop after verification.
```

A stage ID narrows the request. The assistant checks that the prerequisites hold and records missing checks instead of assuming they passed.

## Without an assistant

Open the [execution guide](../methodology/execution.md) and choose [create](../methodology/workflows/product-create.md) or [rethink](../methodology/workflows/product-rethink.md). For each relevant card, use its prompt as a working question. Record the evidence, deliverable and transition in the [checkpoint](../templates/workflow-state.md). Use the [native fallback](../registry/tools/project.md) for all capabilities.
