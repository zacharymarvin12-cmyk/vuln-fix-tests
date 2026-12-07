"""OPTIONAL (make full): re-derive the E3 classifier output for all 6,676 test-touching commits from the LOCAL clones with the
frozen e3.classify_all(), offline: e3.prefetch is replaced by a check that only COUNTS blobs missing locally (the original
prefetch would fetch them from GitHub). Then re-score E3 on the re-derived classification and compare both with the cached files."""
import os, sys, json, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
import contextlib, io
with Timer('full_e3_classify'):
    sys.path.insert(0, DEPTH); sys.path.insert(1, PROJ); import e3
    W = stage_dir('full_e3'); missing = {}
    orig_prefetch = e3.prefetch
    def offline_prefetch(repo, hs):
        need = set()
        for h in hs:
            par = e3._git(repo, 'rev-parse', '-q', '--verify', f'{h}^1').stdout.strip() or e3.EMPTY_TREE
            for l in e3._git(repo, 'diff-tree', '-r', '--no-renames', par, h).stdout.split('\n'):
                if not l.startswith(':'): continue
                meta, path = l.split('\t', 1); f = meta.split()
                if e3.is_test_code(path) or e3.is_test_path2(path) or (path.endswith('.rs') and e3.is_prod_path2(path)):
                    need.update(o for o in (f[2], f[3]) if set(o) != {'0'})
        if need:
            p = subprocess.run(['git', '-C', repo, 'cat-file', '--batch-check=%(objectname) %(objecttype)'], input='\n'.join(sorted(need)) + '\n',
                               capture_output=True, text=True)
            m = sum(l.endswith(' missing') for l in p.stdout.split('\n'))
            if m: missing[repo] = m
    e3.prefetch = offline_prefetch
    M = json.load(open(f'{PROJ}/out/matched.json'))
    with contextlib.redirect_stdout(io.StringIO()): C = e3.classify_all(M, out=f'{W}/e3_classified.json')
    old = json.load(open(f'{DEPTH}/out/e3_classified.json'))
    diff = sorted(h for h in set(old) | set(C) if old.get(h) != C.get(h))
    rep = {'classified': len(C), 'cached': len(old), 'identical': C == old, 'n_differ': len(diff), 'differ_examples': diff[:10],
           'repos_with_missing_blobs': len(missing), 'missing_blobs': sum(missing.values())}
    print('e3 classify', json.dumps(rep))
with Timer('full_e3_rescore'):
    env = {**os.environ, 'E3_CLASSIFIED': f'{W}/e3_classified.json'}
    p = subprocess.run([sys.executable, f'{REPRO}/stages/e3_score.py'], env=env, capture_output=True, text=True)
    if p.returncode: sys.exit(p.stderr[-800:])
    new = json.load(open(f'{OUT}/e3_results.json')); rep['e3_results_identical_after_reclassify'] = new == json.load(open(f'{DEPTH}/out/e3_results.json'))
    print('e3 rescore identical:', rep['e3_results_identical_after_reclassify'])
    subprocess.run([sys.executable, f'{REPRO}/stages/e3_score.py'], capture_output=True, text=True, check=True)   # restore cached-input outputs
dump(rep, 'full_e3_classify.json')
