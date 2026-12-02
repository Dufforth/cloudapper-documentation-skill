"""Deterministic pass/fail checks (D-checks) for a finished document.

Usage: python check_doc.py <doc-type> <file.md>
  doc-type: pm-guide, technical-guide, uat-test-cases, brd, srs (more: add an entry to TYPES)
Prints one line per check (PASS / FAIL with up to 3 line numbers) and exits 1 if any fail.
The judgment checks (J-checks) in evals/<doc-type>.md are for a clean-context grader.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TYPES = {
    "pm-guide": {
        "template": "templates/pm-guide-template.md",
        "header": ["Audience", "Solution", "As of", "Sources", "Technical guide", "Author"],
        "standard": r"ISO 21502",
        "health": True,
        "placeholder_section": "Customer communication",
    },
    "technical-guide": {
        "template": "templates/technical-guide-template.md",
        "header": ["Document ID", "Version / status", "Author", r"Environment( read)?"],
        "standard": r"ISO/IEC/IEEE 42010",
        "require": [
            ("D10", r"^\|\s*Symptom\s*\|\s*Likely cause\s*\|\s*What to do\s*\|", "troubleshooting table (Symptom | Likely cause | What to do) missing"),
            ("D11", r"stateDiagram-v2", "status lifecycle diagram missing"),
        ],
    },
    "uat-test-cases": {
        "template": "templates/uat-test-cases-template.md",
        "header": ["Document ID", "Version / status", "Author", "Under test"],
        "standard": r"ISO/IEC/IEEE 29119-3",
        "require": [
            ("D10", r"^\|\s*TC\s*\|\s*Requirement\s*\|\s*Title\s*\|\s*Preconditions\s*\|\s*Steps\s*\|\s*Expected result\s*\|\s*Actual\s*\|\s*Pass/Fail\s*\|\s*Tester / date\s*\|", "test case columns differ from the standard set"),
        ],
        "rows": [
            ("D11", r"TC-\d", lambda c: len(c) >= 9 and c[1] != "" and c[5] != "", "test case without requirement or expected result", r"^\|\s*TC\s*\|\s*Requirement"),
            ("D12", r"TC-\d", lambda c: len(c) >= 8 and re.fullmatch(r"(Pass|Fail|Blocked|Not built)?", re.sub(r"[*_]", "", c[7]), re.I) is not None, "result not Pass, Fail, Blocked or Not built", r"^\|\s*TC\s*\|\s*Requirement"),
        ],
    },
    "brd": {
        "template": "templates/brd-template.md",
        "header": ["Document ID", "Version / status", "Author", "Customer / project", "Basis"],
        "standard": r"ISO/IEC/IEEE 29148",
        "rows": [
            ("D10", r"BO-\d", lambda c: len(c) >= 3 and re.search(r"\d", " ".join(c[2:])) is not None, "business objective without a number in its measure", r"\|\s*Measure\b"),
        ],
    },
    "srs": {
        "template": "templates/srs-template.md",
        "header": ["Document ID", "Version / status", "Author", "Customer / project", "Basis"],
        "standard": r"ISO/IEC/IEEE 29148",
        "rows": [
            ("D10", r"FR-\d", lambda c: len(c) >= 5 and all(c[i] for i in (1, 2, 3, 4)), "functional requirement missing priority, source or acceptance criteria", r"Acceptance"),
            ("D11", r"N?FR-\d", lambda c: not re.search(r"\b(should|user-friendly|flexible|as appropriate|real[- ]time|handle|support)\b", c[1] if len(c) > 1 else "", re.I), "vague wording (should, user-friendly, flexible, as appropriate, real time, handle, support)"),
            ("D12", r"NFR-\d", lambda c: re.search(r"\d", " ".join(c[1:])) is not None, "non-functional requirement without a number"),
        ],
    },
}
FORBIDDEN = r"\b(Claude|Anthropic|ChatGPT|AI assistant|Playwright|Selenium|Puppeteer|subagent|as requested|per (your )?instructions|I (tested|checked|found|reviewed|read|ran|built|wrote)|I'm|I've|we (ran|scripted))\b"
SCRIPTS = r"\b[\w-]+\.(py|js|ps1|sh|qmd)\b|[A-Za-z]:\\|~/\.claude|\bclients/[\w-]+/"
SECRETS = r"(?i)(password|passwd|secret|api[_-]?key|client[_-]?secret|bearer)\s*[:=]\s*\S{4,}|eyJ[\w-]{20,}\.[\w-]{10,}"
IDS = r"\b(Q\d{1,3}|(?:R|F|C|A|DEC|OI|AS|BO|StR|BR|FR|NFR|IF|TC|CON|DEP)-\d{1,3})\b"


def lines_matching(lines, pat, skip=None):
    rx = re.compile(pat)
    return [i + 1 for i, l in enumerate(lines) if rx.search(l) and not (skip and skip(l))]


def _section_flags(lines, title):
    """True for lines inside the numbered section named `title` (None: no section)."""
    flags, cur = [], False
    for l in lines:
        if l.startswith("## "):
            cur = bool(title) and bool(re.match(r"## \d+\.\s*" + re.escape(title), l, re.I))
        flags.append(cur)
    return flags


def main(doc_type, path):
    cfg = TYPES[doc_type]
    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()
    # blank out fenced code (diagrams); for D3 also the section whose message templates may hold {placeholders}
    masked, fence = [], False
    for l in lines:
        if l.startswith("```"):
            fence = not fence
            masked.append("")
            continue
        masked.append("" if fence else l)
    no_tmpl = [("" if in_t else l) for l, in_t in zip(masked, _section_flags(lines, cfg.get("placeholder_section")))]
    results = []

    def add(cid, fails, note=""):
        results.append((cid, fails, note))

    # D1 sections in order
    tmpl = (ROOT / cfg["template"]).read_text(encoding="utf-8")
    want = [re.sub(r"^##\s+\d+\.\s*", "", h).strip().lower() for h in re.findall(r"^## \d+\..*$", tmpl, re.M)]
    got = [re.sub(r"^##\s+\d+\.\s*", "", h).strip().lower() for h in re.findall(r"^## \d+\..*$", text, re.M)]
    pos, missing = -1, []
    for w in want:
        idx = next((i for i, g in enumerate(got) if i > pos and g.startswith(w[:12])), None)
        if idx is None:
            missing.append(w)
        else:
            pos = idx
    add("D1", [], "missing or out of order: " + "; ".join(missing) if missing else "")
    if missing:
        results[-1] = ("D1", ["-"], results[-1][2])

    # D2 header rows filled
    head = "\n".join(lines[:30])
    bad = [k for k in cfg["header"] if not re.search(r"^\|\s*" + (k if "(" in k else re.escape(k)) + r"\s*\|\s*[^|\s{][^|]*\|", head, re.M | re.I)]
    add("D2", ["-"] if bad else [], "empty or missing: " + ", ".join(bad) if bad else "")

    add("D3", lines_matching([re.sub(r"`[^`]*`", "", l) for l in no_tmpl], r"\{[A-Za-z][^}]{0,40}\}"))
    add("D4", lines_matching(masked, FORBIDDEN))
    add("D5", lines_matching(masked, SCRIPTS))
    add("D6", lines_matching(masked, SECRETS))

    # D7 unlinked IDs (skip defining rows, links, anchors, headings, code)
    unlinked = []
    for i, l in enumerate(masked):
        if l.startswith("#") or not l:
            continue
        defining = re.match(r"^\|\s*(?:<a id=[^>]*></a>\s*)?" + IDS + r"\s*\|", l)
        stripped = re.sub(r"\[[^\]]*\]\([^)]*\)|<a [^>]*>|`[^`]*`|\([^)]*#[^)]*\)", "", l)
        found = re.findall(IDS, stripped)
        if defining:
            found = found[1:]
        if found:
            unlinked.append(i + 1)
    add("D7", unlinked)

    if cfg.get("health"):
        hl = [l for l in lines[:80] if re.match(r"^\|\s*Health\s*\|", l, re.I)]
        ok = len(hl) == 1 and len(re.findall(r"🟢|🟠|🔴|\b(green|amber|red)\b", hl[0], re.I)) == 1
        add("D8", [] if ok else ["-"], "" if ok else (hl[0].strip() if hl else "no Health row"))
    add("D9", [] if re.search(cfg["standard"], text) else ["-"], "" if re.search(cfg["standard"], text) else "standard line missing")

    # D10+ type-specific: required text, and table rows (by ID prefix) that must pass a cell test
    for cid, pat, desc in cfg.get("require", []):
        ok = re.search(pat, text, re.M | re.I)
        add(cid, [] if ok else ["-"], "" if ok else desc)
    # table header for each line (the row above the |---| separator), so row checks only read the defining table
    headers, cur = [], ""
    for i, l in enumerate(masked):
        if not l.startswith("|"):
            cur = ""
        elif re.match(r"^\|\s*:?-{3,}", l) and i > 0:
            cur = masked[i - 1]
        headers.append(cur)
    for row in cfg.get("rows", []):
        cid, prefix, test, desc = row[:4]
        table = row[4] if len(row) > 4 else None
        bad = []
        for i, l in enumerate(masked):
            if table and not re.search(table, headers[i], re.I):
                continue
            if re.match(r"^\|\s*(?:<a id=[^>]*></a>\s*)?" + prefix, l):
                cells = [c.strip() for c in l.strip().strip("|").split("|")]
                if not test(cells):
                    bad.append(i + 1)
        add(cid, bad, desc if bad else "")

    failed = 0
    for cid, fails, note in results:
        if fails:
            failed += 1
            where = "" if fails == ["-"] else " lines " + ",".join(map(str, fails[:3])) + (f" (+{len(fails)-3})" if len(fails) > 3 else "")
            print(f"{cid} FAIL{where}{': ' + note if note else ''}")
        else:
            print(f"{cid} PASS")
    print(f"{len(results) - failed}/{len(results)} pass")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in TYPES:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
