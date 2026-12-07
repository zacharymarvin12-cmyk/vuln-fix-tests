"""Stage E3: frozen e3.score_core() exactly as e3.score() but reading copies; E3.sha256 gate. Inputs: out/matched.json,
depth/out/e3_classified.json (cached classifier output; `make full` re-derives it), out/gate0_lines.json, e3 key + labels.
Then the post-hoc disclosure script depth/e3_disclose.py, run unchanged with cwd = repro/work/e3 (reads local clones, offline)."""
import os, sys, json, csv, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
with Timer('e3_score'):
    sys.path.insert(0, DEPTH); sys.path.insert(1, PROJ); import e3
    e3.gate(); print('E3 hash gate OK')
    W = stage_dir('e3')
    cls_src = os.environ.get('E3_CLASSIFIED', f'{DEPTH}/out/e3_classified.json')
    for s, d in ((f'{DEPTH}/out/e3_key.SEALED.json', 'out/e3_key.SEALED.json'), (cls_src, 'out/e3_classified.json'),
                 (f'{DEPTH}/labelling/e3/labels.csv', 'labelling/e3/labels.csv')): cp(s, f'{W}/{d}')
    M = json.load(open(f'{PROJ}/out/matched.json')); cls = json.load(open(f'{W}/out/e3_classified.json'))
    L = json.load(open(f'{PROJ}/out/gate0_lines.json')); key = json.load(open(f'{W}/out/e3_key.SEALED.json'))
    labels = {r['id']: int(r['label']) for r in csv.DictReader(open(f'{W}/labelling/e3/labels.csv')) if r['label'].strip() in ('0', '1')}
    res = e3.score_core(M, cls, L, key, labels)
    print('E3 call:', res['decision']); print('wrote', dump(res, 'e3_results.json'))
if not CLONES:   # BUNDLE cached mode: e3_disclose reads the local clones (repos/, 8.8 GB), not shipped
    import shutil; shutil.copy2(f'{DEPTH}/out/e3_disclosures.json', f'{OUT}/e3_disclosures.json')
    open(f'{OUT}/CACHED_NOT_RECOMPUTED.txt', 'a').write('e3_disclosures.json: copied from cached depth/out/e3_disclosures.json (needs repos/)\n')
    print('e3_disclose: SKIPPED (repos/ not present); cached e3_disclosures.json copied, NOT recomputed'); sys.exit(0)
with Timer('e3_disclose'):
    p = subprocess.run([sys.executable, f'{DEPTH}/e3_disclose.py'], cwd=W, capture_output=True, text=True)
    open(f'{OUT}/e3_disclose.log', 'w').write(p.stdout + p.stderr)
    if p.returncode: sys.exit(f'e3_disclose failed rc={p.returncode}: {p.stderr[-500:]}')
    print('wrote', dump(json.load(open(f'{W}/out/e3_disclosures.json')), 'e3_disclosures.json'))
