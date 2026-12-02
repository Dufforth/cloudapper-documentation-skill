"""Link ID references (Q41, C-01, A-46, F-03, FR-12, OI-3 ...) to the table row that defines them.

Each reference becomes  [Q41](path/to/Defs.md#q41 "Q41: <definition text>")  so the reader can
hover to read the definition and click to open the list. The defining row gets an
<a id="q41"></a> anchor in its first cell. Idempotent: existing links and anchors are kept.

Usage:
  python link_ids.py --def "Q\\d{1,3}|C-0\\d=docs/Open-Questions.md" --def "F-\\d{2}=docs/Technical-Guide.md" \
                     --files docs/Plan.md docs/Status.md [--plain-between-rules docs/Email-Draft.md]

  --def   <ID regex>=<file that defines them in table rows starting with the ID>; repeat per file.
          Files given in --def are also linked (their own IDs stay unlinked in their defining row).
  --files Documents whose references are linked.
  --plain-between-rules  Documents whose text between '---' lines stays plain (text to paste
          into an email, where local links break).
Prints: anchors found, links added per file, references with no definition.
"""
import argparse, os, re, pathlib

ap = argparse.ArgumentParser()
ap.add_argument('--def', dest='defs', action='append', required=True)
ap.add_argument('--files', nargs='*', default=[])
ap.add_argument('--plain-between-rules', nargs='*', default=[])
a = ap.parse_args()

defs = []
for d in a.defs:
    pat, f = d.rsplit('=', 1)
    defs.append((pat, pathlib.Path(f).resolve()))
all_pat = '|'.join(p for p, _ in defs)
REF = re.compile(r'(?<![\w\[#-])(' + all_pat + r')(?![\w-])')


def clean(s, n=230):
    s = re.sub(r'<a id="[^"]*"></a>', '', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'\*\*|`|&nbsp;', '', s).replace('"', "'").replace('|', ' - ')
    s = re.sub(r'\s+', ' ', s).strip(' -')
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + '…'


index = {}  # id -> (file, anchor, title)
for pat, path in defs:
    lines = path.read_text(encoding='utf-8').split('\n')
    row = re.compile(r'^\|\s*(?:<a id="[^"]*"></a>)?\s*(' + pat + r')(?![\w-])')
    changed = False
    for i, line in enumerate(lines):
        m = row.match(line)
        if not m or m.group(1) in index:
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        title = clean(' | '.join([c for c in cells[1:] if c][:2]))
        if not title:
            continue  # empty row (e.g. an answer log not filled in yet)
        ident, anchor = m.group(1), m.group(1).lower()
        index[ident] = (path, anchor, title)
        if f'<a id="{anchor}">' not in line:
            lines[i] = re.sub(r'^\|\s*', f'| <a id="{anchor}"></a>', line, count=1)
            changed = True
    if changed:
        path.write_text('\n'.join(lines), encoding='utf-8')


def link_file(path, plain_between_rules):
    out, in_code, in_plain, n, missing = [], False, False, 0, set()
    for line in path.read_text(encoding='utf-8').split('\n'):
        if line.startswith('```'):
            in_code = not in_code
        if plain_between_rules and line.strip() == '---':
            in_plain = not in_plain
        if in_code or in_plain:
            out.append(line); continue
        mdef = re.match(r'^\|\s*(?:<a id="[^"]*"></a>)?\s*(' + all_pat + r')(?![\w-])', line)
        own = mdef.group(1) if mdef and mdef.group(1) in index and index[mdef.group(1)][0] == path else None
        # keep code spans and links (including '...' titles that contain brackets) as they are
        parts = re.split(r'(`[^`]*`|\[[^\]]*\]\([^)\s]*(?:\s+"[^"]*")?\))', line)
        state = {'own_done': False}
        for j in range(0, len(parts), 2):
            def sub(m):
                nonlocal n
                ident = m.group(1)
                if ident == own and not state['own_done']:
                    state['own_done'] = True
                    return ident
                if ident not in index:
                    missing.add(ident); return ident
                target, anchor, title = index[ident]
                href = ('' if target == path else os.path.relpath(target, path.parent).replace('\\', '/')) + '#' + anchor
                n += 1
                return f'[{ident}]({href} "{ident}: {title}")'
            parts[j] = REF.sub(sub, parts[j])
        out.append(''.join(parts))
    path.write_text('\n'.join(out), encoding='utf-8')
    return n, missing


targets = {pathlib.Path(f).resolve(): False for f in a.files}
targets.update({pathlib.Path(f).resolve(): True for f in a.plain_between_rules})
targets.update({p: targets.get(p, False) for _, p in defs})
report, unresolved = {}, set()
for p, plain in targets.items():
    k, miss = link_file(p, plain)
    report[p.name] = k
    unresolved |= miss
print('anchors:', len(index), '| links added:', report, '| no definition:', sorted(unresolved) or 'none')
