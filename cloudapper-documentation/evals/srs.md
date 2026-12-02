# Evals: Software Requirements Specification (ISO/IEC/IEEE 29148, ISO/IEC 25010)

Pass/fail checks for a finished document (`templates/srs-template.md`, `references/srs.md`, `references/requirements-engineering.md`).

Run before delivering (same method as `pm-guide.md`): `python scripts/check_doc.py srs <file.md>` for the D checks, then a clean-context grader for the J checks, one `Jn PASS` / `Jn FAIL line N: <evidence>` line each. Stop after three rounds; a person reviews the result. Pass/fail only.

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
| D10 | Every functional requirement has priority, source and acceptance criteria. |
| D11 | No vague wording in requirements (should, user-friendly, flexible, as appropriate, real time, handle, support). |
| D12 | Every non-functional requirement has a number. |

## J: grader checks

| ID | Check |
|---|---|
| J1 | Every FR is written as "The system shall…", one need per requirement. |
| J2 | Acceptance criteria are testable (Given / when / then with concrete values). |
| J3 | Every FR traces back to a business objective or stakeholder requirement and forward to at least one test case. |
| J4 | Each interface states direction, data, trigger and frequency, volume, format, authentication method (never the credential), error handling and owner. |
| J5 | The time zone of every date rule and schedule is stated. |
| J6 | Rules that must also hold for imports, integrations and the API say so. |
| J7 | Each scheduled or batch process states what it logs. |
| J8 | Requirements describe what, not how. |
| J9 | No two requirements conflict; out of scope is listed. |
| J10 | Open issues say why they matter and who owns them. |
