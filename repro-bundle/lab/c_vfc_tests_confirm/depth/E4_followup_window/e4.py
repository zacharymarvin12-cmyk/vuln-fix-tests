"""E4 (vfc DEPTH): tests landing in a separate follow-up commit. Offline only (GIT_NO_LAZY_FETCH=1; trees, no blobs).
  --gate0  feasibility/validity gate (pooled over arms; never splits by arm); needs E4.sha256 to verify.
  --main   D_E4, guards, sensitivities, e4_decide; refuses unless CRITIC_CLEARED_E4 exists AND E4.sha256 verifies.
  --smoke  synthetic known-answer run of the flag + estimate code (no repos)."""
import hashlib, json, os, random, subprocess, sys, time, collections
os.environ['GIT_NO_LAZY_FETCH'] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); CONF = os.path.abspath(f'{HERE}/../..')
sys.path.insert(0, HERE); sys.path.insert(0, CONF); sys.path.insert(0, '/workspace/lab/_lib')
import numpy as np, stats
from common_confirm import is_test_path2, is_prod_path2, BOT
from e4_decide import e4_decide, gate0_decide, DILUTION_EXPECTED, D_CONFIRMATORY, C_POOLED
DAY = 86400; SEED = 20261122; B = 2000
W_PRIMARY = 7 * DAY; PLACEBO_OFFSET = 30 * DAY
FMT = '%x1e%H%x1f%P%x1f%at%x1f%ae%x1f%an'
FROZEN = ['PREREG.md', 'e4.py', 'e4_decide.py', 'test_e4_decide.py', 'test_e4.py', 'watchdog.py', 'run_e4_chain.sh',
          '../../out/matched.json', '../../out/results.json', '../../common_confirm.py', '/workspace/lab/_lib/stats.py']

def verify():
    p = f'{HERE}/E4.sha256'
    if not os.path.exists(p): sys.exit('REFUSED: E4.sha256 missing')
    for line in open(p):
        h, f = line.split(None, 1); f = f.strip()
        q = f if f.startswith('/') else os.path.join(HERE, f)
        if hashlib.sha256(open(q, 'rb').read()).hexdigest() != h: sys.exit(f'REFUSED: {f} changed after hashing')
    listed = {l.split(None, 1)[1].strip() for l in open(p)}
    if not set(FROZEN) <= listed: sys.exit('REFUSED: E4.sha256 incomplete')

def commit_table(rp):
    out = subprocess.run(['git', '-C', rp, 'log', '--all', '--no-renames', '--name-only', f'--format={FMT}'], capture_output=True,
                         text=True, errors='replace', timeout=3600).stdout
    sh = f'{rp}/shallow'; bound = set(open(sh).read().split()) if os.path.exists(sh) else set()
    rows = {}
    for blk in out.split('\x1e')[1:]:
        head, _, rest = blk.partition('\n'); h, par, at, ae, an = (head.split('\x1f') + [''] * 5)[:5]
        if h in bound or h in rows: continue
        files = [l for l in rest.split('\n') if l.strip()]
        rows[h] = dict(np=len(par.split()), t=int(at or 0), ae=ae.lower(), bot=bool(BOT.search(ae + ' ' + an)),
                       test=any(is_test_path2(f) for f in files), files=files)
    return rows

def _stems(files):
    s = set()
    for f in files:
        b = f.replace('\\', '/').split('/')[-1].rsplit('.', 1)[0].lower()
        if len(b) >= 4: s.add(b)
    return s

def index_by_author(T):
    A = collections.defaultdict(list)
    for h, c in T.items():
        if c['np'] <= 1 and not c['bot'] and c['test']: A[c['ae']].append((c['t'], h))
    for a in A: A[a].sort()
    return A

def window_hits(A, T, ae, t, lo, hi, exclude, any_author_list=None):
    """test-touching non-merge non-bot commits x (x != anchor) with lo < x.t - t <= hi; same author unless any_author_list given."""
    L = any_author_list if any_author_list is not None else A.get(ae, [])
    return [h for (tx, h) in L if lo < tx - t <= hi and h != exclude]

def flags(h, y, T, A, ALL):
    """All E4 outcome variants for one anchor commit h with frozen confirmatory y. None if h not in the table."""
    c = T.get(h)
    if c is None: return None
    ae, t = c['ae'], c['t']
    same = lambda lo, hi: bool(window_hits(A, T, ae, t, lo, hi, h))
    nxt5 = []
    for (tx, hx) in sorted((cc['t'], hh) for hh, cc in T.items() if cc['ae'] == ae and cc['np'] <= 1 and not cc['bot'] and cc['t'] > t and hh != h)[:5]:
        if tx - t <= 30 * DAY: nxt5.append(hx)
    st = _stems([f for f in c['files'] if is_prod_path2(f)])
    linked = any(any(s in f.lower() for s in st for f in T[x]['files'] if is_test_path2(f)) for x in window_hits(A, T, ae, t, 0, W_PRIMARY, h))
    out = dict(
        y=int(y),
        w7=int(y or same(0, W_PRIMARY)),                                   # PRIMARY
        w3=int(y or same(0, 3 * DAY)), w14=int(y or same(0, 14 * DAY)),
        w7_any_author=int(y or bool(window_hits(A, T, ae, t, 0, W_PRIMARY, h, any_author_list=ALL))),
        next5=int(y or any(T[x]['test'] for x in nxt5)),
        w7_linked=int(y or linked),
        s1u=int(y or same(0, W_PRIMARY) or same(-3 * DAY - 1, 0)),        # S1 guard: + same-author test commit up to 3 days before
        placebo=int(same(-PLACEBO_OFFSET - W_PRIMARY, -PLACEBO_OFFSET)),    # author background: window 37..30 days before
        placebo60=int(same(-60 * DAY - W_PRIMARY, -60 * DAY)), placebo90=int(same(-90 * DAY - W_PRIMARY, -90 * DAY)),
        cap_real=int(same(0, W_PRIMARY)), cap_linked=int(linked))
    F = out
    F['ybg'] = ybg(F['y'], F['cap_real'], F['placebo'])                                       # A-E4-1 (1): BG magnitude
    F['ybg_multi'] = ybg(F['y'], F['cap_real'], (F['placebo'] + F['placebo60'] + F['placebo90']) / 3)   # A-E4-1 (4)
    return F

def ybg(y, cap_real, placebo):
    """A-E4-1: per-anchor background-adjusted outcome y_BG = y + (1-y)(cap_real - placebo); a y=1 anchor gives exactly 1."""
    return y + (1 - y) * (cap_real - placebo)

def anchors():
    M = json.load(open(f'{CONF}/out/matched.json'))
    ci = collections.defaultdict(list)
    for c in M['controls_issue']: ci[c['case']].append(c)
    cases = [k for k in M['cases'] if ci.get(k['case'])]
    return cases, ci

def extract(cases, ci, repos_dir=f'{CONF}/repos'):
    by_repo = collections.defaultdict(list)
    for k in cases: by_repo[k['repo']].append(k)
    F = {}; missing = 0
    for r, ks in sorted(by_repo.items()):
        T = commit_table(f'{repos_dir}/{r.replace("/", "__")}.git'); A = index_by_author(T)
        ALL = sorted((c['t'], h) for h, c in T.items() if c['np'] <= 1 and not c['bot'] and c['test'])
        for k in ks:
            for a in [k] + ci[k['case']]:
                f = flags(a['h'], a['y'], T, A, ALL)
                if f is None: missing += 1
                F[(k['case'], a['h'])] = f
    return F, missing

def gate0(cases, ci, F):
    """Pooled over arms (never split by arm): coverage; among anchors with y=0, excess = cap_real - placebo per repo-cluster."""
    allA = [(k['repo'], k['case'], a['h'], a['y']) for k in cases for a in [k] + ci[k['case']]]
    cov = sum(F.get((c, h)) is not None for _, c, h, _ in allA) / len(allA)
    repos = sorted({r for r, *_ in allA}); rid = {r: i for i, r in enumerate(repos)}
    R = np.array([(F[(c, h)]['cap_real'] - F[(c, h)]['placebo'], rid[r], F[(c, h)]['cap_real'], F[(c, h)]['placebo'], F[(c, h)]['cap_linked'])
                  for r, c, h, y in allA if F.get((c, h)) is not None and y == 0], dtype=float)
    e, lo, hi = stats.bootstrap_ci(lambda d: float(d[:, 0].mean()), R, clusters=R[:, 1], B=B, seed=SEED)
    c_real, c_pl, c_lk = R[:, 2].mean(), R[:, 3].mean(), R[:, 4].mean()
    dec = gate0_decide(cov, lo)
    return dict(n_anchors=len(allA), coverage=cov, n_y0_anchors=int(len(R)), n_repos=int(len(set(R[:, 1]))),
                capture_real=float(c_real), capture_placebo=float(c_pl), excess=e, excess_lo=lo, excess_hi=hi,
                false_capture_share=float(c_pl / c_real) if c_real else None, linked_share_of_captures=float(c_lk / c_real) if c_real else None,
                events_real_captures=int(R[:, 2].sum()), events_placebo=int(R[:, 3].sum()), B=B, seed=SEED, gate=dec)

def estimate(cases, ci, F, key, drop=(), sub=None):
    repos = sorted({k['repo'] for k in cases}); rid = {r: i for i, r in enumerate(repos)}; R = []
    for k in cases:
        if k['repo'] in drop: continue
        fk = F.get((k['case'], k['h'])); fc = [F.get((k['case'], c['h'])) for c in ci[k['case']]]
        fc = [x for x in fc if x is not None]
        if fk is None or not fc: continue
        v = lambda f: f[key] - (f[sub] if sub else 0)
        R.append((v(fk) - np.mean([v(x) for x in fc]), rid[k['repo']], fk[key], np.mean([x[key] for x in fc])))
    R = np.array(R, dtype=float)
    e, lo, hi = stats.bootstrap_ci(lambda d: float(d[:, 0].mean()), R, clusters=R[:, 1], B=B, seed=SEED)
    return dict(D=e, lo=lo, hi=hi, n_cases=int(len(R)), n_repos=int(len(set(R[:, 1]))), p_sec=float(R[:, 2].mean()), p_ctl=float(R[:, 3].mean())), R

def repo_equal(R):
    reps = np.array([R[R[:, 1] == u, 0].mean() for u in np.unique(R[:, 1])])
    e, lo, hi = stats.bootstrap_ci(lambda d: float(d.mean()), reps, B=B, seed=SEED)
    return dict(D=e, lo=lo, hi=hi, n_repos=int(len(reps)))

def main_analysis(cases, ci, F, gate_pass):
    P, R = estimate(cases, ci, F, 'w7')
    n = collections.Counter(k['repo'] for k in cases)
    top5 = [r for r, _ in sorted(n.items(), key=lambda x: (-x[1], x[0]))[:5]]
    BG = estimate(cases, ci, F, 'ybg')[0]
    g = {'S1_union_3day_before': estimate(cases, ci, F, 's1u')[0], 'S3_leave_top5_repos': estimate(cases, ci, F, 'w7', drop=set(top5))[0],
         'S4_repo_equal_weight': repo_equal(R), 'BG_author_background_adjusted': BG}
    sens = {k: estimate(cases, ci, F, k)[0] for k in ('y', 'w3', 'w14', 'w7_any_author', 'next5', 'w7_linked', 'placebo', 'ybg_multi')}
    # flip component: D_E4 - D (window-only additions), paired per case
    sens['flip_component_w7_minus_y'] = estimate(cases, ci, F, 'w7', sub='y')[0]
    dec = e4_decide(P['D'], P['lo'], P['hi'], gate_pass, {k: (v['D'], v['lo']) for k, v in g.items()}, D_bg=BG['D'])
    L = sens['w7_linked']
    return dict(primary_D_E4_w7=P, magnitude_D_BG=BG, bracket_w7_linked=[P['D'], L['D']],
                dilution_expected=dict(value=DILUTION_EXPECTED, D=D_CONFIRMATORY, c=C_POOLED, source='out/e4_gate0.json capture_real'),
                per_arm_y0=per_arm_y0(cases, ci, F), guards=g, top5=top5, sensitivities=sens, decision=dec)

def per_arm_y0(cases, ci, F):
    """A-E4-1 (3), descriptive: among y=0 anchors, cap_real / placebo / excess separately for cases and controls."""
    out = {}
    for arm, L in (('sec', [(k['case'], k['h']) for k in cases]), ('ctl', [(k['case'], c['h']) for k in cases for c in ci[k['case']]])):
        fs = [F[a] for a in L if F.get(a) is not None and F[a]['y'] == 0]
        cr = float(np.mean([f['cap_real'] for f in fs])) if fs else float('nan'); pl = float(np.mean([f['placebo'] for f in fs])) if fs else float('nan')
        out[arm] = dict(n_y0=len(fs), cap_real=cr, placebo=pl, excess=cr - pl)
    return out

def smoke():
    """Synthetic: 40 repos; sec anchors get a same-author test commit 2 days later with prob ps, controls with pc."""
    rnd = random.Random(1); out = {}
    for ps, pc, want in ((0.6, 0.2, 'GO'), (0.3, 0.3, 'KILL')):
        cases, ci, F = [], collections.defaultdict(list), {}
        for r in range(40):
            for i in range(10):
                cid = f'r{r}#{i}'; k = dict(case=cid, repo=f'r{r}', h=f'{cid}s', y=0); cases.append(k)
                for j in range(5): ci[cid].append(dict(case=cid, h=f'{cid}c{j}', y=0))
                for a, p in [(k, ps)] + [(c, pc) for c in ci[cid]]:
                    T = {a['h']: dict(np=1, t=10 ** 9, ae='x', bot=False, test=False, files=['src/main.py'])}
                    if rnd.random() < p: T['f'] = dict(np=1, t=10 ** 9 + 2 * DAY, ae='x', bot=False, test=True, files=['tests/test_main.py'])
                    if rnd.random() < 0.2: T['p'] = dict(np=1, t=10 ** 9 - 33 * DAY, ae='x', bot=False, test=True, files=['tests/test_x.py'])
                    A = index_by_author(T); ALL = sorted((c['t'], h) for h, c in T.items() if c['test'])
                    F[(cid, a['h'])] = flags(a['h'], a['y'], T, A, ALL)
        res = main_analysis(cases, ci, F, True); out[want] = res['decision']['call']
        assert res['decision']['call'] == want, (want, res['decision'])
    print('smoke OK', out); return out

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == '--smoke': smoke(); sys.exit(0)
    if mode not in ('--gate0', '--main'): sys.exit(__doc__)
    verify()
    if mode == '--main' and not os.path.exists(f'{HERE}/CRITIC_CLEARED_E4'): sys.exit('REFUSED: CRITIC_CLEARED_E4 missing')
    import watchdog; M = watchdog.start('e4' + mode[2:], f'{HERE}/logs'); t0 = time.time()
    cases, ci = anchors(); F, missing = extract(cases, ci)
    g0 = gate0(cases, ci, F); g0.update(missing_anchors=missing, wall_s=round(time.time() - t0), mem=M)
    json.dump(g0, open(f'{HERE}/out/e4_gate0.json', 'w'), indent=1, default=float)
    print('GATE0', json.dumps(g0, default=float), flush=True)
    if mode == '--main':
        res = main_analysis(cases, ci, F, g0['gate']['pass']); res['gate0'] = g0
        json.dump(res, open(f'{HERE}/out/e4_results.json', 'w'), indent=1, default=float)
        print('FINAL CALL:', res['decision'], flush=True)
