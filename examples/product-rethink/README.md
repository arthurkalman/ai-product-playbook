# Worked cycle · Monthly inventory export

Fictional example. The owner wants to remove an export because only two clicks were observed in 600 sessions. Finance says it needs the file at month end. Direct downloads may bypass analytics.

> $product-rethink Audit the export, challenge its purpose and recommend a change. Leave the app untouched.

## Diagnose and decide

| Card | Result |
| --- | --- |
| R0 | Audit and recommendations only. Protect the close process. No production access. |
| R1 | F1 downloads stock data. F2 opens a report. F3 may provide a direct file link. Finance, support and automated imports may depend on them. |
| R2 | B1. As an authorized clerk, select the previous month, export and compare period, columns and totals to a known synthetic fixture. Untested pending access. |
| R3 | E1 reports clicks across all sessions. The number of eligible month-end closes and direct downloads is unknown. E2 reports a finance dependency. E3 is a support report of confusion. |
| R4 | “Report” and “Export” do not reveal the output. Hypothesis of a labeling issue. Keyboard behavior, mobile layout and actual error rates remain untested. |
| R5 | No missing capability found for the close. Alternatives: the stock report of the accounting tool, or a manual spreadsheet without the product. Neither keeps the month-end totals reproducible. |
| R6 | Keep F1, test clearer wording on F2, investigate F3. Stop after the recommendation. |

| ID | Proposed choice | Evidence | Risk | Next check |
| --- | --- | --- | --- | --- |
| F1 | Keep | E2 | A missed close | Replay B1 with finance |
| F2 | Improve | E3 | Familiar labels disappear | Compare first click on existing and candidate labels |
| F3 | Investigate | E1 has a blind spot | Broken automation | Review authorized download records with the owner |

See [the saved checkpoint](STATE.md). A new request accompanied by a closing record could reopen R3 without repeating the inventory.

## Possible continuation if a limited redesign is authorized

| Card | Decision and check |
| --- | --- |
| R7 | Preserve the download URL, file shape, rights and shortcut. Change only the action labels behind a reversible setting. |
| S1 | A1. The clerk retrieves exactly the same columns and totals as B1. A viewer lacking permission cannot download. |
| S2 | Month selection → view report or download CSV → explicit progress → completion or recoverable error. |
| S3 | Compare “View report” and “Download May stock CSV” against the original. Alternate order, observe first choice and verify long translations. |
| S4 | Use existing endpoints. Review locale changes, stale period selection and filename compatibility with the import. |
| S5 | Slice one changes labels and focus. Slice two covers retry feedback. Both retain B1. |
| S6 | Add fixture comparisons and interaction checks, then change the existing component. Leave the data path untouched. |
| S7 | Replay B1 on both revisions, inspect differences and check unauthorized access and keyboard recovery. A changed total blocks release. |
| S8 | Pilot outside closing week. Revert labels if task failures rise. Keep support and finance informed through approved channels. |
| S9 | Compare correct first choices per eligible task and successful closes across comparable periods. Preserve the export if usage data remains ambiguous. |
