"""Stage E1: frozen e1.score(out=...) on a copy of depth/out/e1_matched.json (+ DEPTH_PLAN.sha256 gate), then the E1-b HEAD-tree
check recomputed offline with e1_report.headtree (git ls-tree on depth/repos; trees only, no blobs) and e1_report.report()."""
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
import contextlib, io
with Timer('e1_score'):
    sys.path.insert(0, DEPTH); import e1
    e1.gate(); print('DEPTH_PLAN hash gate OK')
    W = stage_dir('e1'); cp(f'{DEPTH}/out/e1_matched.json', f'{W}/e1_matched.json')
    with contextlib.redirect_stdout(io.StringIO()): res = e1.score(out=W)
    print('E1 call:', res['decision']); print('wrote', dump(res, 'e1_results.json'))
with Timer('e1_headtree_report'):
    import e1_report as ER
    F = json.load(open(f'{DEPTH}/data/e1_frame.json')); cl = json.load(open(f'{DEPTH}/data/e1_cloned.json'))
    old = json.load(open(f'{DEPTH}/out/e1_headtree.json'))
    if CLONES:
        ht = ER.headtree(f'{DEPTH}/repos', cl, F['language']); dump(ht, 'e1_headtree.json')
        print('headtree identical to cached:', ht == old)
    else:   # BUNDLE cached mode: depth/repos (3.4 GB) not shipped; E1-b HEAD-tree input taken from the cached extract, NOT recomputed
        ht = old; dump(ht, 'e1_headtree.json'); open(f'{OUT}/CACHED_NOT_RECOMPUTED.txt', 'a').write('e1_headtree.json: copied from cached depth/out/e1_headtree.json (needs depth/repos)\n')
        print('headtree: CACHED (depth/repos not present); e1_report recomputed from the cached headtree')
    print('wrote', dump(ER.report(res, ht), 'e1_report.json'))
