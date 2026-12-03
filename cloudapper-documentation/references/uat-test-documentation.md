# UAT test documentation (ISO/IEC/IEEE 29119-3, tailored)

User acceptance testing proves that the solution meets the approved SRS. Three items: a **test plan**, **test cases** derived from acceptance criteria, and a **test completion summary**. Defects are tracked in the ticket system, not in these documents. Skeleton: `templates/uat-test-cases-template.md`.

## Scope: every test deliverable follows this standard (always)

Use this structure for **anything about testing**, not only UAT: test cases of any kind (UAT, functional/system, integration, role, regression, characterization), test plans, requirement or test coverage, traceability to requirements, test data plans, test readiness, test status and completion reports, and internal companions to a customer test document. Never invent another structure; start from the template and tailor it.

| Request | 29119-3 item | Where in the template |
|---|---|---|
| Test plan, scope, approach, entry/exit criteria, schedule, risks | Test plan | 1. Test plan table |
| Test cases (any test level or type) | Test case specification | 2. Test cases, standard columns |
| Coverage, "which requirements are tested", traceability | Test design / traceability | Appendix A. Requirement coverage |
| Test data or environment ready? what must happen before testing | Test data and environment readiness | Test plan rows Environment, Test data, Entry criteria; internal companion section 1 |
| Results, progress, go/no-go | Test status / completion report | 3. Test completion summary |
| Open questions, gaps, not-built features | Test plan risks and issues | Appendix B. Open points; internal companion section 2 |

Rules that apply to every test document:
- **Header** always carries Document ID, version/status, author, what is under test (SRS version, environment) and the line "Standard: Structure based on ISO/IEC/IEEE 29119-3:2021, tailored for CloudApper solutions".
- **Case IDs** are `TC-nn` (characterization cases may use `CH-nn`), numbered per document; when two documents test the same app, say their IDs are independent and quote the document ID with the case number.
- **Columns** are always `TC | Requirement | Title | Preconditions | Steps | Expected result | Actual | Pass/Fail | Tester / date`. Extra columns (e.g. Actual before / Actual after for regression) are added, never replace these.
- **Requirement cell** names the requirement ID and priority (e.g. `FR-ENG-05 · M`); titles mark `(negative)` and `(edge)` cases.
- **Coverage** (Appendix A): one row per requirement in scope with priority, build state (Yes / Partly / Not built / To verify / out of scope) and the cases that cover it; every Must requirement has a positive and a negative case, or the gap is listed in Appendix B.
- **UAT covers core features, not every requirement.** In a UAT document Appendix A is a core feature coverage table (core feature | requirements and rules | test cases), every case maps to one feature, and Appendix B states that non-core requirements are verified by the project team. Full per-requirement coverage belongs in the functional (system) test document.
- **Results** allowed: Pass, Fail, Blocked, Not built (feature missing in the build); the completion summary counts each per priority.
- **Functional (system) test documents** use the same template, grouped by requirement area (2.1, 2.2, ... one per FR group), for the project's own testers.
- **Internal companion** to a customer test document (kept out of the customer copy) uses the same header and these sections: 1. Test readiness (entry criteria still open: action, why, what it blocks), 2. Test plan issues (open questions: question, why, what the answer is needed for), 3. Characterization test cases (template columns, Actual before / Actual after), 4. Test case notes (preconditions and test data per case), 5. Related test documents.
- PDFs of test documents print landscape so the case table stays readable.

## Test plan

0. Document control (link to the SRS version under test).
1. **Scope:** features and requirement IDs in scope; out of scope.
2. **Approach:** who tests (customer key users, PM, solution team), test types (functional, integration with the external test tenant, roles, reports, negative cases, volume where an NFR asks for it).
3. **Environment:** the UAT app, the external system's test tenant, test users per role, devices. Production is never used for testing.
4. **Test data:** where it comes from (synced from the test tenant, prepared records), anonymised; the worked examples from the BRD/SRS.
5. **Entry criteria:** build complete in UAT, configuration loaded, test users ready, integrations reachable.
6. **Exit criteria:** all Must test cases passed; no open critical or high defects; Should failures accepted in writing.
7. **Schedule and responsibilities.**
8. **Risks** to testing (test tenant data, availability of testers).

## Test cases

| TC | Requirement | Title | Preconditions | Steps | Expected result | Actual | Pass/Fail | Tester / date |
|---|---|---|---|---|---|---|---|---|

Rules:
- At least one test case per acceptance criterion; Must requirements get positive and negative cases.
- Steps use the exact screen, button and status names.
- Expected results are observable (status value, amount, email received, record in the external system).
- Include role tests (a user who must not see or do something) and integration tests (data reaches or arrives from the external system).
- Include time-based cases: schedules, cut-offs, time zone edges, rerun of the same period.

## Test completion summary

| Item | Content |
|---|---|
| Executed / passed / failed / blocked | Counts per priority |
| Open defects | Ticket links with severity |
| Accepted deviations | What, why, who accepted |
| Recommendation | Go / go with conditions / no go |
| Sign-off | Customer owner, PM, date |

Update the SRS traceability matrix with the TC results.

## Customer user-testing variant (added 2026-12-03)

When the customer asks for a non-technical test reference for its own users (nobody fills it on paper), write a companion document next to the full functional test document:
- Per case: heading `TC-nn <plain name>` and a two-column block with four rows: What this test checks / Before you start / Steps / What you should see. No Actual, Pass/Fail or Tester columns, no build-state appendix, no completion summary (they stay in the full document).
- Keep only cases a business user can run and judge from screens; leave out internal-processing checks (run logs, queues, credentials), cases needing a controlled setup by the project team, functions not built, and cases whose expected result is still "to verify" (or keep them and say so; ask the owner which). Keep the TC numbers so both documents trace, and say once in the intro that missing numbers are run by the project team.
- Intro in plain terms: purpose, who tests, environment and roles, overnight timing, test data prefix, where things are, the policy values in words.
- `check_doc.py uat-test-cases` then fails D1 (no plan/summary sections) and D10 (columns) by design; record that as tailoring.
