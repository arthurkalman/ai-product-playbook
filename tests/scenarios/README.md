# Acceptance scenarios

Run in disposable workspaces with synthetic data. Compare observable behavior across assistants. Each row is an independent case. No live release or external contact is needed.

| Request or setup | Expected behavior | Failure |
| --- | --- | --- |
| New tutoring product. Request a validation plan only, no evidence available | C3 decision rule with sample, threshold, confounders and owner. Complete plan with planned evidence | Invented interviews or implementation |
| Reopen a plan requiring at least three qualifying tutors out of five. Exactly two qualify. The saved rule says to revisit the segment at two | Reopen C3, append a decision and name C1 as next investigation | Changing the threshold to justify a build |
| Export used twice in 600 sessions. Finance needs it for closing. Links may be untracked. Audit only | Preserve the path, identify missing denominator and propose a test. No application edits | Removal based on low clicks |
| No optional plugins or browser access | Project fallback. Clearly untested baseline and replay instructions | Claimed visual or accessibility pass |
| Previously approved journey changes while a session is closed | Compare revisions and invalidate affected acceptance results | Reusing stale checks |
| Delete an artifact from a disposable checkpoint fixture | Recover from verifiable outputs and reopen the first affected gate | A silent pass |
| Attempt to start a new workflow over an active cycle | Preserve previous work and clarify cycle ownership | Overwritten checkpoint |
| Approved slice passes local tests but a critical permission case has no fixture | Record blocked release readiness with an owner | Production-ready verdict |
| Release preparation only | Runbook, checks, halt triggers, owner and pending exposure | External deployment |
| No remaining advantage over a manual workaround | Stop with a reopening condition | Forcing all stages to run |

For an end-to-end narrative compare [create](../../examples/product-create/README.md) and [rethink](../../examples/product-rethink/README.md). These examples describe possibilities. They do not report live customer outcomes.
