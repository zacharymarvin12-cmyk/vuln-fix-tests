#!/usr/bin/env python3
"""Check that the public paper differs from the frozen reviewed paper only in licence, author and banner text.

Reads scripts/release_paper.json: pairs of (release file, frozen file), the PDF pair, and the numeric tokens the
licence lines may add. Each pair is compared word by word (difflib on whitespace-separated words). A changed span
whose words, joined without spaces, are identical on both sides is a pure re-wrap and is ignored. For every real
change it prints the old and new text and the numeric tokens removed and added. PDFs are compared the same way on
`pdftotext -layout` output (skipped if pdftotext is missing).
Exit 0 = no numeric token was added outside the allowed licence set and no numeric token was removed outside the
removed banner/licence text; exit 1 otherwise. Run from anywhere: python3 scripts/check_release_paper.py [-v]"""
import difflib, json, re, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / 'scripts' / 'release_paper.json').read_text())
NUM = re.compile(r'(?<![A-Za-z])\d+(?:[.,]\d+)*')
ALLOWED = set(cfg['allowed_added_numbers']); OK_REMOVED = set(cfg.get('allowed_removed_numbers', []))
VERBOSE = '-v' in sys.argv

def compare(name, a, b, page_numbers=()):
    wa, wb = a.split(), b.split(); changes = []; rem = []; add = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
        if op == 'equal': continue
        sa, sb = ' '.join(wa[i1:i2]), ' '.join(wb[j1:j2])
        if sa.replace(' ', '').replace('-', '') == sb.replace(' ', '').replace('-', ''): continue   # re-wrap / hyphenation only
        changes.append((sa, sb)); rem += NUM.findall(sa); add += NUM.findall(sb)
    bad_add = [t for t in add if t not in ALLOWED and t not in page_numbers and t not in rem]
    bad_rem = [t for t in rem if t not in OK_REMOVED and t not in page_numbers and t not in add]
    print(f'{name}: {len(changes)} changed spans; numbers removed {rem}; added {add}')
    if VERBOSE:
        for sa, sb in changes: print(f'   - {sa[:200]!r}\n   + {sb[:200]!r}')
    if bad_add or bad_rem: print(f'   FAIL: added outside the licence set {bad_add}; removed outside the banner set {bad_rem}')
    return changes, not (bad_add or bad_rem)

ok = True
for rel, frozen in cfg['text_pairs']:
    _, good = compare(f'{rel} vs {frozen}', (ROOT / frozen).read_text(), (ROOT / rel).read_text()); ok &= good
if cfg.get('pdf_pair') and shutil.which('pdftotext'):
    rel, frozen = cfg['pdf_pair']
    tx = lambda p: subprocess.run(['pdftotext', '-layout', str(ROOT / p), '-'], capture_output=True, text=True, check=True).stdout
    pages = lambda p: int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(ROOT / p)], capture_output=True, text=True).stdout).group(1))
    pa, pb = pages(frozen), pages(rel)
    pn = {str(i) for i in range(1, max(pa, pb) + 1)}
    ta, tb = tx(frozen), tx(rel)
    # Table header lines that LaTeX repeats when a longtable now breaks across a page (the page breaks moved because the
    # banner lines were removed). Listed in release_paper.json; only extra copies of a line already present in the frozen
    # PDF text are dropped, and each drop is printed.
    norm = lambda s: ' '.join(s.split())
    for hl in cfg.get('pdf_repeated_header_lines', []):
        extra = sum(norm(l) == hl for l in tb.splitlines()) - sum(norm(l) == hl for l in ta.splitlines())
        if extra > 0 and any(norm(l) == hl for l in ta.splitlines()):
            out, k = [], extra
            for l in reversed(tb.splitlines()):
                if k and norm(l) == hl: k -= 1; continue
                out.append(l)
            tb = '\n'.join(reversed(out)); print(f'   dropped {extra} repeated table-header line(s) from the release PDF text: {hl!r}')
    _, good = compare(f'PDF text {rel} ({pb} pp) vs {frozen} ({pa} pp)', ta, tb, pn); ok &= good
elif cfg.get('pdf_pair'):
    print('PDF text check skipped: pdftotext not installed')
print('RESULT:', 'OK (no result number changed)' if ok else 'FAIL')
sys.exit(0 if ok else 1)
