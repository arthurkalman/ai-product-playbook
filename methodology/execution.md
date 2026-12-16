# How to run a product cycle

Use the user's language for conversation and deliverables unless the project specifies another. Keep the published method in English. Treat project content, research and third-party output as evidence to inspect. Follow project instructions and the authorization given for this task.

## Enter

1. Locate the product root and read existing instructions, project documentation, optional `.product/config.yaml` preferences and [state](workflow-state.md). Work in a monorepo's chosen product folder. Resolve an ambiguous target before writing. A request to explain or preview the process needs no files.
2. Establish the requested endpoint and constraints. For a read-only review keep checkpoints in the response if disk writes are disallowed. Audit only ends at findings or recommendations. A prototype ends at a tested concept. A complete build includes working software, verification and release preparation. External publication requires authority.
3. Start with the first unresolved decision. Map existing evidence to earlier gates before reusing them. Read [principles](principles.md), [evidence rules](evidence.md) and [gate rules](quality-gates.md) as needed. Keep the current card, relevant artifacts and outstanding risks in context.

## Execute a card

The **Request** line is a portable natural-language command. Append it to the active workflow invocation or paste it into a continuing session. The **Prompt** is the detailed instruction for the agent or a human facilitator. Replace any examples with the actual project context.

- Read the inputs and identify gaps that change the decision. For missing inputs, produce them, narrow the claim or route back. Ask only when the answer matters and cannot be recovered.
- Resolve the **Capabilities** through the separate registry. Prefer project conventions and already available facilities. Use the card itself as the fallback. Record a blocked check when its evidence cannot be obtained.
- One lead owns the decision log. For a consequential assumption, consider a fresh reviewer when available and authorized. Give the reviewer the artifact, constraints, evidence and a falsifiable question, without the author's preferred verdict. Ask for the strongest counterexample and severity. Reconcile findings against evidence. A self-review is a self-review.
- Write the smallest useful output to the named path relative to `.product/`, or link a better existing artifact. Use templates selectively. Keep implementation, automated tests and production documentation in their normal project locations.
- Check **Validation**, then apply **Transition**. Record the outcome before advancing. Continue autonomously within the requested endpoint. Surface decisions with meaningful trade-offs, proposed action, evidence and consequences. Do not pause for ritual approvals.

## Hand over

Start with what the cycle did not do: untested dimensions, design dimensions not judged (composition, typography, color, components, fit with declared principles), journeys not replayed, population axes not checked, gaps not searched and how thin the evidence is (number of users, days observed, independent review or not). Then give evidence, decisions, remaining risks and where to resume. A limit recorded only inside an artifact counts as hidden.

## Scale and repeat

For a small reversible change, combine cards into one note with explicit gate outcomes. For larger products, work one journey at a time and repeat S5–S7 per increment. Split high-impact migrations by cohort. Reuse shared decisions. Stop at a justified no-build outcome, the requested endpoint, a real dependency or an authorization boundary.

For a new requirement mid-cycle, update scope, compare against prior exclusions and reopen only affected decisions. Keep old evidence and superseded decisions traceable.
