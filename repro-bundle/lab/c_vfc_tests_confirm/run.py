"""c_vfc_tests_confirm gated pipeline (held-out confirmatory study). Every real phase refuses unless CRITIC_CLEARED exists and
every hash in PREREG.sha256 matches, then takes /workspace/lab/cpu.lock (fcntl.flock on a READ-ONLY fd, blocking; the file is
never written, truncated or deleted) and renices itself to 19.
  --clone    blobless shallow-since clones of the first N_REPOS repos of data/sample_order_confirm.json that clone OK
  --extract  commit tables, matched cases / issue-linked controls (primary) / all-fix controls (secondary), Rust inline check,
             blind labelling packet (prints counts only, never rates)
  --score    needs labelling/labels.csv; label gate, D with repo-cluster bootstrap, guards, decide(), descriptives
  --smoke go|kill  known-answer end-to-end test on 30 SYNTHETIC local repos (no network, no gate, no lock)
Launch (do NOT wrap in flock(1): run.py takes the lock itself and would deadlock):
  cd /workspace/lab/c_vfc_tests_confirm && OMP_NUM_THREADS=1 nohup nice -n 19 python3 run.py --clone > logs/clone.stdout 2>&1 &"""
import argparse, csv, fcntl, hashlib, json, os, random, resource, shutil, statistics, subprocess, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
from common_confirm import (is_test_path2, is_prod_path2, is_manifest_only2, rust_inline_touched, FIX_MSG, SEC_MSG, BOT, ISSUE_REF,
                            size_bin, SEED, N_REPOS, CAP_SEC, N_CTRL, WINDOW_DAYS, SHALLOW_SINCE, MIN_CASE_TIME, CLONE_TIMEOUT_S,
                            CLONE_MAX_BYTES, MAX_RS_FILES, FIRST, FIRST_STUDY_EXCLUDE_POSITIONS, LOCK, stats)
import common as C1
from decide import decide, label_gate, corrected_D, GO_GUARDS, LABEL_N
FROZEN = ['common_confirm.py', 'decide.py', 'run.py', 'sample_confirm.py', 'power_confirm.py', 'test_decide.py',
          'test_common_confirm.py', 'test_sample_confirm.py', 'LABELLING.md', 'data/sample_order_confirm.json', 'data/heads.json',
          '../c_vfc_tests/common.py', '../c_vfc_tests/decide.py', '../c_vfc_tests/data/sample_order.json']
DAY = 86400; EMPTY_TREE = '4b825dc642cb6eb9a060e54bf8d69288fbee4904'

def gate():
    if not os.path.exists('CRITIC_CLEARED'): sys.exit('REFUSED: CRITIC_CLEARED missing (plan review not cleared).')
    reg = dict(l.split()[::-1] for l in open('PREREG.sha256') if l.strip())
    body = open('PREREG.md', encoding='utf-8').read().split('<!-- HASH BLOCK -->')[0]
    if reg.get('PREREG.md#body') != hashlib.sha256(body.encode()).hexdigest(): sys.exit('REFUSED: PREREG body changed')
    for f in FROZEN:
        if reg.get(f) != hashlib.sha256(open(f, 'rb').read()).hexdigest(): sys.exit(f'REFUSED: {f} changed after hashing')

_LOCK_FD = None
def take_lock():
    """Blocking exclusive flock on /workspace/lab/cpu.lock via a read-only descriptor (never modifies the file); nice 19."""
    global _LOCK_FD
    _LOCK_FD = open(LOCK, 'r'); t0 = time.time(); print(f'waiting for {LOCK} ...', flush=True)
    fcntl.flock(_LOCK_FD, fcntl.LOCK_EX); print(f'lock acquired after {time.time() - t0:.0f}s', flush=True)
    cur = os.nice(0)
    if cur < 19: os.nice(19 - cur)
    os.environ['OMP_NUM_THREADS'] = '1'

def first_study_excluded():
    S1 = json.load(open(f'{FIRST}/data/sample_order.json'))
    ex = S1['order'][:FIRST_STUDY_EXCLUDE_POSITIONS]
    return set(ex), [a for r in ex for a in S1['advisory_commits'][r]]

class Timer:
    def __init__(self, path):
        self.f = open(path, 'w', newline=''); self.w = csv.writer(self.f); self.w.writerow(['item', 'cpu_s', 'wall_s', 'status', 'slow_flag']); self.cpus = []
    def _cpu(self):
        c = resource.getrusage(resource.RUSAGE_CHILDREN); return time.process_time() + c.ru_utime + c.ru_stime
    def start(self): self.c0, self.t0 = self._cpu(), time.time()
    def stop(self, item, status):
        cpu = self._cpu() - self.c0; wall = time.time() - self.t0
        med = statistics.median(self.cpus) if len(self.cpus) >= 3 else None; self.cpus.append(cpu)
        flag = int(med is not None and cpu > 2 * max(med, 1.0))
        self.w.writerow([item, round(cpu, 2), round(wall, 1), status, flag]); self.f.flush()
        if flag: print(f'SLOW ITEM (CPU {cpu:.1f}s > 2x median {med:.1f}s): {item}', flush=True)

def git(repo, *args, timeout=900):
    return subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, timeout=timeout, errors='replace')
def du(path): return sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(path) for f in fs)

def clone(repos_dir='repos'):
    S = json.load(open('data/sample_order_confirm.json')); excl, _ = first_study_excluded()
    os.makedirs(repos_dir, exist_ok=True); T = Timer('logs/repo_timing_clone.csv'); ok = []
    for r in S['order']:
        if len(ok) >= N_REPOS: break
        assert r not in excl, f'DISJOINTNESS VIOLATION: {r} is in the first study'
        dst = f'{repos_dir}/{r.replace("/", "__")}.git'; T.start(); status = 'ok'
        if not os.path.exists(dst):
            p = subprocess.Popen(['git', 'clone', '--bare', '--quiet', '--filter=blob:none', f'--shallow-since={SHALLOW_SINCE}',
                                  f'https://github.com/{r}.git', dst], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                                 env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
            t0 = time.time()
            while p.poll() is None:
                time.sleep(5)
                if time.time() - t0 > CLONE_TIMEOUT_S: p.kill(); status = 'timeout'; break
                if os.path.exists(dst) and du(dst) > CLONE_MAX_BYTES: p.kill(); status = 'too_big'; break
            if status == 'ok' and p.returncode != 0: status = 'failed'
            if status != 'ok': shutil.rmtree(dst, ignore_errors=True)
        T.stop(r, status)
        if status == 'ok': ok.append(r)
    json.dump(ok, open('data/cloned_repos.json', 'w')); print('cloned', len(ok), 'of attempted', len(T.cpus))

FMT = '%x1e%H%x1f%P%x1f%at%x1f%ae%x1f%an%x1f%s'
def commit_table(repo):
    out = git(repo, 'log', '--all', '--no-renames', '--name-only', f'--format={FMT}', timeout=3600).stdout
    rows = []
    for blk in out.split('\x1e')[1:]:
        head, _, rest = blk.partition('\n'); h, par, at, ae, an, subj = (head.split('\x1f') + [''] * 6)[:6]
        files = [l for l in rest.split('\n') if l.strip()]
        rows.append({'h': h, 'np': len(par.split()), 'p1': (par.split() or [''])[0], 't': int(at or 0), 'ae': ae.lower(),
                     'an': an, 's': subj, 'files': files})
    return rows

def inline_y(rp, c):
    """Rust inline-test check (frozen rule common_confirm.rust_inline_touched) on up to MAX_RS_FILES changed production .rs
    files of commit c (first-parent diff). Reads blobs (lazy fetch in blobless clones). Returns 0/1."""
    rs = sorted(f for f in c['files'] if f.endswith('.rs') and is_prod_path2(f))[:MAX_RS_FILES]
    base = c['p1'] or EMPTY_TREE
    for f in rs:
        d = git(rp, 'diff', '-U0', '--no-renames', '--no-color', base, c['h'], '--', f).stdout
        if not d.strip(): continue
        o = git(rp, 'show', f'{base}:{f}'); n = git(rp, 'show', f'{c["h"]}:{f}')
        if rust_inline_touched(o.stdout if o.returncode == 0 else '', n.stdout if n.returncode == 0 else '', d): return 1
    return 0

def extract(repos_dir='repos', order_file='data/sample_order_confirm.json', cloned_file='data/cloned_repos.json', out='out',
            lab='labelling', timing='logs/repo_timing_extract.csv', check_first=True):
    os.makedirs(out, exist_ok=True); os.makedirs(lab + '/packet', exist_ok=True)
    S = json.load(open(order_file)); cloned = json.load(open(cloned_file)); T = Timer(timing)
    excl, ex_adv = first_study_excluded() if check_first else (set(), [])
    assert not set(cloned) & excl, 'DISJOINTNESS VIOLATION (repos)'
    cases, ctrl_i, ctrl_a, counts, seen_case_h = [], [], [], {}, {}
    for r in cloned:
        T.start(); rp = f'{repos_dir}/{r.replace("/", "__")}.git'; rng = random.Random(f'{SEED}:{r}')
        types = S.get('advisory_types', {}).get(r, {})
        C = commit_table(rp); sh = f'{rp}/shallow'
        bound = set(open(sh).read().split()) if os.path.exists(sh) else set()
        C = [c for c in C if c['h'] not in bound]; adv = [a.lower() for a in S['advisory_commits'][r]]
        is_adv = lambda h: any(h.startswith(a) for a in adv)
        for c in C:
            if c['np'] > 1 and is_adv(c['h']):
                c['files'] = [l for l in git(rp, 'diff', '--no-renames', '--name-only', c['p1'], c['h']).stdout.split('\n') if l.strip()]
            c['yp'] = int(any(is_test_path2(f) for f in c['files'])); c['y1'] = int(any(C1.is_test_path(f) for f in c['files']))
            c['nprod'] = sum(is_prod_path2(f) for f in c['files']); c['bin'] = size_bin(c['nprod'])
            c['bot'] = bool(BOT.search(c['ae'] + ' ' + c['an'])); c['manifest_only'] = is_manifest_only2(c['files'])
        byauth = {}
        for c in C:
            if c['np'] <= 1: byauth.setdefault(c['ae'], []).append((c['t'], c['yp']))
        icache = {}
        def final_y(c):
            if c['h'] not in icache: icache[c['h']] = 1 if c['yp'] else inline_y(rp, c)
            return icache[c['h']]
        def y_win(c, y): return int(y or any(v for t, v in byauth.get(c['ae'], []) if abs(t - c['t']) <= 3 * DAY))
        seen = set(); found = []
        for c in C:
            if is_adv(c['h']) and c['h'] not in seen: seen.add(c['h']); found.append(c)
        dated = [c for c in found if c['t'] >= MIN_CASE_TIME and not c['bot']]
        man_cases = sum(c['manifest_only'] for c in dated)
        elig = [c for c in dated if c['nprod'] >= 1]
        hit_first = [c for c in elig if any(c['h'].startswith(a) for a in ex_adv)]                     # held-out at commit level
        n_first = len(hit_first); elig = [c for c in elig if c not in hit_first]
        n_dup = sum(c['h'] in seen_case_h for c in elig); elig = [c for c in elig if c['h'] not in seen_case_h]   # forks in sample
        rng.shuffle(elig); elig = elig[:CAP_SEC]
        pool0 = [c for c in C if c['np'] <= 1 and not is_adv(c['h']) and not c['bot'] and FIX_MSG.search(c['s']) and not SEC_MSG.search(c['s'])]
        man_pool = sum(c['manifest_only'] for c in pool0)
        pool = [c for c in pool0 if c['nprod'] >= 1]; ipool = [c for c in pool if ISSUE_REF.search(c['s'])]
        fixtype = lambda h: any(h.startswith(a) and 'FIX' in t for a, t in types.items())
        rng_i = random.Random(f'{SEED}:{r}:issue'); rng_a = random.Random(f'{SEED}:{r}:allfix'); nd_i = nd_a = 0
        for i, k in enumerate(elig):
            cid = f'{r}#{i}'; seen_case_h[k['h']] = r
            ci = [c for c in ipool if c['bin'] == k['bin'] and abs(c['t'] - k['t']) <= WINDOW_DAYS * DAY]
            ca = [c for c in pool if c['bin'] == k['bin'] and abs(c['t'] - k['t']) <= WINDOW_DAYS * DAY]
            pi = rng_i.sample(ci, min(N_CTRL, len(ci))); pa = rng_a.sample(ca, min(N_CTRL, len(ca)))
            nd_i += not pi; nd_a += not pa
            if not pi and not pa: continue
            yk = final_y(k)
            cases.append({'case': cid, 'repo': r, 'h': k['h'], 'y': yk, 'yp': k['yp'], 'y1': k['y1'], 'yw': y_win(k, yk), 'bin': k['bin'],
                          'merge': int(k['np'] > 1), 'fix_type': int(fixtype(k['h'])), 'n_ctrl_issue': len(pi), 'n_ctrl_all': len(pa),
                          'rs': int(any(f.endswith('.rs') for f in k['files']))})
            for lst, picks in ((ctrl_i, pi), (ctrl_a, pa)):
                for c in picks:
                    yc = final_y(c)
                    lst.append({'case': cid, 'repo': r, 'h': c['h'], 'y': yc, 'yp': c['yp'], 'y1': c['y1'], 'yw': y_win(c, yc),
                                'issue': int(bool(ISSUE_REF.search(c['s'])))})
        counts[r] = {'commits': len(C), 'adv_listed': len(adv), 'adv_found': len(found), 'eligible_capped': len(elig),
                     'no_issue_control': nd_i, 'no_allfix_control': nd_a, 'manifest_only_cases_dropped': man_cases,
                     'manifest_only_pool_dropped': man_pool, 'first_study_commit_matches_dropped': n_first,
                     'cross_repo_duplicate_cases_dropped': n_dup, 'inline_checks_run': len(icache)}
        T.stop(r, 'ok')
    json.dump({'cases': cases, 'controls_issue': ctrl_i, 'controls_allfix': ctrl_a}, open(f'{out}/matched.json', 'w'))
    json.dump(counts, open(f'{out}/repo_counts.json', 'w'))
    # ---- blind labelling packet (LABELLING.md): 60 random cases with >=1 issue-linked control + 60 random issue-linked controls ----
    rng = random.Random(SEED); pc = [x for x in cases if x['n_ctrl_issue'] > 0]
    a = rng.sample(pc, min(LABEL_N, len(pc))); b = rng.sample(ctrl_i, min(LABEL_N, len(ctrl_i)))
    items = [('sec', x) for x in a] + [('ctl', x) for x in b]; rng.shuffle(items); key = {}
    for j, (arm, x) in enumerate(items, 1):
        lid = f'L{j:03d}'; rp = f'{repos_dir}/{x["repo"].replace("/", "__")}.git'
        show = git(rp, 'show', '--first-parent', '--no-renames', '--format=', '--stat=200', '--patch', x['h']).stdout.split('\n')
        trunc = len(show) > 800
        open(f'{lab}/packet/{lid}.txt', 'w').write(f'repo: {x["repo"]}\n(commit message and hash withheld)'
                                                   f'{"  [diff truncated at 800 lines; the --stat file list above the patch is complete]" if trunc else ""}\n\n'
                                                   + '\n'.join(show[:800]))
        key[lid] = {'arm': arm, 'rule_y': x['y']}
    kb = json.dumps(key, sort_keys=True).encode(); open(f'{out}/label_key.SEALED.json', 'wb').write(kb)
    print('extract done: repos', len(cloned), 'cases', len(cases), 'controls_issue', len(ctrl_i), 'controls_allfix', len(ctrl_a),
          'label_key sha256', hashlib.sha256(kb).hexdigest())

def score(out='out', lab='labelling'):
    M = json.load(open(f'{out}/matched.json')); key = json.load(open(f'{out}/label_key.SEALED.json'))
    labels = {r['id']: int(r['label']) for r in csv.DictReader(open(f'{lab}/labels.csv'))}
    g = {}
    for arm in ('sec', 'ctl'):
        ids = [i for i, v in key.items() if v['arm'] == arm and i in labels]
        pos = [i for i in ids if labels[i] == 1]; neg = [i for i in ids if labels[i] == 0]
        g[arm] = (sum(key[i]['rule_y'] == labels[i] for i in ids), len(ids), sum(key[i]['rule_y'] == 0 for i in pos), len(pos),
                  sum(key[i]['rule_y'] == 1 for i in neg), len(neg))
    gate_res = label_gate(*[g[a][k] for k, a in ((0, 'sec'), (1, 'sec'), (0, 'ctl'), (1, 'ctl'), (2, 'sec'), (3, 'sec'), (2, 'ctl'),
                                                  (3, 'ctl'), (4, 'sec'), (5, 'sec'), (4, 'ctl'), (5, 'ctl'))])
    cases = M['cases']; repos = sorted({c['repo'] for c in cases}); rid = {r: i for i, r in enumerate(repos)}
    def group(L):
        d = {}
        for c in L: d.setdefault(c['case'], []).append(c)
        return d
    CI_, CA_ = group(M['controls_issue']), group(M['controls_allfix'])
    def rows(ctr, yk='y', drop=(), ctrl_filter=None, case_filter=None):
        R = []
        for k in cases:
            if k['repo'] in drop or (case_filter is not None and not case_filter(k)): continue
            cc = [c for c in ctr.get(k['case'], []) if ctrl_filter is None or ctrl_filter(c)]
            if cc: R.append((k[yk] - np.mean([c[yk] for c in cc]), rid[k['repo']], k[yk], np.mean([c[yk] for c in cc])))
        return np.array(R)
    def est(R):
        if len(R) == 0: return {'D': float('nan'), 'lo': float('nan'), 'hi': float('nan'), 'n_cases': 0, 'n_repos': 0}
        e, lo, hi = stats.bootstrap_ci(lambda d: float(d[:, 0].mean()), R, clusters=R[:, 1], B=2000, seed=SEED)
        return {'D': round(e, 4), 'lo': round(lo, 4), 'hi': round(hi, 4), 'n_cases': int(len(R)), 'n_repos': int(len(set(R[:, 1]))),
                'p_sec': round(float(R[:, 2].mean()), 4), 'p_ctl': round(float(R[:, 3].mean()), 4)}
    def est_repo_equal(R):
        reps = np.array([R[R[:, 1] == u, 0].mean() for u in np.unique(R[:, 1])])
        e, lo, hi = stats.bootstrap_ci(lambda d: float(d.mean()), reps, B=2000, seed=SEED)
        return {'D': round(e, 4), 'lo': round(lo, 4), 'hi': round(hi, 4), 'n_repos': int(len(reps))}
    P = rows(CI_); prim = est(P)
    ncase = {}
    for k in cases: ncase[k['repo']] = ncase.get(k['repo'], 0) + 1
    top5 = [r for r, _ in sorted(ncase.items(), key=lambda x: (-x[1], x[0]))[:5]]
    guards = {'S1_author_3day_window': est(rows(CI_, 'yw')), 'S3_leave_top5_repos': est(rows(CI_, drop=set(top5))),
              'S4_repo_equal_weight': est_repo_equal(P) if len(P) else {'D': float('nan'), 'lo': float('nan')}}
    gd = {k: (v['D'], v['lo']) for k, v in guards.items()}
    dec = decide(prim['D'], prim['lo'], prim['hi'], gd, gate_res.get('pass'))
    corr = float('nan')
    if 'se_sec' in gate_res and len(P):
        corr = corrected_D(prim['p_sec'], prim['p_ctl'], gate_res['se_sec'], gate_res['sp_sec'], gate_res['se_ctl'], gate_res['sp_ctl'])
    flips = {arm: int(sum(1 for c in L if c['y'] == 1 and c['yp'] == 0)) for arm, L in (('sec', cases), ('ctl_issue', M['controls_issue']))}
    res = {'primary_D_issue_linked': prim, 'guards': guards, 'top5_repos_by_cases': top5, 'label_gate': gate_res,
           'label_counts': {a: dict(zip(('correct', 'n', 'fn', 'pos', 'fp', 'neg'), g[a])) for a in g},
           'descriptive': {
               'D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)': est(rows(CA_)),
               'D_S2filter_v2rule (first-study S2 construction)': est(rows(CA_, ctrl_filter=lambda c: c['issue'] == 1)),
               'D_issue_linked_v1rule (first-study path rule, no inline)': est(rows(CI_, 'y1')),
               'D_issue_linked_pathv2_no_inline': est(rows(CI_, 'yp')),
               'D_issue_linked_osv_FIX_type_cases': est(rows(CI_, case_filter=lambda k: k['fix_type'] == 1)),
               'D_issue_linked_nonmerge_cases': est(rows(CI_, case_filter=lambda k: k['merge'] == 0)),
               'D_corrected_rogan_gladen (50-60 item Se/Sp; sanity only)': corr,
               'inline_rule_flips_0_to_1': flips,
               'realized_SE_primary': round((prim['hi'] - prim['lo']) / 3.92, 4) if prim['n_cases'] else None,
               'screen_SE_projection': 0.0169,
               'cases_total': len(cases), 'cases_without_issue_control': int(sum(k['n_ctrl_issue'] == 0 for k in cases))},
           'decision': dec}
    json.dump(res, open(f'{out}/results.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float))
    print('FINAL CALL:', dec); return res

# ---------------- known-answer smoke (synthetic, local) ----------------
LIB0 = 'pub fn core(x: u32) -> u32 {\n    x + 1\n}\n\n#[cfg(test)]\nmod tests {\n    use super::*;\n    #[test]\n    fn t0() { assert_eq!(core(1), 2); }\n}\n'
def smoke(mode):
    """30 synthetic repos built with git fast-import. Each: 25 advisory commits, 100 'fix ... (#n)' commits, 40 'fix ...' commits
    without an issue ref, 30 feature commits; every commit changes exactly 1 production file (same size bin).
    go  : security commits touch tests 60% (half of those ONLY inside the #[cfg(test)] module of src/lib.rs), issue-linked
          fixes 30%  -> D = +0.30, must return GO and the inline rule must flip > 0 security commits.
    kill: everything 40% -> must return KILL. Labels = rule, so the gate passes by construction."""
    import tempfile; d = tempfile.mkdtemp(prefix=f'vfcc_smoke_{mode}_'); os.makedirs(f'{d}/repos'); order, advs, types = [], {}, {}
    p_sec, p_fix = (0.6, 0.3) if mode == 'go' else (0.4, 0.4)
    for rn in range(30):
        rng = random.Random(f'{mode}:{rn}'); bare = f'{d}/repos/synth__r{rn}.git'
        subprocess.run(['git', 'init', '-q', '--bare', bare], check=True)
        plan = ['sec'] * 25 + ['fixi'] * 100 + ['fixn'] * 40 + ['feat'] * 30; rng.shuffle(plan)
        def rates(p, m): k = round(p * m); return rng.sample([1] * k + [0] * (m - k), m)
        touch = {'sec': rates(p_sec, 25), 'fixi': rates(p_fix, 100), 'fixn': rates(p_fix, 40), 'feat': rates(0.3, 30)}
        idx = {k: 0 for k in touch}; lib = LIB0; stream, t, marks = [], 1500000000, []
        def blob(path, text): b = text.encode(); return f'M 100644 inline {path}\ndata {len(b)}\n'.encode() + b + b'\n'
        for n, kind in enumerate(plan, 1):
            t += rng.randint(3600, 2 * DAY); au = rng.randrange(300); tt = touch[kind][idx[kind]]; idx[kind] += 1
            msg = {'sec': 'harden parser', 'fixi': f'fix wrong offset (#{n})', 'fixn': 'fix wrong offset', 'feat': 'add option'}[kind].encode()
            ch = b''
            inline = tt and kind == 'sec' and n % 2 == 0
            if inline:   # production edit + inline test edit, both in src/lib.rs (1 prod file)
                lib = lib.replace('    use super::*;\n', f'    use super::*;\n    #[test]\n    fn t{n}() {{ assert!(core(0) > 0); }}\n')
                lib = lib.replace('pub fn core', f'// rev {n}\npub fn core')
                ch += blob('src/lib.rs', lib)
            else:
                ch += blob(f'src/m{n % 7}.rs', f'pub fn f() -> u32 {{ {n} }}\n')
                if tt: ch += blob(f'tests/t{n}.rs', f'#[test]\nfn t() {{ assert_eq!({n}, {n}); }}\n')
            stream.append(f'commit refs/heads/main\nmark :{n}\nauthor Dev{au} <dev{au}@x.org> {t} +0000\ncommitter Dev{au} <dev{au}@x.org> {t} +0000\ndata {len(msg)}\n'.encode() + msg + b'\n'
                          + (f'from :{n - 1}\n'.encode() if n > 1 else b'') + ch + b'\n')
            if kind == 'sec': marks.append(n)
        stream.append(''.join(f'get-mark :{m}\n' for m in marks).encode())
        p = subprocess.run(['git', '-C', bare, 'fast-import', '--quiet'], input=b''.join(stream), capture_output=True)
        if p.returncode: sys.exit('fast-import failed: ' + p.stderr.decode()[-500:])
        hs = [l.strip()[:12] for l in p.stdout.decode().split('\n') if l.strip()]; assert len(hs) == 25, len(hs)
        name = f'synth/r{rn}'; order.append(name); advs[name] = hs; types[name] = {h: ['FIX'] for h in hs}
    json.dump({'order': order, 'advisory_commits': advs, 'advisory_types': types}, open(f'{d}/order.json', 'w'))
    json.dump(order, open(f'{d}/cloned.json', 'w'))
    extract(f'{d}/repos', f'{d}/order.json', f'{d}/cloned.json', f'{d}/out', f'{d}/lab', f'{d}/timing.csv', check_first=False)
    key = json.load(open(f'{d}/out/label_key.SEALED.json'))
    with open(f'{d}/lab/labels.csv', 'w') as f: f.write('id,label\n'); [f.write(f'{i},{v["rule_y"]}\n') for i, v in key.items()]
    res = score(f'{d}/out', f'{d}/lab'); want = 'GO' if mode == 'go' else 'KILL'; got = res['decision']['call']
    fl = res['descriptive']['inline_rule_flips_0_to_1']['sec']; ok = got == want and (fl > 0 if mode == 'go' else True)
    print(f'SMOKE[{mode}] expected {want}, got {got}; inline flips (sec) {fl}; primary {res["primary_D_issue_linked"]} -> {"PASS" if ok else "FAIL"} (synthetic only)')
    shutil.rmtree(d, ignore_errors=True)
    if not ok: sys.exit(1)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    for p in ('clone', 'extract', 'score'): g.add_argument('--' + p, action='store_true')
    g.add_argument('--smoke', choices=('go', 'kill'))
    a = ap.parse_args(); os.makedirs('logs', exist_ok=True)
    if a.smoke: smoke(a.smoke)
    else:
        gate(); take_lock()
        if a.clone: clone()
        elif a.extract: extract()
        else: score()
