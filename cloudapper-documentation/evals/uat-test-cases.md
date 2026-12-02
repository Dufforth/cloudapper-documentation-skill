# Evals: Test cases (UAT, functional, regression; ISO/IEC/IEEE 29119-3)

Pass/fail checks for a finished document (`templates/uat-test-cases-template.md`, `references/uat-test-documentation.md`).

Run before delivering (same method as `pm-guide.md`): `python scripts/check_doc.py uat-test-cases <file.md>` for the D checks, then a clean-context grader for the J checks, one `Jn PASS` / `Jn FAIL line N: <evidence>` line each. Stop after three rounds; a person reviews the result. Pass/fail only.

## D: script checks

| ID | Check |
|---|---|
| D1 | Every numbered section of the template is present, in order. |
| D2 | Header rows Document ID, Version / status, Author, Under test are present and filled. |
| D3 | No template placeholders left (`{...}`; code spans excluded). |
| D4 | No mention of how the document was produced. |
| D5 | No local file paths or script names. |
| D6 | No credentials or secret-looking values. |
| D7 | Every ID reference is a link, except in its own defining row. |
| D9 | The standard line (ISO/IEC/IEEE 29119-3) is present. |
| D10 | The test case table uses the standard columns TC | Requirement | Title | Preconditions | Steps | Expected result | Actual | Pass/Fail | Tester / date. |
| D11 | Every test case names its requirement and an expected result. |
| D12 | Every result is Pass, Fail, Blocked, Not built or empty. |

## J: grader checks

| ID | Check |
|---|---|
| J1 | The test plan states scope, out of scope, environment (never Production), test data, entry and exit criteria. |
| J2 | Every Must requirement in scope has a positive and a negative case (functional documents); in a UAT document every core feature is covered and Appendix B says where the rest is tested. |
| J3 | Each expected result is observable and specific (a value, status or message), not "works correctly". |
| J4 | Steps are numbered and a tester who did not write them can follow them without asking. |
| J5 | Preconditions name the data and the role the case needs. |
| J6 | Appendix A coverage matches the cases: no case without a coverage row, no covered requirement without a case. |
| J7 | The completion summary counts agree with the results in the case table. |
| J8 | Every failed case has a defect with a severity. |
| J9 | Test data is marked as test data and listed for cleanup. |
| J10 | Open points say why they matter and who owns them. |
