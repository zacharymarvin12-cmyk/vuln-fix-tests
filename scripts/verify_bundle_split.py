#!/usr/bin/env python3
"""Show that repro-bundle/MANIFEST.release.sha256 is the frozen repro-bundle/MANIFEST.sha256 minus exactly the files listed in
repro-bundle/NOT_SHIPPED.tsv (same hashes), and that every file in MANIFEST.release.sha256 is present.
Files restored by scripts/reproduce.sh (decompressed or fetched data) are listed in MANIFEST.release.sha256 and are checked by
`sha256sum -c` after the restore step, not here. Exit 0 = the split is exact."""
import sys
from pathlib import Path
B = Path(__file__).resolve().parent.parent / 'repro-bundle'
frozen = [l.split(None, 1) for l in (B / 'MANIFEST.sha256').read_text().splitlines() if l.strip()]
rel = [l.split(None, 1) for l in (B / 'MANIFEST.release.sha256').read_text().splitlines() if l.strip()]
ns = [r.split('\t') for r in (B / 'NOT_SHIPPED.tsv').read_text().splitlines()[1:] if r.strip()]
f = {p.lstrip('*'): h for h, p in frozen}; r = {p.lstrip('*'): h for h, p in rel}; n = {row[2]: row[0] for row in ns}
ok = True
if set(r) & set(n): print('FAIL: paths in both lists', sorted(set(r) & set(n))[:5]); ok = False
if set(r) | set(n) != set(f): print('FAIL: union differs from the frozen MANIFEST', sorted(set(f) ^ (set(r) | set(n)))[:5]); ok = False
for p, h in list(r.items()) + list(n.items()):
    if f.get(p) != h: print('FAIL: hash differs from the frozen MANIFEST for', p); ok = False
print(f'frozen MANIFEST.sha256: {len(f)} files = {len(r)} in MANIFEST.release.sha256 + {len(n)} not shipped (NOT_SHIPPED.tsv):',
      'EXACT' if ok else 'NOT EXACT')
sys.exit(0 if ok else 1)
