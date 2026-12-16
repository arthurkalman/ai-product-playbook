# Experience audit

## Conditions

Build or revision, environment (real, representative or demo), device, viewport, data and accounts. Say whether the critical journey of the purpose was replayed, and where.

## Declared intent

The principles, brand commitments and design system the product declares (`PRODUCT.md`, `DESIGN.md`, a style guide), quoted with their source, or "none declared". They are criteria to test, not context. When none is declared, judge against the confirmed purpose and population and say so.

## Component inventory

One row per component family seen on the screens in scope (buttons, inputs, tags and pills, cards, tabs, menus and popovers, lists and rows, dialogs, toasts, empty states, navigation). Count the visual variants actually rendered, not the ones the code allows.

| Component | Screens | Variants seen | Same job, different look | Different job, same look | Issue |
| --- | --- | --- | --- | --- | --- |

## Grid

One table per screen or state in scope. Status is passed, failed, untested or inapplicable. A failed cell links an issue ID. An untested cell says why and what would test it. No cell stays blank.

### <Screen or state>

| Criterion | Status | Evidence | Issue |
| --- | --- | --- | --- |
| Task completion on this screen | | | |
| Information scent and navigation | | | |
| Labels and copy | | | |
| Feedback and system status | | | |
| Error prevention and recovery | | | |
| Empty, loading and slow states | | | |
| First run and onboarding | | | |
| Visual hierarchy and density | | | |
| Composition and layout | | | |
| Typography | | | |
| Color and its meaning | | | |
| Consistency with established components | | | |
| Fit with declared principles and brand | | | |
| Keyboard and focus | | | |
| Reading order and screen reader | | | |
| Contrast | | | |
| Zoom at 200 % | | | |
| Narrow layout | | | |
| Reduced motion | | | |

## Issues

| ID | Screens and scenarios | Reproduction | Impact and frequency | Confidence | Plausible root cause | Observed or opinion |
| --- | --- | --- | --- | --- | --- | --- |

## Design dimensions judged

Say which of these were judged, on which screens, and by what means (heuristic review, `design.critique` provider, user observation): composition, typography, color meaning, component inventory, fit with declared principles and brand. Name each one left out. An audit that judged none of them is a conformance review and is titled so.

## Preserved strengths

## Untested dimensions

Repeat them in the hand-over summary.
