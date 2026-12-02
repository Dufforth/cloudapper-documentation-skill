# Evals: PM handover guide

Pass/fail checks for a finished PM guide (`templates/pm-guide-template.md`, `references/pm-handover-guide.md`). Run them before delivering:

1. `python scripts/check_doc.py pm-guide <file.md>` runs the **D** checks (free, no model).
2. A grader with a clean context (a subagent that did not write the document) runs the **J** checks: it gets only this file and the document, and returns one line per check: `J1 PASS` or `J1 FAIL line N: <evidence>`.
3. Fix the failures and re-run. Stop after three rounds and list what still fails; a person reviews the final document.

Pass/fail only, no scores: a grader cannot reliably tell 3/5 from 4/5, but it can say whether a rule holds.

## D: script checks

| ID | Check |
|---|---|
| D1 | Every numbered section of the template is present, in order. |
| D2 | Header table has Audience, Solution, As of, Sources, Technical guide and Author, each filled. |
| D3 | No template placeholders left (`{...}`). |
| D4 | No mention of how the document was produced (assistant, browser automation tool, script, "as requested", "approved", first person). |
| D5 | No local file paths or script names. |
| D6 | No credentials or secret-looking values. |
| D7 | Every ID reference (Qn, R-nn, F-nn, C-n, A-n, DEC-n, OI-n, AS-n) is a link, except in its own defining row. |
| D8 | Health in "At a glance" is one value (green, amber or red), not the template's list. |
| D9 | The ISO 21502 standard line is present. |

## J: grader checks

| ID | Check |
|---|---|
| J1 | "At a glance" opens with one sentence a non-technical reader understands: who uses the app, for what. |
| J2 | Plain words: technical terms outside sections 6–8 are explained where first used or are in the glossary. |
| J3 | "Problem and value" contrasts the manual process with what the app does and states what the app does not do. |
| J4 | "How it works" follows one record through its statuses in plain words and gives a worked example. |
| J5 | Every fact not verified in the app or the tickets is marked **[confirm]**; public customer facts name their source. |
| J6 | Each risk has impact, severity and action, and links to the technical finding when one exists. |
| J7 | Each question for the first weeks says why it matters or what the answer is for. |
| J8 | "Customer communication" lists what not to share, and its message templates contain no credentials, internal finding wording or other customers. |
| J9 | Numbers, statuses, phase and feature states agree across sections (no contradictions). |
| J10 | The document reads as an internal guide: only the templates in section 11 address the customer. |
