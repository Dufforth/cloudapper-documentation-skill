# Document control (ISO/IEC/IEEE 15289, tailored)

Every deliverable starts with the same control block, so readers know what they hold, how current it is and who approved it.

## Control block

| Field | Content |
|---|---|
| Document ID | `<CUST>-<APP>-<TYPE>-<NNN>`, types: BRD, SRS, UAT, TG (technical guide), PMG (PM guide), AR (analysis report) |
| Title | `<App or project>: <document type>` |
| Version / status | `0.1 Draft` → `0.9 For review` → `1.0 Approved` → `1.1 …` |
| Author | Name and role |
| Customer / project | Name |
| Environment | Production / UAT (for as-built documents) |
| Classification | Internal (default) or Customer-shareable |
| Basis | Sources: sessions with dates, tickets, the app (read-only, date) |
| Standard | "Structure based on <standard>, tailored for CloudApper solutions" |

Then:

**Revision history**

| Version | Date | Author | Change |
|---|---|---|---|

**Review and approval** (BRD, SRS and UAT plan need approval; guides need review only)

| Role | Name | Decision | Date |
|---|---|---|---|

## Versioning rules

- Minor version (0.1 → 0.2, 1.0 → 1.1) for each reviewed change; major version (→ 2.0) for a new release scope.
- An approved BRD or SRS changes only through a change request: new version, revision row, changed requirements marked *(changed in vX.Y)*, and a fresh approval.
- Never reuse a requirement, finding or test ID. Deleted requirements stay in the table with status **Withdrawn**.

## IDs used across documents

| Prefix | Meaning | Defined in |
|---|---|---|
| BO-n | Business objective | BRD |
| BR-n | Business rule | BRD |
| StR-n | Stakeholder requirement | BRD |
| FR-nn | Functional requirement | SRS |
| NFR-nn | Non-functional (quality) requirement | SRS |
| IF-nn | Interface requirement | SRS |
| DR-nn | Data requirement | SRS |
| CON-n, AS-n, DEP-n | Constraint, assumption, dependency | BRD / SRS |
| OI-n | Open issue | any |
| TC-nn | Test case | UAT |
| F-nn | Finding | Technical guide, analysis report |
| R-nn | Risk | PM guide |

### Linked ID references (mandatory, added 2026-12-02)

Readers must be able to understand an ID where it is used, without searching for it.

- **Every mention of an ID is a link** to the row that defines it, in the same document or another one, with the definition text as the link title (shown on hover): `[Q41](../docs/Open-Questions.md#q41 "Q41: Which UKG fields hold … ?")`. This applies to every ID: the standard prefixes above and any project prefix (Qn questions, C-n conflicts, A-n actions, DEC-n decisions, G-n gaps…).
- **The defining row carries an anchor** in its first cell: `| <a id="q41"></a>Q41 | … |`. Anchor = the ID in lower case.
- **The ID in its own defining row stays unlinked**; other IDs in that row are linked.
- **Title text:** the first one or two cells after the ID, Markdown removed, double quotes turned into single quotes, cut at about 230 characters.
- **Not linked:** code spans, code blocks (diagrams), text to paste into an email or another system (local links break there).
- **How:** `python scripts/link_ids.py --def "<ID regex>=<defining file>" … --files <documents> [--plain-between-rules <email draft>]`. It adds anchors and links, keeps existing ones, is safe to re-run, and lists references with no definition row (fix those or define them). PDF exports keep the links; the hover title shows only in Markdown/HTML viewers.
- **Before delivery:** run it on every document that mentions IDs; a second run must add no links.

## Storage

Keep documents with the project, in Markdown, versioned. Generate PDF only when requested; the PDF carries the same version as the Markdown it was built from.
