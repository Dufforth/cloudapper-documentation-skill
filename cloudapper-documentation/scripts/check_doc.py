"""Deterministic pass/fail checks (D-checks) for a finished document.

Usage: python check_doc.py <doc-type> <file.md>
  doc-type: pm-guide (more types: add an entry to TYPES)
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
}
FORBIDDEN = r"\b(Claude|Anthropic|ChatGPT|AI assistant|Playwright|Selenium|Puppeteer|subagent|as requested|per (your )?instructions|I (tested|checked|found|reviewed|read|ran|built|wrote)|I'm|I've|we (ran|scripted))\b"
SCRIPTS = r"\b[\w-]+\.(py|js|ps1|sh|qmd)\b|[A-Za-z]:\\|~/\.claude|\bclients/[\w-]+/"
SECRETS = r"(?i)(password|passwd|secret|api[_-]?key|client[_-]?secret|bearer)\s*[:=]\s*\S{4,}|eyJ[\w-]{20,}\.[\w-]{10,}"
IDS = r"\b(Q\d{1,3}|(?:R|F|C|A|DEC|OI|AS)-\d{1,3})\b"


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
    bad = [k for k in cfg["header"] if not re.search(r"^\|\s*" + re.escape(k) + r"\s*\|\s*[^|\s{][^|]*\|", head, re.M | re.I)]
    add("D2", ["-"] if bad else [], "empty or missing: " + ", ".join(bad) if bad else "")

    add("D3", lines_matching(no_tmpl, r"\{[A-Za-z][^}]{0,40}\}"))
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
