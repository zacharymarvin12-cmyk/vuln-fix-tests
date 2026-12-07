#!/usr/bin/env python3
"""Re-score addendum E5 offline from this package and compare with the shipped results.
  python3 addendum-e5/rescore_e5.py OUTDIR      (use the .venv built from repro-bundle/requirements.lock)
The E5 scripts (E5_second_labeller/e5.py, recompute_supplements.py) are shipped byte-identical to the hashed versions
(E5_second_labeller/E5.sha256). They hard-code the lab layout: e5.py takes the DEPTH folder as its own parent folder and reads
/workspace/lab/_lib. This runner reads their source and changes, IN MEMORY only: DEPTH -> repro-bundle/lab/c_vfc_tests_confirm/depth
(the frozen bundle, which holds matched.json, the E3 sealed key and e3_classified.json), /workspace/lab/_lib -> repro-bundle/lab/_lib,
and the output folder of recompute_supplements.py -> OUTDIR. Labels, sealed keys, seeds (20261125) and B = 2000 are unchanged.
Checks: (1) every non-packet file in E5.sha256 matches (the two INSTRUCTIONS.md files listed in E5_second_labeller/REDACTIONS.tsv,
where one internal agent id was redacted for release, must instead match their release sha256 there); (2) e5 score_core (the body of `e5.py score`) equals
out/e5_results.REBUILT_20261126.json on every field; (3) recompute_supplements.py reproduces both RECOMPUTED JSONs byte for byte.
Exit 0 = all three hold. The labelling packets (third-party diffs) are not shipped and are not needed for scoring."""
import hashlib, json, os, sys, types
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
E = os.path.join(HERE, 'E5_second_labeller'); LAB = os.path.join(ROOT, 'repro-bundle', 'lab')
DEPTH = os.path.join(LAB, 'c_vfc_tests_confirm', 'depth'); OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
reg = [l.split(None, 1) for l in open(os.path.join(E, 'E5.sha256')) if l.strip() and not l.startswith('#')]
red = {l.split('\t')[0]: l.split('\t')[1:3] for l in open(os.path.join(E, 'REDACTIONS.tsv')).read().splitlines()[1:] if l.strip()}
def ok1(h, p):
    p = p.strip(); s = sha(os.path.join(E, p))
    return s == h or (p in red and red[p][0] == h and red[p][1] == s)
bad = [p for h, p in reg if '/packet/' not in p and not ok1(h, p)]
print(f'(1) E5.sha256: {len(reg)} entries, {len(bad)} mismatches ({len(red)} redacted files matched via REDACTIONS.tsv)', bad or '')
src = open(os.path.join(E, 'e5.py')).read()
for old, new in (("DEPTH = os.path.dirname(HERE)", f"DEPTH = {DEPTH!r}"), ("'/workspace/lab/_lib'", repr(os.path.join(LAB, '_lib')))):
    assert src.count(old) == 1, old; src = src.replace(old, new)
e5 = types.ModuleType('e5'); e5.__file__ = os.path.join(E, 'e5.py'); sys.modules['e5'] = e5
exec(compile(src, e5.__file__, 'exec'), e5.__dict__)
M = e5.load_M(); e5.frame(M); key = json.load(open(e5.KEY)); cls = json.load(open(f'{DEPTH}/out/e3_classified.json'))
o = e5.score_core(key, e5.read_labels(f'{e5.PKT}/labels.csv'), e5.d_terms(M, cls))
json.dump(o, open(f'{OUT}/e5_results.json', 'w'), indent=1, default=float)
got = json.load(open(f'{OUT}/e5_results.json')); ref = json.load(open(os.path.join(E, 'out', 'e5_results.REBUILT_20261126.json')))
ok2 = got == ref
print('(2) e5 score:', 'IDENTICAL to out/e5_results.REBUILT_20261126.json' if ok2 else 'DIFFERS', '| call', got['call'],
      '| kappa', [round(x, 4) for x in got['kappa']], '| D_corr', [round(x, 4) for x in got['D_corr']], '| n_labelled', got['n_labelled'])
rs = open(os.path.join(E, 'recompute_supplements.py')).read()
old = "OUT = f'{HERE}/recompute_20261126'"; assert rs.count(old) == 1; rs = rs.replace(old, f"OUT = {OUT!r}")
for n in ('e5_adjudication.RECOMPUTED_20261126.json', 'e5_blinding.RECOMPUTED_20261126.json'):
    if os.path.exists(f'{OUT}/{n}'): os.remove(f'{OUT}/{n}')
exec(compile(rs, os.path.join(E, 'recompute_supplements.py'), 'exec'), {'__name__': '__main__', '__file__': os.path.join(E, 'recompute_supplements.py')})
ok3 = all(sha(f'{OUT}/{n}') == sha(os.path.join(E, 'recompute_20261126', n)) for n in ('e5_adjudication.RECOMPUTED_20261126.json', 'e5_blinding.RECOMPUTED_20261126.json'))
print('(3) supplements:', 'both RECOMPUTED JSONs byte-identical' if ok3 else 'DIFFER')
sys.exit(0 if (not bad and ok2 and ok3) else 1)
