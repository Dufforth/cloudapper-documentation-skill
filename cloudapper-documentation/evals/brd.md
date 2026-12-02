# Evals: Business Requirements Document (ISO/IEC/IEEE 29148 BRS/StRS)

Pass/fail checks for a finished document (`templates/brd-template.md`, `references/business-requirements.md`).

Run before delivering (same method as `pm-guide.md`): `python scripts/check_doc.py brd <file.md>` for the D checks, then a clean-context grader for the J checks, one `Jn PASS` / `Jn FAIL line N: <evidence>` line each. Stop after three rounds; a person reviews the result. Pass/fail only.

## D: script checks

| ID | Check |
|---|---|
| D1 | Every numbered section of the template is present, in order. |
| D2 | Header rows Document ID, Version / status, Author, Customer / project, Basis are present and filled. |
| D3 | No template placeholders left (`{...}`; code spans excluded). |
| D4 | No mention of how the document was produced. |
| D5 | No local file paths or script names. |
| D6 | No credentials or secret-looking values. |
| D7 | Every ID reference is a link, except in its own defining row. |
| D9 | The standard line (ISO/IEC/IEEE 29148) is present. |
| D10 | Every business objective has a number in its measure (from → to). |

## J: grader checks

| ID | Check |
|---|---|
| J1 | The executive summary states the problem, the value and the scope in plain words. |
| J2 | Every business objective is measurable (from → to, by when) and has at least one stakeholder requirement. |
| J3 | Every business rule has an owner and an example with numbers. |
| J4 | The as-is process shows pain points with impact and evidence. |
| J5 | The to-be process says what changes per user group and what stays manual. |
| J6 | Scope lists out-of-scope items with a reason. |
| J7 | The source of truth is stated for every synced data item. |
| J8 | Every requirement cites its source (session or document) and is marked Stated / Proposed / Inferred. |
| J9 | Risks and open issues say why they matter and who owns them. |
| J10 | Requirements describe what, not how (no workflow or form design). |
