# Worked cycle · Cancelled lessons

Fictional teaching example. All counts below illustrate decisions. They are not research results. [Start with the validation checkpoint](STATE.md) or follow one possible continuation below.

> /product-create A tutor loses income to short-notice cancellations. Decide what to test before writing software.

## Discovery

| Card | Artifact or decision |
| --- | --- |
| C0 | Owner is an independent tutor. Aim to fill cancellation gaps without extra messages. Stop at a validation plan first. |
| C1 | E1 is the owner's report of using a spreadsheet and a group message. A waiting list may already solve the problem. Ask tutors to reconstruct their last cancellation. |
| C2 | Compare direct messages, a group broadcast, a booking platform's waitlist and leaving the gap open. Check time spent, speed and double booking. No competitor capability is assumed. |
| C3 | H1 predicts that eligible gaps go unfilled despite reachable learners. Review the last ten eligible gaps across five tutors with consent. If at least four went unfilled despite documented interest, try a manually coordinated offer. Otherwise investigate availability before building. This is a pilot rule, not a population estimate. |

**Pause.** No new service, no messages sent and no demand claim. The checkpoint links to this brief. Resume in another assistant with `$product-create Resume C3. I have the cancellation records.`

## Hypothetical continuation after new evidence

Suppose five of ten gaps fit H1 and a concierge trial surfaces competing claims on the same slot. The owner now authorizes an internal pilot.

| Card | Decision and check |
| --- | --- |
| C4 | Start with solo tutors who already have a waitlist. Compare filled eligible gaps within 24 hours against their prior four weeks. Guard against duplicate bookings. |
| C5 | Release one offer, one claim and one confirmation. Defer payments, marketplace discovery and automated outreach. |
| S1 | A1. Given two eligible learners claiming an open slot, exactly one receives a confirmed booking. The other sees that it was taken. |
| S2 | Tutor opens a slot → learner checks time zone → confirms → tutor sees result. Expired and withdrawn links lead back to availability. |
| S3 | Prototype the time display and already-taken state. Ask a learner to find the start time and claim the slot without hints. Fix ambiguous dates before the pilot. |
| S4 | Enforce a single active reservation for a slot at the data boundary. Review a retry after a lost response and simultaneous claims. |
| S5 | First slice covers one offer through confirmation. Second adds withdrawal and expiry. Each has an independent fixture. |
| S6 | Implement the guarded reservation and readable conflict response. Simulate two overlapping submissions and a repeat from the winner. |
| S7 | Check A1 against persisted bookings, keyboard completion, stale links, phone layout and an empty waitlist. Any duplicate blocks exposure. |
| S8 | Pilot only with consenting tutors after authorization. Disable new offers on a duplicate, reconcile existing bookings and keep confirmations readable. |
| S9 | At four weeks compare eligible gaps on the same definition. If exposure is too small, extend observation without claiming a positive effect. |

For a negative C3 result, close the cycle with the source, decision and reopening condition. The remaining cards would not apply.
