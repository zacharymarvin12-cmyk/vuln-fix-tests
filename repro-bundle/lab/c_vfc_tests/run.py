"""c_vfc_tests gated pipeline. Phases (each refuses unless CRITIC_CLEARED exists and PREREG.sha256 matches):
  --clone   blobless, shallow-since clones of the first N_REPOS repos in data/sample_order.json that clone OK
  --extract per-repo commit tables, matched cases/controls, labelling packet (prints no rates)
  --score   needs labelling/labels.csv; label gate, G with repo-cluster bootstrap, guards, decide()
  --smoke go|kill  A1 known-answer end-to-end test on 40 SYNTHETIC repos (git fast-import; no network, no real repo, no gate)
Launch: OMP_NUM_THREADS=1 nice -n 19 python3 run.py --<phase>. Never touches /workspace/lab/cpu.lock.
Per-repo CPU seconds (self + git children) and wall are logged to logs/repo_timing_<phase>.csv; items over 2x the
running median CPU are flagged (LESSONS 2026-11-18: time in CPU seconds, the box sleeps)."""
import argparse, csv, hashlib, json, os, random, resource, shutil, statistics, subprocess, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
from common import (is_test_path, is_prod_path, is_manifest_only, size_bin, FIX_MSG, SEC_MSG, BOT, ISSUE_REF, SEED, N_REPOS, CAP_SEC,
                    N_CTRL, WINDOW_DAYS, SHALLOW_SINCE, MIN_CASE_TIME, CLONE_TIMEOUT_S, CLONE_MAX_BYTES, stats)
from decide import decide, label_gate, corrected_G, GO_GUARDS
FROZEN = ['common.py', 'decide.py', 'run.py', 'sample.py', 'test_decide.py', 'test_common.py', 'LABELLING.md', 'data/sample_order.json',
          'oc_guards.py']   # A1: AMENDMENTS.md is append-only, so its A1 section is hashed as AMENDMENTS.md#A1
DAY = 86400

def amendment_text(tag, path='AMENDMENTS.md'):
    """One amendment section: from '## <tag> ' to the next '## ' heading or EOF (later entries, e.g. the labels hash, are appended)."""
    t = open(path, encoding='utf-8').read(); i = t.index(f'## {tag} '); j = t.find('\n## ', i + 1)
    return t[i:] if j < 0 else t[i:j]

def gate():
    if not os.path.exists('CRITIC_CLEARED'): sys.exit('REFUSED: CRITIC_CLEARED missing (plan review not cleared).')
    reg = dict(l.split()[::-1] for l in open('PREREG.sha256') if l.strip())
    body = open('PREREG.md', encoding='utf-8').read().split('<!-- HASH BLOCK -->')[0]
    if reg.get('PREREG.md#body') != hashlib.sha256(body.encode()).hexdigest(): sys.exit('REFUSED: PREREG body changed')
    if reg.get('AMENDMENTS.md#A1') != hashlib.sha256(amendment_text('A1').encode()).hexdigest(): sys.exit('REFUSED: amendment A1 changed')
    for f in FROZEN:
        if reg.get(f) != hashlib.sha256(open(f, 'rb').read()).hexdigest(): sys.exit(f'REFUSED: {f} changed after hashing')

class Timer:
    """CPU seconds of this process + finished git children, plus wall, per item; flags > 2x running median CPU."""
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

def du(path):
    return sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(path) for f in fs)

def clone(repos_dir='repos'):
    S = json.load(open('data/sample_order.json')); os.makedirs(repos_dir, exist_ok=True); T = Timer('logs/repo_timing_clone.csv'); ok = []
    for r in S['order']:
        if len(ok) >= N_REPOS: break
        dst = f'{repos_dir}/{r.replace("/", "__")}.git'; T.start(); status = 'ok'
        if not os.path.exists(dst):
            p = subprocess.Popen(['git', 'clone', '--bare', '--quiet', '--filter=blob:none', f'--shallow-since={SHALLOW_SINCE}',
                                  f'https://github.com/{r}.git', dst], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            t0 = time.time()
            while p.poll() is None:
                time.sleep(5)
                if time.time() - t0 > CLONE_TIMEOUT_S: p.kill(); status = 'timeout'; break
                if os.path.exists(dst) and du(dst) > CLONE_MAX_BYTES: p.kill(); status = 'too_big'; break
            if status == 'ok' and p.returncode != 0: status = 'failed'
            if status != 'ok': shutil.rmtree(dst, ignore_errors=True)
        T.stop(r, status)
        if status == 'ok': ok.append(r)
    json.dump(ok, open('data/cloned_repos.json', 'w')); print('cloned', len(ok), 'of attempted', T.w and len(T.cpus))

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

def extract(repos_dir='repos', order_file='data/sample_order.json', cloned_file='data/cloned_repos.json', out='out', lab='labelling',
            timing='logs/repo_timing_extract.csv'):
    os.makedirs(out, exist_ok=True); os.makedirs(lab + '/packet', exist_ok=True)
    S = json.load(open(order_file)); cloned = json.load(open(cloned_file)); T = Timer(timing)
    cases, ctrls, counts = [], [], {}
    for r in cloned:
        T.start(); rp = f'{repos_dir}/{r.replace("/", "__")}.git'; rng = random.Random(f'{SEED}:{r}')
        types = S.get('advisory_types', {}).get(r, {})
        C = commit_table(rp); sh = f'{rp}/shallow'
        bound = set(open(sh).read().split()) if os.path.exists(sh) else set()   # shallow-boundary commits show every file as added
        C = [c for c in C if c['h'] not in bound]; adv = [a.lower() for a in S['advisory_commits'][r]]
        is_adv = lambda h: any(h.startswith(a) for a in adv)
        for c in C:
            if c['np'] > 1 and is_adv(c['h']):          # advisory merge commit: diff vs first parent
                c['files'] = [l for l in git(rp, 'diff', '--no-renames', '--name-only', c['p1'], c['h']).stdout.split('\n') if l.strip()]
            c['y'] = int(any(is_test_path(f) for f in c['files'])); c['nprod'] = sum(is_prod_path(f) for f in c['files'])
            c['bin'] = size_bin(c['nprod']); c['bot'] = bool(BOT.search(c['ae'] + ' ' + c['an'])); c['manifest_only'] = is_manifest_only(c['files'])
        byauth = {}
        for c in C:
            if c['np'] <= 1: byauth.setdefault(c['ae'], []).append((c['t'], c['y']))
        def y_win(c): return int(any(y for t, y in byauth.get(c['ae'], []) if abs(t - c['t']) <= 3 * DAY))
        seen = set(); found = []
        for c in C:
            if is_adv(c['h']) and c['h'] not in seen: seen.add(c['h']); found.append(c)
        dated = [c for c in found if c['t'] >= MIN_CASE_TIME and not c['bot']]
        man_cases = sum(c['manifest_only'] for c in dated)                 # A1 fix 1: dependency-only commits dropped from cases
        elig = [c for c in dated if c['nprod'] >= 1]                        # nprod excludes manifests, so they fall out here
        rng.shuffle(elig); elig = elig[:CAP_SEC]
        pool0 = [c for c in C if c['np'] <= 1 and not is_adv(c['h']) and not c['bot']
                 and FIX_MSG.search(c['s']) and not SEC_MSG.search(c['s'])]
        man_pool = sum(c['manifest_only'] for c in pool0)                  # A1 fix 1: dependency-only commits dropped from controls
        pool = [c for c in pool0 if c['nprod'] >= 1]
        fixtype = lambda h: any(h.startswith(a) and 'FIX' in t for a, t in types.items())
        nd = 0
        for i, k in enumerate(elig):
            cand = [c for c in pool if c['bin'] == k['bin'] and abs(c['t'] - k['t']) <= WINDOW_DAYS * DAY]
            if not cand: nd += 1; continue
            pick = rng.sample(cand, min(N_CTRL, len(cand))); cid = f'{r}#{i}'
            cases.append({'case': cid, 'repo': r, 'h': k['h'], 'y': k['y'], 'yw': y_win(k), 'bin': k['bin'], 'n_ctrl': len(pick),
                          'merge': int(k['np'] > 1), 'fix_type': int(fixtype(k['h']))})
            for c in pick:
                ctrls.append({'case': cid, 'repo': r, 'h': c['h'], 'y': c['y'], 'yw': y_win(c), 'issue': int(bool(ISSUE_REF.search(c['s'])))})
        counts[r] = {'commits': len(C), 'adv_listed': len(adv), 'adv_found': len(found), 'eligible_capped': len(elig), 'no_control': nd,
                     'manifest_only_cases_dropped': man_cases, 'manifest_only_pool_dropped': man_pool}
        T.stop(r, 'ok')
    json.dump({'cases': cases, 'controls': ctrls}, open(f'{out}/matched.json', 'w')); json.dump(counts, open(f'{out}/repo_counts.json', 'w'))
    # ---- blind labelling packet (LABELLING.md): 50 random cases + 50 random drawn controls, arm hidden ----
    rng = random.Random(SEED); a = rng.sample(cases, min(50, len(cases))); b = rng.sample(ctrls, min(50, len(ctrls)))
    items = [('sec', x) for x in a] + [('ctl', x) for x in b]; rng.shuffle(items); key = {}
    for j, (arm, x) in enumerate(items, 1):
        lid = f'L{j:03d}'; rp = f'{repos_dir}/{x["repo"].replace("/", "__")}.git'
        show = git(rp, 'show', '--first-parent', '--no-renames', '--format=', '--stat=200', '--patch', x['h']).stdout.split('\n')[:400]
        open(f'{lab}/packet/{lid}.txt', 'w').write(f'repo: {x["repo"]}\n(commit message and hash withheld)\n\n' + '\n'.join(show))
        key[lid] = {'arm': arm, 'rule_y': x['y']}
    kb = json.dumps(key, sort_keys=True).encode(); open(f'{out}/label_key.SEALED.json', 'wb').write(kb)
    print('extract done: repos', len(cloned), 'cases', len(cases), 'controls', len(ctrls),
          'label_key sha256', hashlib.sha256(kb).hexdigest())        # counts only; no rates printed

def score(out='out', lab='labelling'):
    M = json.load(open(f'{out}/matched.json')); key = json.load(open(f'{out}/label_key.SEALED.json'))
    labels = {r['id']: int(r['label']) for r in csv.DictReader(open(f'{lab}/labels.csv'))}
    g = {}
    for arm in ('sec', 'ctl'):
        ids = [i for i, v in key.items() if v['arm'] == arm and i in labels]
        corr = sum(key[i]['rule_y'] == labels[i] for i in ids); pos = [i for i in ids if labels[i] == 1]
        neg = [i for i in ids if labels[i] == 0]
        g[arm] = (corr, len(ids), sum(key[i]['rule_y'] == 0 for i in pos), len(pos), sum(key[i]['rule_y'] == 1 for i in neg), len(neg))
    gate_res = label_gate(g['sec'][0], g['sec'][1], g['ctl'][0], g['ctl'][1], g['sec'][2], g['sec'][3], g['ctl'][2], g['ctl'][3],
                          g['sec'][4], g['sec'][5], g['ctl'][4], g['ctl'][5])
    cases = M['cases']; ctr = {}
    for c in M['controls']: ctr.setdefault(c['case'], []).append(c)
    repos = sorted({c['repo'] for c in cases}); rid = {r: i for i, r in enumerate(repos)}
    def rows(yk='y', ctrl_filter=None, drop=(), case_filter=None):
        R = []
        for k in cases:
            if k['repo'] in drop or (case_filter is not None and not case_filter(k)): continue
            cc = [c for c in ctr.get(k['case'], []) if ctrl_filter is None or ctrl_filter(c)]
            if cc: R.append((np.mean([c[yk] for c in cc]) - k[yk], rid[k['repo']], k[yk], np.mean([c[yk] for c in cc])))
        return np.array(R)
    def est(R):
        if len(R) == 0: return {'G': float('nan'), 'lo': float('nan'), 'hi': float('nan'), 'n_cases': 0, 'n_repos': 0}
        e, lo, hi = stats.bootstrap_ci(lambda d: float(d[:, 0].mean()), R, clusters=R[:, 1], B=2000, seed=SEED)
        return {'G': round(e, 4), 'lo': round(lo, 4), 'hi': round(hi, 4), 'n_cases': int(len(R)), 'n_repos': int(len(set(R[:, 1])))}
    def est_repo_equal(R):
        reps = np.array([R[R[:, 1] == u, 0].mean() for u in np.unique(R[:, 1])])
        e, lo, hi = stats.bootstrap_ci(lambda d: float(d.mean()), reps, B=2000, seed=SEED)
        return {'G': round(e, 4), 'lo': round(lo, 4), 'hi': round(hi, 4), 'n_repos': int(len(reps))}
    P = rows(); prim = est(P); RC = json.load(open(f'{out}/repo_counts.json'))
    top5 = sorted(repos, key=lambda r: -sum(k['repo'] == r for k in cases))[:5]      # by case COUNT (outcome-blind)
    G = {'S1_author_3day_window': est(rows('yw')), 'S2_issue_linked_controls': est(rows(ctrl_filter=lambda c: c['issue'] == 1)),
         'S3_leave_top5_repos': est(rows(drop=top5)), 'S4_repo_equal_weight': est_repo_equal(P)}
    res = {'label_gate': gate_res, 'primary': prim,
           'rates': {'P_test_sec': round(float(P[:, 2].mean()), 4), 'P_test_ctl': round(float(P[:, 3].mean()), 4)},
           'guards': G, 'top5_repos_by_case_count': top5,
           'descriptive_A1': {   # A1 fixes 1, 3, 4, 5: descriptive only, never enter decide()
               'manifest_only_cases_dropped': int(sum(v['manifest_only_cases_dropped'] for v in RC.values())),
               'manifest_only_pool_dropped': int(sum(v['manifest_only_pool_dropped'] for v in RC.values())),
               'merge_case_share': round(float(np.mean([k['merge'] for k in cases])), 4) if cases else None,
               'G_excluding_merge_cases': est(rows(case_filter=lambda k: k['merge'] == 0)),
               'G_FIX_type_cases_only': est(rows(case_filter=lambda k: k['fix_type'] == 1)),
               'G_misclassification_corrected_point': (round(corrected_G(float(P[:, 2].mean()), float(P[:, 3].mean()), gate_res['se_sec'],
                   gate_res['sp_sec'], gate_res['se_ctl'], gate_res['sp_ctl']), 4) if 'se_sec' in gate_res else None)},
           'realized_SE_vs_screen': {'SE_realized': round((prim['hi'] - prim['lo']) / 3.92, 4), 'SE_screen_conservative': 0.0236}}
    res['decision'] = decide(prim['G'], prim['lo'], prim['hi'], {k: (v['G'], v['lo']) for k, v in G.items()}, gate_res['pass'])
    nm = res['descriptive_A1']['G_excluding_merge_cases']['G']
    res['safe_line_must_say_depends_on_PR_level_cases'] = bool(nm == nm and nm < 0.05)   # A1 fix 4 (NaN -> False)
    json.dump(res, open(f'{out}/results.json', 'w'), indent=1, default=float); print(json.dumps(res, indent=1, default=float)); print('FINAL CALL:', res['decision'])
    return res

def smoke(mode):
    """A1 fix 2: known-answer end-to-end smoke on 40 SYNTHETIC repos built with git fast-import (no network, no gate).
    go  : security commits never touch tests; fix-message commits touch tests in exactly 75/150 per repo -> must return GO.
    kill: both touch tests in exactly 40% (10/25 and 60/150 per repo)                                   -> must return KILL.
    Each repo also has 8 manifest-only advisory commits and 8 manifest-only fix commits, which must be dropped (fix 1).
    Labels = rule, so the label gate passes by construction. Exits 1 unless the expected call and drop count come back."""
    import tempfile; d = tempfile.mkdtemp(prefix=f'vfc_smoke_{mode}_'); os.makedirs(f'{d}/repos'); order, advs, types = [], {}, {}
    p_sec, p_fix = (0.0, 0.5) if mode == 'go' else (0.4, 0.4)
    for rn in range(40):
        rng = random.Random(f'{mode}:{rn}'); bare = f'{d}/repos/synth__r{rn}.git'
        subprocess.run(['git', 'init', '-q', '--bare', bare], check=True)
        stream, t, marks = [], 1500000000, []
        plan = ['sec'] * 25 + ['fix'] * 150 + ['feat'] * 40 + ['sec_dep'] * 8 + ['fix_dep'] * 8; rng.shuffle(plan)
        touch = {k: rng.sample([1] * round(p * m) + [0] * (m - round(p * m)), m)          # exact per-repo rates, shuffled
                 for k, p, m in (('sec', p_sec, 25), ('fix', p_fix, 150), ('feat', 0.3, 40))}
        for n, kind in enumerate(plan, 1):
            t += rng.randint(3600, 2 * DAY)
            files = ['package.json', 'package-lock.json'] if kind.endswith('_dep') else [rng.choice(['src/a.py', 'src/b.py', 'lib/c.go', 'core/d.js'])]
            if not kind.endswith('_dep') and touch[kind].pop():
                files.append(f'tests/test_{n % 9}.py')
            msg = {'sec': 'Harden parser', 'sec_dep': 'Bump lodash', 'fix': rng.choice(['Fix crash in parser', 'fix bug #12']),
                   'fix_dep': 'Fix build: bump deps', 'feat': 'Add option'}[kind]
            who = 'sec@x' if kind.startswith('sec') else f'dev{n % 3}@x'
            stream.append(f'commit refs/heads/main\nmark :{n}\nauthor dev <{who}> {t} +0000\ncommitter dev <dev@x> {t} +0000\n'
                          f'data {len(msg)}\n{msg}\n' + ''.join(f'M 100644 inline {f}\ndata 5\n{n:04d}\n' for f in files))
            if kind.startswith('sec'): marks.append(n)
        stream.append(''.join(f'get-mark :{m}\n' for m in marks))
        p = subprocess.run(['git', '-C', bare, 'fast-import', '--quiet'], input=''.join(stream), capture_output=True, text=True)
        if p.returncode: sys.exit('fast-import failed: ' + p.stderr[-500:])
        hs = [l.strip()[:12] for l in p.stdout.split('\n') if l.strip()]; assert len(hs) == 33, len(hs)
        name = f'synth/r{rn}'; order.append(name); advs[name] = hs; types[name] = {h: ['FIX'] if i % 2 == 0 else ['WEB'] for i, h in enumerate(hs)}
    json.dump({'order': order, 'advisory_commits': advs, 'advisory_types': types}, open(f'{d}/order.json', 'w')); json.dump(order, open(f'{d}/cloned.json', 'w'))
    extract(f'{d}/repos', f'{d}/order.json', f'{d}/cloned.json', f'{d}/out', f'{d}/lab', f'{d}/timing.csv')
    key = json.load(open(f'{d}/out/label_key.SEALED.json'))
    with open(f'{d}/lab/labels.csv', 'w') as f:
        f.write('id,label\n'); [f.write(f'{i},{v["rule_y"]}\n') for i, v in key.items()]
    res = score(f'{d}/out', f'{d}/lab'); want = 'GO' if mode == 'go' else 'KILL'; got = res['decision']['call']
    dropped = res['descriptive_A1']['manifest_only_cases_dropped']; ok = got == want and dropped == 320
    print(f'SMOKE[{mode}] expected {want}, got {got}; manifest-only advisory commits dropped {dropped}/320; primary {res["primary"]} '
          f'-> {"PASS" if ok else "FAIL"}  (synthetic only)')
    shutil.rmtree(d, ignore_errors=True)
    if not ok: sys.exit(1)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    for p in ('clone', 'extract', 'score'): g.add_argument('--' + p, action='store_true')
    g.add_argument('--smoke', choices=('go', 'kill'))
    a = ap.parse_args(); os.makedirs('logs', exist_ok=True)
    if a.smoke: smoke(a.smoke)
    else:
        gate()
        if a.clone: clone()
        elif a.extract: extract()
        else: score()
