# Gate decisions

| Outcome | Required record | Next move |
| --- | --- | --- |
| pass | Output, evidence and validation result | Follow the transition |
| reuse | Existing artifact, version and check against today's criteria | Follow the transition |
| skip | Why the activity is irrelevant and who bears any residual risk | Follow the transition only if its prerequisites still hold |
| revise | Failed criterion and smallest corrective action | Reopen the named stage and stale dependents |
| wait | Missing evidence, decision or access and its owner | Continue independent work, then checkpoint |
| stop | Reason and what would justify reopening | Close this cycle |

A pass requires the card's validation criteria at the agreed scope. A limited prototype may proceed to learn about an assumption with explicit uncertainty. Do not promote that result to a launch decision. Preserve failed attempts.

Name an audit by what it covered. A review of conformance (accessibility, reflow, states) without verdicts on composition, typography, color, components and fit with declared principles is a conformance review, and the hand-over says so; calling it a complete UI or UX audit is a failed gate.

Keep separate verdicts for review, technical verification and observed use. Distinguish **passed**, **failed**, **untested** and **inapplicable**. A waived risk remains visible with owner, mitigation and review date. A missing critical check blocks the associated claim.

Escalate contested scope, removal of a relied-on capability, migration with data loss or release beyond the mandate. Reuse a recorded decision when its assumptions still hold. For a change in evidence, invalidate affected approvals and recheck downstream work.
