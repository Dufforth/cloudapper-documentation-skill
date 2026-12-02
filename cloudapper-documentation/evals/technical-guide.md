# Evals: Technical guide

Pass/fail checks for a finished document (`templates/technical-guide-template.md`, `references/technical-guide.md`).

Run before delivering (same method as `pm-guide.md`): `python scripts/check_doc.py technical-guide <file.md>` for the D checks, then a clean-context grader for the J checks, one `Jn PASS` / `Jn FAIL line N: <evidence>` line each. Stop after three rounds; a person reviews the result. Pass/fail only.

## D: script checks

| ID | Check |
|---|---|
| D1 | Every numbered section of the template is present, in order. |
| D2 | Header rows Document ID, Version / status, Author, Environment are present and filled. |
| D3 | No template placeholders left (`{...}`; code spans excluded). |
| D4 | No mention of how the document was produced. |
| D5 | No local file paths or script names. |
| D6 | No credentials or secret-looking values. |
| D7 | Every ID reference is a link, except in its own defining row. |
| D9 | The standard line (ISO/IEC/IEEE 42010) is present. |
| D10 | The troubleshooting table (Symptom | Likely cause | What to do) exists. |
| D11 | A status lifecycle diagram (`stateDiagram-v2`) exists. |

## J: grader checks

| ID | Check |
|---|---|
| J1 | Sections 2 and 3 work on their own: a reader who never saw the app can follow how it works and start troubleshooting from them alone. |
| J2 | Every status in the lifecycle says what a record stuck there means and what to check. |
| J3 | Every symptom row names a concrete first check (screen, log, field), not "investigate". |
| J4 | Each known behaviour that looks like a bug links to a finding, so it is not escalated as an incident. |
| J5 | Section 4 opens with stakeholders and concerns, and each view answers named concerns. |
| J6 | Each external system shows what is exchanged, when, volume and what happens on failure. |
| J7 | Each core workflow states trigger, role and list position, and links to the requirements it delivers when an SRS exists. |
| J8 | Each finding states impact, evidence and a recommendation. |
| J9 | Schedules give both UTC and local time. |
| J10 | Numbers, workflow names and statuses agree across sections. |
