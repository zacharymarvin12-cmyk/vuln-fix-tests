"""DEPTH E1: external replication of the c_vfc_tests_confirm gap on MoreFixes v4 (Zenodo 10.5281/zenodo.20776007).
Phases (each real phase refuses unless CRITIC_CLEARED_E1 exists and every hash in DEPTH_PLAN.sha256 matches):
  --prepare  outcome-blind: data/e1_frame.json (from e1_frame.py) -> data/e1_order.json (drops repos with > 150k commits in
             MoreFixes repository metadata); no network, no git. Allowed before hashing (it only orders repos).
  --clone    blobless bare clones (--shallow-since=2016-01-01) of the first N_REPOS repos of e1_order.json that clone OK;
             drop = error / 20-min timeout / > 4 GB / HEAD equal to an OSV-frame repo HEAD (alias) / > 150k commits.
  --extract  cases = MoreFixes reliable fix commits (score >= 65) found in the clone; issue-linked controls exactly as the
             confirmatory primary (+ every MoreFixes-listed commit of the repo, any score, is barred from the pool).
  --score    D, repo-cluster bootstrap (B=2000, seed 20261119), guards S1/S3/S4/S5, descriptives, decide_depth.e1_decide.
  --smoke go|kill  known-answer test on 5 SYNTHETIC local repos (no network, no gate, no lock, no real output).
Resource plan: one process + git children, nice 19, OMP_NUM_THREADS=1, off cpu.lock (<= 1 core, <= 2 GB); memory watchdog
aborts (kills the process group, writes logs/MEM_ABORT_e1_<phase>) if group RSS > 2 GB or MemAvailable < 1.5 GB;
disk guard aborts the clone if /workspace free < 5 GB. Backup: ../backup.sh after each phase."""
import argparse, hashlib, json, os, random, shutil, subprocess, sys, threading, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CONF = os.path.dirname(HERE)
_cwd = os.getcwd(); sys.path.insert(0, CONF); import run as R0; os.chdir(_cwd)        # frozen confirmatory helpers (git, commit_table, inline_y)
sys.path.insert(0, HERE)
from common_confirm import is_test_path2, is_prod_path2, is_manifest_only2, FIX_MSG, SEC_MSG, BOT, ISSUE_REF, size_bin, SEED
import common as C1; import stats
from decide_depth import e1_decide, E1_GUARDS
N_REPOS = 300; CAP_SEC = 30; N_CTRL = 5; WINDOW_DAYS = 180; DAY = 86400; MIN_CASE_TIME = 1467331200
SHALLOW_SINCE = '2016-01-01'; CLONE_TIMEOUT_S = 1200; CLONE_MAX_BYTES = 4 * 1024 ** 3; MAX_COMMITS = 150_000
RSS_MAX = 2 * 1024 ** 3; MEMAVAIL_MIN = 1.5 * 1024 ** 3; DISK_MIN = 5 * 1024 ** 3
FROZEN = ['DEPTH_PLAN.md', 'decide_depth.py', 'test_decide_depth.py', 'e1.py', 'e1_frame.py', 'power_depth.py', 'eco_map.py']

def gate(d=HERE):
    if not os.path.exists(f'{d}/CRITIC_CLEARED_E1'): sys.exit('REFUSED: CRITIC_CLEARED_E1 missing (plan review not cleared).')
    reg = dict(l.split()[::-1] for l in open(f'{d}/DEPTH_PLAN.sha256') if l.strip())
    for f in FROZEN:
        if reg.get(f) != hashlib.sha256(open(f'{d}/{f}', 'rb').read()).hexdigest(): sys.exit(f'REFUSED: {f} changed after hashing')

# ---------------- memory watchdog (process group) ----------------
def _group_rss(pgid):
    tot = 0
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try:
            if os.getpgid(int(p)) != pgid: continue
            for l in open(f'/proc/{p}/status'):
                if l.startswith('VmRSS:'): tot += int(l.split()[1]) * 1024; break
        except (OSError, ProcessLookupError): pass
    return tot
def _memavail():
    for l in open('/proc/meminfo'):
        if l.startswith('MemAvailable:'): return int(l.split()[1]) * 1024
def watchdog(tag, logdir, every=5):
    os.makedirs(logdir, exist_ok=True); pg = os.getpgid(0); st = {'peak_rss_gb': 0, 'min_memavailable_gb': 99, 'samples': 0}
    def loop():
        t0 = time.time()
        while True:
            r, m = _group_rss(pg), _memavail(); st['samples'] += 1
            st['peak_rss_gb'] = max(st['peak_rss_gb'], round(r / 1e9, 3)); st['min_memavailable_gb'] = min(st['min_memavailable_gb'], round(m / 1e9, 3))
            st['wall_s'] = round(time.time() - t0); json.dump(st, open(f'{logdir}/e1_{tag}_mem.json', 'w'))
            if r > RSS_MAX or m < MEMAVAIL_MIN:
                open(f'{logdir}/MEM_ABORT_e1_{tag}', 'w').write(f'{time.ctime()} rss {r} memavail {m}\n'); os.killpg(pg, 9)
            time.sleep(every)
    threading.Thread(target=loop, daemon=True).start(); return st

# ---------------- prepare (outcome-blind) ----------------
def prepare(d=HERE):
    F = json.load(open(f'{d}/data/e1_frame.json')); T = json.load(open(f'{d}/data/e1_tables_min.json'))
    from e1_frame import norm_repo
    cc = {norm_repo(u): int(n) for u, l, n in T['repository'] if norm_repo(u) and n and str(n).isdigit()}
    big = sorted(r for r in F['order'] if cc.get(r, 0) > MAX_COMMITS)
    order = [r for r in F['order'] if r not in big]
    json.dump(big, open(f'{d}/out/e1_big_excluded.json', 'w'))
    json.dump({'order': order, 'n': len(order), 'big_excluded': big}, open(f'{d}/data/e1_order.json', 'w'))
    print('prepare: eligible', len(F['order']), 'big excluded', len(big), 'order', len(order))

# ---------------- clone ----------------
def frame_heads():
    return set(json.load(open(f'{CONF}/data/heads.json'))['heads'].values())
def clone(d=HERE, order_file=None, url=lambda r: f'https://github.com/{r}.git', n_repos=N_REPOS, heads=None, repos_dir=None):
    order = json.load(open(order_file or f'{d}/data/e1_order.json'))['order']; repos_dir = repos_dir or f'{d}/repos'
    heads = frame_heads() if heads is None else heads
    os.makedirs(repos_dir, exist_ok=True); T = R0.Timer(f'{d}/logs/repo_timing_e1_clone.csv'); ok, status_all = [], {}
    for r in order:
        if len(ok) >= n_repos: break
        if shutil.disk_usage(repos_dir).free < DISK_MIN: open(f'{d}/logs/DISK_ABORT_e1', 'w').write(time.ctime()); sys.exit('DISK ABORT')
        dst = f'{repos_dir}/{r.replace("/", "__")}.git'; T.start(); status = 'ok'
        if not os.path.exists(dst):
            p = subprocess.Popen(['git', 'clone', '--bare', '--quiet', '--filter=blob:none', f'--shallow-since={SHALLOW_SINCE}', url(r), dst],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
            t0 = time.time()
            while p.poll() is None:
                time.sleep(1)
                if time.time() - t0 > CLONE_TIMEOUT_S: p.kill(); status = 'timeout'; break
                if os.path.exists(dst) and R0.du(dst) > CLONE_MAX_BYTES: p.kill(); status = 'too_big'; break
            if status == 'ok' and p.returncode != 0: status = 'failed'
        if status == 'ok':
            h = R0.git(dst, 'rev-parse', 'HEAD').stdout.strip()
            if h in heads: status = 'alias_of_osv_frame'
            elif int(R0.git(dst, 'rev-list', '--count', '--all').stdout.strip() or 0) > MAX_COMMITS: status = 'too_many_commits'
        if status != 'ok': shutil.rmtree(dst, ignore_errors=True)
        T.stop(r, status); status_all[r] = status
        if status == 'ok': ok.append(r)
    json.dump(ok, open(f'{d}/data/e1_cloned.json', 'w')); json.dump(status_all, open(f'{d}/logs/e1_clone_status.json', 'w'))
    print('cloned', len(ok), 'of attempted', len(status_all))

# ---------------- extract ----------------
def extract(d=HERE, frame_file=None, cloned_file=None, out=None, repos_dir=None, excl_cases=None, excl_prefixes=None):
    F = json.load(open(frame_file or f'{d}/data/e1_frame.json')); cloned = json.load(open(cloned_file or f'{d}/data/e1_cloned.json'))
    out = out or f'{d}/out'; repos_dir = repos_dir or f'{d}/repos'; os.makedirs(out, exist_ok=True)
    if excl_cases is None:
        from e1_frame import frame_exclusions
        er, excl_prefixes, excl_cases = frame_exclusions(); assert not set(cloned) & er, 'EXTERNALITY VIOLATION (repos)'
    T = R0.Timer(f'{d}/logs/repo_timing_e1_extract.csv'); cases, ctrl_i, ctrl_a, counts, seen_case_h = [], [], [], {}, {}
    for r in cloned:
        T.start(); rp = f'{repos_dir}/{r.replace("/", "__")}.git'; rng = random.Random(f'{SEED}:{r}')
        fx = F['fixes'][r]; listed = [h.lower() for h in F['all_listed_fixes'][r]]
        C = R0.commit_table(rp); sh = f'{rp}/shallow'
        bound = set(open(sh).read().split()) if os.path.exists(sh) else set()
        C = [c for c in C if c['h'] not in bound]
        is_listed = lambda h: any(h.startswith(a) for a in listed) or h[:12] in excl_prefixes
        rel = lambda h: next((a for a in fx if h.startswith(a.lower())), None)
        for c in C:
            if c['np'] > 1 and rel(c['h']):
                c['files'] = [l for l in R0.git(rp, 'diff', '--no-renames', '--name-only', c['p1'], c['h']).stdout.split('\n') if l.strip()]
            c['yp'] = int(any(is_test_path2(f) for f in c['files'])); c['y1'] = int(any(C1.is_test_path(f) for f in c['files']))
            c['nprod'] = sum(is_prod_path2(f) for f in c['files']); c['bin'] = size_bin(c['nprod'])
            c['bot'] = bool(BOT.search(c['ae'] + ' ' + c['an'])); c['manifest_only'] = is_manifest_only2(c['files'])
        byauth = {}
        for c in C:
            if c['np'] <= 1: byauth.setdefault(c['ae'], []).append((c['t'], c['yp']))
        icache = {}
        def final_y(c):
            if c['h'] not in icache: icache[c['h']] = 1 if c['yp'] else R0.inline_y(rp, c)
            return icache[c['h']]
        def y_win(c, y): return int(y or any(v for t, v in byauth.get(c['ae'], []) if abs(t - c['t']) <= 3 * DAY))
        seen, found = set(), []
        for c in C:
            if rel(c['h']) and c['h'] not in seen: seen.add(c['h']); found.append(c)
        dated = [c for c in found if c['t'] >= MIN_CASE_TIME and not c['bot']]
        elig = [c for c in dated if c['nprod'] >= 1]
        n_conf = sum(c['h'] in excl_cases or c['h'][:12] in excl_prefixes for c in elig)
        elig = [c for c in elig if c['h'] not in excl_cases and c['h'][:12] not in excl_prefixes]      # commit-level externality
        n_dup = sum(c['h'] in seen_case_h for c in elig); elig = [c for c in elig if c['h'] not in seen_case_h]
        rng.shuffle(elig); elig = elig[:CAP_SEC]
        pool0 = [c for c in C if c['np'] <= 1 and not is_listed(c['h']) and not c['bot'] and FIX_MSG.search(c['s']) and not SEC_MSG.search(c['s'])]
        pool = [c for c in pool0 if c['nprod'] >= 1]; ipool = [c for c in pool if ISSUE_REF.search(c['s'])]
        rng_i = random.Random(f'{SEED}:{r}:issue'); rng_a = random.Random(f'{SEED}:{r}:allfix'); nd_i = nd_a = 0
        for i, k in enumerate(elig):
            cid = f'{r}#{i}'; seen_case_h[k['h']] = r
            ci = [c for c in ipool if c['bin'] == k['bin'] and abs(c['t'] - k['t']) <= WINDOW_DAYS * DAY]
            ca = [c for c in pool if c['bin'] == k['bin'] and abs(c['t'] - k['t']) <= WINDOW_DAYS * DAY]
            pi = rng_i.sample(ci, min(N_CTRL, len(ci))); pa = rng_a.sample(ca, min(N_CTRL, len(ca)))
            nd_i += not pi; nd_a += not pa
            if not pi and not pa: continue
            yk = final_y(k); a = rel(k['h'])
            cases.append({'case': cid, 'repo': r, 'h': k['h'], 'y': yk, 'yp': k['yp'], 'y1': k['y1'], 'yw': y_win(k, yk), 'bin': k['bin'],
                          'merge': int(k['np'] > 1), 'direct': int(fx[a]['direct']), 'lang': F['language'].get(r),
                          'n_ctrl_issue': len(pi), 'n_ctrl_all': len(pa)})
            for lst, picks in ((ctrl_i, pi), (ctrl_a, pa)):
                for c in picks:
                    yc = final_y(c)
                    lst.append({'case': cid, 'repo': r, 'h': c['h'], 'y': yc, 'yp': c['yp'], 'y1': c['y1'], 'yw': y_win(c, yc)})
        counts[r] = {'commits': len(C), 'fixes_listed_reliable': len(fx), 'fixes_found': len(found), 'eligible_capped': len(elig),
                     'no_issue_control': nd_i, 'no_allfix_control': nd_a, 'confirmatory_commit_matches_dropped': n_conf,
                     'cross_repo_duplicate_cases_dropped': n_dup, 'inline_checks_run': len(icache)}
        T.stop(r, 'ok')
    json.dump({'cases': cases, 'controls_issue': ctrl_i, 'controls_allfix': ctrl_a}, open(f'{out}/e1_matched.json', 'w'))
    json.dump(counts, open(f'{out}/e1_repo_counts.json', 'w'))
    print('extract done: repos', len(cloned), 'cases', len(cases), 'controls_issue', len(ctrl_i), 'controls_allfix', len(ctrl_a))  # counts only

# ---------------- score ----------------
def score(d=HERE, out=None):
    out = out or f'{d}/out'; M = json.load(open(f'{out}/e1_matched.json')); cases = M['cases']
    repos = sorted({c['repo'] for c in cases}); rid = {r: i for i, r in enumerate(repos)}
    def group(L):
        g = {}
        for c in L: g.setdefault(c['case'], []).append(c)
        return g
    CI_, CA_ = group(M['controls_issue']), group(M['controls_allfix'])
    def rows(ctr, yk='y', drop=(), case_filter=None):
        R = []
        for k in cases:
            if k['repo'] in drop or (case_filter is not None and not case_filter(k)): continue
            cc = ctr.get(k['case'], [])
            if cc: R.append((k[yk] - np.mean([c[yk] for c in cc]), rid[k['repo']], k[yk], np.mean([c[yk] for c in cc])))
        return np.array(R)
    def est(R):
        if len(R) == 0: return {'D': float('nan'), 'lo': float('nan'), 'hi': float('nan'), 'n_cases': 0, 'n_repos': 0}
        e, lo, hi = stats.bootstrap_ci(lambda x: float(x[:, 0].mean()), R, clusters=R[:, 1], B=2000, seed=SEED)
        return {'D': round(e, 4), 'lo': round(lo, 4), 'hi': round(hi, 4), 'n_cases': int(len(R)), 'n_repos': int(len(set(R[:, 1]))),
                'p_sec': round(float(R[:, 2].mean()), 4), 'p_ctl': round(float(R[:, 3].mean()), 4)}
    def est_repo_equal(R):
        if len(R) == 0: return {'D': float('nan'), 'lo': float('nan'), 'hi': float('nan')}
        reps = np.array([R[R[:, 1] == u, 0].mean() for u in np.unique(R[:, 1])])
        e, lo, hi = stats.bootstrap_ci(lambda x: float(x.mean()), reps, B=2000, seed=SEED)
        return {'D': round(e, 4), 'lo': round(lo, 4), 'hi': round(hi, 4), 'n_repos': int(len(reps))}
    P = rows(CI_); prim = est(P); ncase = {}
    for k in cases:
        if CI_.get(k['case']): ncase[k['repo']] = ncase.get(k['repo'], 0) + 1
    top5 = [r for r, _ in sorted(ncase.items(), key=lambda x: (-x[1], x[0]))[:5]]
    guards = {'S1': est(rows(CI_, 'yw')), 'S3': est(rows(CI_, drop=set(top5))), 'S4': est_repo_equal(P),
              'S5': est(rows(CI_, case_filter=lambda k: k['direct'] == 1))}
    gd = {k: (v['D'], v['lo']) for k, v in guards.items()}
    dec = e1_decide(prim['D'], prim['lo'], prim['hi'], prim['n_cases'], prim['n_repos'], gd)
    cfam = {'C', 'C++'}
    res = {'primary_D_issue_linked': prim, 'guards': guards, 'top5_repos_by_cases': top5, 'reference_D_confirmatory': 0.141,
           'descriptive': {
               'D_allfix_controls': est(rows(CA_)), 'D_v1_rule': est(rows(CI_, 'y1')), 'D_pathv2_no_inline': est(rows(CI_, 'yp')),
               'D_direct_score1337_cases': est(rows(CI_, case_filter=lambda k: k['direct'] == 1)),
               'D_prospector_score65to240_cases': est(rows(CI_, case_filter=lambda k: k['direct'] == 0)),
               'D_C_Cpp_repos': est(rows(CI_, case_filter=lambda k: k['lang'] in cfam)),
               'D_non_C_Cpp_repos': est(rows(CI_, case_filter=lambda k: k['lang'] not in cfam)),
               'D_nonmerge_cases': est(rows(CI_, case_filter=lambda k: k['merge'] == 0)),
               'confirmatory_0.141_inside_CI': bool(prim['n_cases'] and prim['lo'] <= 0.141 <= prim['hi']),
               'realized_SE': round((prim['hi'] - prim['lo']) / 3.92, 4) if prim['n_cases'] else None,
               'cases_total': len(cases), 'cases_without_issue_control': int(sum(k['n_ctrl_issue'] == 0 for k in cases))},
           'decision': dec}
    json.dump(res, open(f'{out}/e1_results.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
    print('FINAL CALL:', dec); return res

# ---------------- known-answer smoke (synthetic, local, <= 5 repos) ----------------
def smoke(mode):
    """5 synthetic repos (fast-import): 25 'fix' commits listed as MoreFixes fixes (score 1337), 100 'fix ... (#n)', 40 'fix ...',
    30 feature commits, 1 production file each. go: listed fixes touch tests 60%, issue-linked fixes 30% -> D ~ +0.30;
    kill: all 40% -> D ~ 0. Checks: clone (file://, blobless) -> extract -> score; n gate makes the real call NOT_EVALUABLE
    (5 repos < 60), and e1_decide with the n gate relaxed must give GO / KILL. Temp dir removed; nothing written to out/."""
    import tempfile; t = tempfile.mkdtemp(prefix=f'e1_smoke_{mode}_'); src = f'{t}/src'; os.makedirs(src); os.makedirs(f'{t}/logs'); os.makedirs(f'{t}/data')
    p_sec, p_fix = (0.6, 0.3) if mode == 'go' else (0.4, 0.4); order, fixes, listed = [], {}, {}
    for rn in range(5):
        rng = random.Random(f'e1{mode}:{rn}'); bare = f'{src}/synth__r{rn}.git'
        subprocess.run(['git', 'init', '-q', '--bare', bare], check=True)
        subprocess.run(['git', '-C', bare, 'config', 'uploadpack.allowFilter', 'true'], check=True)
        plan = ['sec'] * 25 + ['fixi'] * 100 + ['fixn'] * 40 + ['feat'] * 30; rng.shuffle(plan)
        def rates(p, m): k = round(p * m); return rng.sample([1] * k + [0] * (m - k), m)
        touch = {'sec': rates(p_sec, 25), 'fixi': rates(p_fix, 100), 'fixn': rates(p_fix, 40), 'feat': rates(0.3, 30)}
        idx = {k: 0 for k in touch}; stream, tt0, marks = [], 1500000000, []
        def blob(path, text): b = text.encode(); return f'M 100644 inline {path}\ndata {len(b)}\n'.encode() + b + b'\n'
        for n, kind in enumerate(plan, 1):
            tt0 += rng.randint(3600, 2 * DAY); au = rng.randrange(300); y = touch[kind][idx[kind]]; idx[kind] += 1
            msg = {'sec': 'fix bounds check', 'fixi': f'fix wrong offset (#{n})', 'fixn': 'fix wrong offset', 'feat': 'add option'}[kind].encode()
            ch = blob(f'src/m{n % 7}.py', f'def f():\n    return {n}\n') + (blob(f'tests/test_{n}.py', f'def test_{n}():\n    assert True\n') if y else b'')
            stream.append(f'commit refs/heads/main\nmark :{n}\nauthor Dev{au} <dev{au}@x.org> {tt0} +0000\ncommitter Dev{au} <dev{au}@x.org> {tt0} +0000\ndata {len(msg)}\n'.encode()
                          + msg + b'\n' + (f'from :{n - 1}\n'.encode() if n > 1 else b'') + ch + b'\n')
            if kind == 'sec': marks.append(n)
        stream.append(''.join(f'get-mark :{m}\n' for m in marks).encode())
        p = subprocess.run(['git', '-C', bare, 'fast-import', '--quiet'], input=b''.join(stream), capture_output=True)
        if p.returncode: sys.exit('fast-import failed: ' + p.stderr.decode()[-500:])
        hs = [l.strip() for l in p.stdout.decode().split('\n') if l.strip()]; assert len(hs) == 25
        subprocess.run(['git', '-C', bare, 'symbolic-ref', 'HEAD', 'refs/heads/main'], check=True)
        r = f'synth/r{rn}'; order.append(r); fixes[r] = {h: {'direct': True, 'cves': ['CVE-0000-0'], 'date': None} for h in hs}; listed[r] = hs
    json.dump({'order': order}, open(f'{t}/order.json', 'w'))
    json.dump({'order': order, 'fixes': fixes, 'all_listed_fixes': listed, 'language': {r: 'Python' for r in order}}, open(f'{t}/frame.json', 'w'))
    clone(t, f'{t}/order.json', url=lambda r: f'file://{src}/{r.replace("/", "__")}.git', n_repos=5, heads=set(), repos_dir=f'{t}/repos')
    extract(t, f'{t}/frame.json', f'{t}/data/e1_cloned.json', f'{t}/out', f'{t}/repos', excl_cases=set(), excl_prefixes=set())
    res = score(t, f'{t}/out'); pr = res['primary_D_issue_linked']; G = {k: (v['D'], v['lo']) for k, v in res['guards'].items()}
    s3_nan = bool(np.isnan(G['S3'][0]))
    if s3_nan: G['S3'] = G['S1']          # leave-top-5 is undefined with 5 repos; smoke-only substitution, printed below
    relaxed = e1_decide(pr['D'], pr['lo'], pr['hi'], 10 ** 6, 10 ** 6, G)['call']; want = 'GO' if mode == 'go' else 'KILL'
    ok = res['decision']['call'] == 'NOT_EVALUABLE' and relaxed == want and pr['n_repos'] == 5
    print(f'SMOKE[{mode}] gated call {res["decision"]["call"]} (expect NOT_EVALUABLE), relaxed {relaxed} (expect {want}); D {pr["D"]} '
          f'[{pr["lo"]}, {pr["hi"]}] cases {pr["n_cases"]}; S3 undefined (5 repos) -> S1 used for relaxed call: {s3_nan} -> {"PASS" if ok else "FAIL"} (synthetic only)')
    shutil.rmtree(t, ignore_errors=True)
    if not ok: sys.exit(1)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    for p in ('prepare', 'clone', 'extract', 'score'): g.add_argument('--' + p, action='store_true')
    g.add_argument('--smoke', choices=('go', 'kill'))
    a = ap.parse_args(); os.makedirs(f'{HERE}/logs', exist_ok=True); os.makedirs(f'{HERE}/out', exist_ok=True)
    if os.nice(0) < 19: os.nice(19 - os.nice(0))
    os.environ['OMP_NUM_THREADS'] = '1'
    if a.smoke: smoke(a.smoke)
    elif a.prepare: prepare()
    else:
        gate(); ph = 'clone' if a.clone else 'extract' if a.extract else 'score'; watchdog(ph, f'{HERE}/logs')
        {'clone': clone, 'extract': extract, 'score': score}[ph]()
