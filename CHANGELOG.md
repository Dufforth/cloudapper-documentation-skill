# Change log

CloudApper Documentation Skill. Newest first. Patch for added content, minor for structural changes.

## v1.7.4 (2026-12-08)

**Why:** content update.

**Changed:** `cloudapper-documentation/scripts/md2pdf.py`

## v1.7.3 (2026-12-08)

**Why:** content update.

**Changed:** `cloudapper-documentation/references/style-and-diagrams.md`

## v1.7.2 (2026-12-03)

**Why:** content update.

**Changed:** `cloudapper-documentation/references/uat-test-documentation.md`

## v1.7.1 (2026-12-02)

**Why:** (2026-12-02) SKILL.md Maintaining: self-improving rule (lessons and recurring grader failures become references, templates or eval checks; pending note; the end-of-reply hook versions, logs, commits and pushes). Why: the skill only improved when a session was asked to change it.

**Changed:** `cloudapper-documentation/SKILL.md`

## v1.7.0 (2026-12-02)

**Why:** The PM guide pilot showed the checks catch real gaps cheaply; the other deliverables had the same exposure. Running the script on existing sample documents found real deviations (test result codes outside the allowed set, non-standard test case columns, business objectives and non-functional requirements without numbers, unlinked IDs) with no false positives after tuning.

**Added:** `evals/technical-guide.md`, `evals/uat-test-cases.md`, `evals/brd.md`, `evals/srs.md` (script checks plus 10 grader checks each).

**Changed:** `scripts/check_doc.py`: the four new document types; type-specific checks (required tables, per-row tests read only from the defining table); header keys may be patterns; placeholders inside code spans ignored; more ID prefixes (BO, StR, BR, FR, NFR, IF, TC, CON, DEP). SKILL.md lists the covered types.

## v1.6.0 (2026-12-02)

**Why:** Documents were checked only by the session that wrote them, so missing sections, unlinked IDs, unexplained jargon and contradictions between sections reached the reader. A pilot on one PM guide found 5 real gaps (2 by script, 3 by a clean-context grader) at about 75k grader tokens per round.

**Added:** `evals/pm-guide.md` (9 script checks, 10 grader checks, run order, three-round stop); `scripts/check_doc.py` (D checks per document type; required sections read from the template; skips diagrams and the message-template section for placeholders).

**Changed:** SKILL.md Output defaults: pass/fail evals before delivering.

## v1.5.0 (2026-12-02)

**Why:** Readers could not tell what an ID such as Q41 or C-01 meant without searching another document. Linked IDs are now mandatory in every project.

**Added:** `scripts/link_ids.py`: adds `<a id>` anchors to defining table rows and turns every ID reference into a link with the definition as hover title; skips code, existing links and email-paste blocks; safe to re-run; lists IDs with no definition.

**Changed:** SKILL.md Output defaults (mandatory linked IDs); `references/document-control.md` new "Linked ID references"; `references/style-and-diagrams.md` quality checklist item.

## v1.4.1 (2026-12-01)

**Why:** Customer UAT should focus on core features.

**Changed:** `references/uat-test-documentation.md`: UAT Appendix A is a core feature coverage table; non-core requirements are verified by the project team; full per-requirement coverage stays in the functional test document.

## v1.4.0 (2026-12-01)

**Why:** Test documents were written in ad-hoc formats; every test request must follow ISO/IEC/IEEE 29119-3.

**Changed:** `references/uat-test-documentation.md` gains "Scope: every test deliverable follows this standard (always)" (request to 29119-3 item to template section; header, ID, column, coverage and result rules; functional and internal-companion structure). Template gains Appendix A requirement coverage and Appendix B open points. SKILL.md table row and description now cover any test document (functional, regression, coverage, readiness, completion); PM guide wording shortened to keep the description under 1,024 characters.

## v1.3.1 (2026-11-10)

**Changed:** repository is public; README contributing note updated (no access request needed to use it).

## v1.3.0 (2026-11-10)

**Why:** Everything needed to produce documents comes with the skill, and a new user can install it from the README alone.

**Added:** `templates/report-quarto/` (report layout for analysis and test reports: PDF and HTML, charts, annotated screenshots, link filter); `scripts/md2pdf.py` (plain Markdown to PDF); style guide sections for Quarto reports and quick PDFs; README installation guide (Git, Claude Code, Node, Playwright and Chromium, Playwright MCP, Quarto, Python packages, Poppler), checks and troubleshooting.

## v1.2.2 (2026-11-10)

**Changed:** repository moved to `Dufforth/cloudapper-documentation-skill`; install and access instructions updated.

## v1.2.1 (2026-11-10)

**Changed:** skill folder and skill name renamed to `cloudapper-documentation`, matching the repository name; install instructions updated.

## v1.2.0 (2026-11-10)

**Why:** The repository is named CloudApper Documentation Skill and is dedicated to analysis and documentation.

**Changed:** repository renamed to `cloudapper-documentation-skill`; README and change log rewritten around the documentation deliverables; skill title updated.

## v1.1.1 (2026-11-10)

**Why:** Keep every document focused on describing and analysing a solution as it is.

**Changed:** technical guide section 7 describes the observed workflow dependencies; findings recommend the outcome needed and the owner; SKILL.md states the scope; README, CONTRIBUTING and the pull request template updated.

## v1.1.0 (2026-11-09)

**Why:** Cover the full document set of a CloudApper solution, each document following a tailored ISO/IEC/IEEE standard: requirements for the team, test documents to accept the solution, and guides for solution engineers and PMs.

**Added:**
- `references/standards-map.md`: chosen standards (29148, 25010, 42010, 26514, 29119-3, 15289, 21502, 12207), document life cycle, tailoring decisions.
- `references/document-control.md`: control block, versioning, IDs shared across documents.
- `references/requirements-engineering.md`, `business-requirements.md`, `srs.md`, `uat-test-documentation.md`: process, requirement quality rules, priority and source confidence, acceptance criteria, traceability, change control, elicitation questions, ISO 25010 quality checklist.
- Templates: BRD, SRS (Markdown and PDF layout with non-functional and data sections), UAT plan and test cases.
- Technical guide: ISO/IEC/IEEE 42010 architecture views; PM guide: ISO 21502 mapping; read-only analysis: walkthrough and screenshot practices.
- Manager guide 1.1: full document set, standards table, requirements process.

## v1.0.0 (2026-11-09)

**Why:** A skill for understanding, analysing and documenting CloudApper solutions, shareable with solution engineers, analysts and managers.

**Added:** `cloudapper-documentation` skill (rules, process, deliverables); references for reading an app, read-only analysis, technical guide, PM handover guide, analysis checklist, style and diagrams; templates for both guides; Markdown-to-PDF script; documentation method for managers in `docs/`.
