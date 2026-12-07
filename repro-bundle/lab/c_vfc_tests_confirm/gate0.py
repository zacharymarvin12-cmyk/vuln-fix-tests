"""GATE0 (secondary / exploratory relative to PREREG.md; spec GATE0.md, hashed in GATE0.sha256 before any scoring).
Question: does the primary D survive (a) matching on diff size in lines changed and (b) adjustment for the per-repo test-touch base
rate and size jointly (repo fixed-effects linear probability model)? Runs only after --score returns GO. Pure functions are tested
in test_gate0.py with synthetic known answers."""
import json, math, os, subprocess, sys
import numpy as np
HERE = '/workspace/lab/c_vfc_tests_confirm'
sys.path.insert(0, HERE); sys.path.append('/workspace/lab/_lib')
SEED = 20261119; B = 2000
LBIN_EDGES = (0, 2, 5, 10, 20, 50, 100, 300)          # L=0 -> bin 0; 1-2 -> 1; 3-5 -> 2; ...; 101-300 -> 7; 301+ -> 8
SHRINK_MAX = 0.5                                        # KILL if an estimate < 0.5 x primary D

def lbin(L):
    """Frozen lines-changed bins over production files (added + deleted lines; binary files count 0)."""
    if L <= 0: return 0
    for i, e in enumerate(LBIN_EDGES[1:], 1):
        if L <= e: return i
    return len(LBIN_EDGES)

def parse_numstat(text, is_prod):
    """Sum added+deleted over production paths in `git diff --numstat` output; binary ('-') lines count 0."""
    tot = 0
    for l in text.split('\n'):
        p = l.split('\t')
        if len(p) < 3 or not is_prod(p[2]): continue
        if p[0] != '-' and p[1] != '-': tot += int(p[0]) + int(p[1])
    return tot

def _git(repo, *a, inp=None, timeout=1800, nolazy=False):
    env = {**os.environ, 'GIT_NO_LAZY_FETCH': '1'} if nolazy else None
    return subprocess.run(['git', '-C', repo, *a], input=inp, capture_output=True, text=True, timeout=timeout, errors='replace', env=env)

def lines_changed(repo, commits, is_prod, empty_tree='4b825dc642cb6eb9a060e54bf8d69288fbee4904'):
    """{hash: L} for the given commits (first-parent diff, production files only). In blobless clones the needed blob ids are
    collected with diff-tree (no blob reads) and fetched in batches of 2000 via `git fetch --stdin` from the promisor remote
    before numstat runs, so numstat never triggers one-by-one lazy fetches."""
    need, pairs = set(), {}
    for h in commits:
        par = _git(repo, 'rev-parse', '-q', '--verify', f'{h}^1').stdout.strip() or empty_tree
        pairs[h] = par
        for l in _git(repo, 'diff-tree', '-r', '--no-renames', par, h).stdout.split('\n'):
            if not l.startswith(':'): continue
            meta, path = l.split('\t', 1); f = meta.split()
            if is_prod(path):
                for oid in (f[2], f[3]):
                    if set(oid) != {'0'}: need.add(oid)
    if need and _git(repo, 'config', '--get', 'remote.origin.promisor').stdout.strip() == 'true':
        miss = [l.split()[0] for l in _git(repo, 'cat-file', '--batch-check=%(objectname) %(objecttype)', inp='\n'.join(sorted(need)) + '\n',
                                           nolazy=True).stdout.split('\n') if l.endswith(' missing')]
        for i in range(0, len(miss), 2000):
            _git(repo, '-c', 'fetch.negotiationAlgorithm=noop', 'fetch', '--no-tags', '--no-write-fetch-head', '--recurse-submodules=no',
                 '--filter=blob:none', '--stdin', 'origin', inp='\n'.join(miss[i:i + 2000]) + '\n')
    return {h: parse_numstat(_git(repo, 'diff', '--numstat', '--no-renames', pairs[h], h).stdout, is_prod) for h in commits}

def size_matched_rows(cases, controls, L, adjacent=False):
    """Rows (d_i, repo_id, y_i, mean y_ctrl) keeping, for each case, only its drawn primary controls in the same L-bin
    (adjacent=True: |bin difference| <= 1, sensitivity). Cases with no kept control drop out."""
    by = {}
    for c in controls: by.setdefault(c['case'], []).append(c)
    repos = sorted({k['repo'] for k in cases}); rid = {r: i for i, r in enumerate(repos)}; R = []
    for k in cases:
        bk = lbin(L[k['h']])
        kept = [c for c in by.get(k['case'], []) if (abs(lbin(L[c['h']]) - bk) <= 1 if adjacent else lbin(L[c['h']]) == bk)]
        if kept: R.append((k['y'] - np.mean([c['y'] for c in kept]), rid[k['repo']], k['y'], np.mean([c['y'] for c in kept])))
    return np.array(R).reshape(-1, 4)

def primary_rows(cases, controls):
    by = {}
    for c in controls: by.setdefault(c['case'], []).append(c)
    repos = sorted({k['repo'] for k in cases}); rid = {r: i for i, r in enumerate(repos)}; R = []
    for k in cases:
        cc = by.get(k['case'], [])
        if cc: R.append((k['y'] - np.mean([c['y'] for c in cc]), rid[k['repo']], k['y'], np.mean([c['y'] for c in cc])))
    return np.array(R).reshape(-1, 4)

def fe_rows(cases, controls, L):
    """Long rows for the FE LPM: columns (y, sec, repo_id, lbin, filebin, weight). Cases weight 1; each case's drawn primary
    controls weight 1/n_controls (every matched set counts as one case-equivalent per arm). Cases without controls are dropped."""
    by = {}
    for c in controls: by.setdefault(c['case'], []).append(c)
    repos = sorted({k['repo'] for k in cases}); rid = {r: i for i, r in enumerate(repos)}; R = []
    for k in cases:
        cc = by.get(k['case'], [])
        if not cc: continue
        R.append((k['y'], 1, rid[k['repo']], lbin(L[k['h']]), k['bin'], 1.0))
        for c in cc: R.append((c['y'], 0, rid[k['repo']], lbin(L[c['h']]), k['bin'], 1.0 / len(cc)))
    return np.array(R, dtype=float).reshape(-1, 6)

def fe_lpm(X, tol=1e-10, max_iter=500):
    """Weighted LPM y = b*sec + repo FE + L-bin FE + file-bin FE, solved by alternating weighted demeaning (Frisch-Waugh).
    Returns b. X columns as in fe_rows."""
    y, s, w = X[:, 0].copy(), X[:, 1].copy(), X[:, 5]
    groups = [X[:, 2].astype(int), X[:, 3].astype(int), X[:, 4].astype(int)]
    def demean(v):
        for _ in range(max_iter):
            old = v.copy()
            for g in groups:
                sw = np.bincount(g, weights=w); sv = np.bincount(g, weights=w * v)
                v = v - (sv / np.where(sw > 0, sw, 1))[g]
            if np.max(np.abs(v - old)) < tol: break
        return v
    yt, st = demean(y), demean(s)
    den = float(np.sum(w * st * st))
    return float('nan') if den <= 1e-12 else float(np.sum(w * st * yt) / den)

def repo_avg(R):
    """Descriptive: within-repo difference averaged with equal repo weights (rows from size_matched_rows)."""
    return float(np.mean([R[R[:, 1] == u, 0].mean() for u in np.unique(R[:, 1])])) if len(R) else float('nan')

def boot_mean(R):
    import stats
    if len(R) == 0: return {'D': float('nan'), 'lo': float('nan'), 'hi': float('nan'), 'n_cases': 0, 'n_repos': 0}
    e, lo, hi = stats.bootstrap_ci(lambda d: float(d[:, 0].mean()), R, clusters=R[:, 1], B=B, seed=SEED)
    return {'D': round(e, 4), 'lo': round(float(lo), 4), 'hi': round(float(hi), 4), 'n_cases': int(len(R)), 'n_repos': int(len(set(R[:, 1])))}

def boot_fe(X):
    import stats
    if len(X) == 0: return {'D': float('nan'), 'lo': float('nan'), 'hi': float('nan')}
    e, lo, hi = stats.bootstrap_ci(fe_lpm, X, clusters=X[:, 2], B=B, seed=SEED)
    return {'D': round(e, 4), 'lo': round(float(lo), 4), 'hi': round(float(hi), 4), 'n_rows': int(len(X)), 'n_repos': int(len(set(X[:, 2])))}

def gate0_decide(D_primary, size, fe):
    """PASS iff BOTH legs (size-matched D_size, FE LPM D_fe) have CI-lo > 0 AND point >= 0.5 x D_primary. Otherwise KILL.
    NOT_APPLICABLE if D_primary is missing or <= 0 (gate zero is run only after a PREREG GO). Missing leg -> KILL (fail closed)."""
    bad = lambda v: v is None or (isinstance(v, float) and math.isnan(v))
    if bad(D_primary) or D_primary <= 0: return {'call': 'NOT_APPLICABLE', 'reason': 'primary D missing or <= 0'}
    fails = []
    for name, e in (('size_matched', size), ('fe_lpm', fe)):
        if any(bad(e.get(k)) for k in ('D', 'lo', 'hi')): fails.append(f'{name}: missing'); continue
        if e['lo'] <= 0: fails.append(f'{name}: CI-lo {e["lo"]:.4f} <= 0')
        if e['D'] < SHRINK_MAX * D_primary: fails.append(f'{name}: {e["D"]:.4f} < 0.5 x primary {D_primary:.4f}')
    return {'call': 'KILL' if fails else 'PASS', 'reason': '; '.join(fails) or 'both legs CI-lo > 0 and >= 0.5 x primary'}

def gate_check():
    import hashlib
    reg = dict(l.split()[::-1] for l in open(f'{HERE}/GATE0.sha256') if l.strip())
    for f in ('GATE0.md', 'gate0.py', 'test_gate0.py'):
        if reg.get(f) != hashlib.sha256(open(f'{HERE}/{f}', 'rb').read()).hexdigest(): sys.exit(f'REFUSED: {f} changed after GATE0 hashing')

def main():
    os.chdir(HERE); gate_check()
    import importlib.util
    spec = importlib.util.spec_from_file_location('run', f'{HERE}/run.py'); run = importlib.util.module_from_spec(spec); spec.loader.exec_module(run)
    run.gate()
    res = json.load(open('out/results.json'))
    if res['decision']['call'] != 'GO': print('GATE0 NOT_APPLICABLE: PREREG call is', res['decision']['call']); return
    run.take_lock()
    from common_confirm import is_prod_path2
    M = json.load(open('out/matched.json')); cases, ctrls = M['cases'], M['controls_issue']
    cache = 'out/gate0_lines.json'; L = json.load(open(cache)) if os.path.exists(cache) else {}
    by_repo = {}
    for x in cases + ctrls: by_repo.setdefault(x['repo'], set()).add(x['h'])
    for r, hs in sorted(by_repo.items()):                      # resumable: cache written after every repo
        todo = sorted(h for h in hs if h not in L)
        if todo: L.update(lines_changed(f'repos/{r.replace("/", "__")}.git', todo, is_prod_path2)); json.dump(L, open(cache, 'w'))
    P = primary_rows(cases, ctrls); Dp = float(P[:, 0].mean())
    assert abs(Dp - res['primary_D_issue_linked']['D']) < 1e-3, 'primary D mismatch vs results.json'
    S = size_matched_rows(cases, ctrls, L); size = boot_mean(S); fe = boot_fe(fe_rows(cases, ctrls, L))
    out = {'D_primary': round(Dp, 4), 'size_matched': size, 'fe_lpm': fe,
           'descriptive': {'size_matched_adjacent_bin': boot_mean(size_matched_rows(cases, ctrls, L, adjacent=True)),
                           'size_matched_repo_equal_avg': round(repo_avg(S), 4),
                           'cases_kept_size_matched': int(len(S)), 'cases_primary': int(len(P)),
                           'L_bin_counts_cases': np.bincount([lbin(L[k['h']]) for k in cases], minlength=9).tolist(),
                           'L_bin_counts_controls': np.bincount([lbin(L[c['h']]) for c in ctrls], minlength=9).tolist()},
           'decision': gate0_decide(Dp, size, fe)}
    json.dump(out, open('out/gate0_results.json', 'w'), indent=1); print(json.dumps(out, indent=1)); print('GATE0 CALL:', out['decision'])

if __name__ == '__main__': main()
