"""DEPTH E3 (E3_PLAN.md v2): do security-fix commits' extra test touches ADD tests (NEWTEST) or only edit fixtures/helpers?
Phases:
  --packets  build the 50+50 blind label packets (labelling/e3/packet/P###.txt) and the sealed key out/e3_key.SEALED.json
             (arm, commit, classifier output). Prints only counts and the key sha256. Allowed before E3.sha256 (sampling uses only
             which commits touch tests, already known from the confirmatory study).
  --classify NEWTEST for every y = 1 primary case / issue-linked control (gated) -> out/e3_classified.json
  --score    label gate (decide_depth.e3_gate), D_new, D_other, share (joint bootstrap), FE guard, e3_decide (gated)
Every real phase (--classify, --score) refuses unless CRITIC_CLEARED_E3 exists and every hash in E3.sha256 matches.
Resource plan: one process + git children, nice 19, OMP_NUM_THREADS=1, off cpu.lock, e1.watchdog (group RSS > 2 GB or
MemAvailable < 1.5 GB -> kill + logs/MEM_ABORT_e1_<tag>)."""
import argparse, hashlib, json, os, random, re, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CONF = os.path.dirname(HERE)
sys.path.insert(0, HERE); sys.path.insert(1, CONF); sys.path.append('/workspace/lab/_lib')
from common_confirm import is_test_path2, is_prod_path2, _ATTR_TEST
from e3_decide import e3_decide, share_wording
from decide_depth import e3_gate
SEED = 20261119; PACKET_SEED = 20261121; B = 2000; N_PER_ARM = 50; MAX_FILES = 20; TRUNC = 800
EMPTY_TREE = '4b825dc642cb6eb9a060e54bf8d69288fbee4904'
E3_FROZEN = ['E3_PLAN.md', 'e3.py', 'test_e3.py', 'e3_decide.py', 'test_e3_decide.py', 'E3_LABEL_INSTRUCTIONS.md',
             'out/e3_key.SEALED.json', 'decide_depth.py']

# ---------------- classifier (pure) ----------------
CODE_EXT = {'py', 'js', 'jsx', 'mjs', 'cjs', 'ts', 'tsx', 'go', 'rs', 'java', 'kt', 'kts', 'scala', 'groovy', 'rb', 'php', 'cs', 'c',
            'cc', 'cpp', 'cxx', 'h', 'hpp', 'swift', 'm', 'mm', 'ex', 'exs', 't', 'pl'}
NONCODE_DIRS = {'fixtures', '__fixtures__', '__snapshots__', '__mocks__', 'testdata', 'test-data', 'test_data', 'resources',
                'snapshots', 'golden', 'mocks', 'data'}
LANG = {**{e: 'python' for e in ('py',)}, **{e: 'js' for e in ('js', 'jsx', 'mjs', 'cjs', 'ts', 'tsx')}, 'go': 'go', 'rs': 'rust',
        **{e: 'jvm' for e in ('java', 'kt', 'kts', 'scala', 'groovy')}, 'rb': 'ruby', 'php': 'php', 'cs': 'csharp',
        **{e: 'cpp' for e in ('c', 'cc', 'cpp', 'cxx', 'h', 'hpp')}, **{e: 'swift' for e in ('swift', 'm', 'mm')},
        **{e: 'elixir' for e in ('ex', 'exs')}, 't': 'perl', 'pl': 'perl'}
_CFG = re.compile(r'#\[\s*cfg\b')
PAT = {
    'python': re.compile(r'^\s*(async\s+)?def\s+test\w*\s*\('),
    'js': re.compile(r'''^\s*(it|test)(\.(only|each\(.*\)|concurrent))?\s*\(\s*['"`]'''),
    'go': re.compile(r'^func\s+(Test|Fuzz)\w*\s*\('),
    'jvm': re.compile(r'@(Test|ParameterizedTest|RepeatedTest|TestFactory)\b|\btest\s*\(\s*"'),
    'ruby': re.compile(r'''^\s*(it|specify|scenario|test)\s+['"]|^\s*def\s+test_'''),
    'php': re.compile(r'function\s+test\w*\s*\(|@test\b|#\[Test\]'),
    'csharp': re.compile(r'\[(Test|Fact|Theory|TestMethod|TestCase)\b'),
    'cpp': re.compile(r'\b(TEST|TEST_F|TEST_P|TYPED_TEST|BOOST_AUTO_TEST_CASE|START_TEST)\s*\('),
    'swift': re.compile(r'func\s+test\w*\s*\(|-\s*\(void\)\s*test\w*'),
    'elixir': re.compile(r'^\s*test\s+"'),
}
def rust_test_attr(line): return bool(_ATTR_TEST.search(line)) and not _CFG.search(line)

def ext(p):
    n = p.rsplit('/', 1)[-1]
    return n.rsplit('.', 1)[-1].lower() if '.' in n else ''

def is_test_code(p):
    parts = p.replace('\\', '/').split('/')
    return (is_test_path2(p) and ext(p) in CODE_EXT and not any(s.lower() in NONCODE_DIRS for s in parts[:-1])
            and not p.endswith('.snap'))

def def_count(lines, lang):
    if lang == 'rust': return sum(rust_test_attr(l) for l in lines)
    pat = PAT.get(lang)
    return 0 if pat is None else sum(bool(pat.search(l)) for l in lines)   # perl: (a) only

def classify(files):
    """files: [{'status': 'A'|'M'|'D'|'R'|'C'|'T', 'path': new path, 'old': old path or None, 'added': [...], 'removed': [...]}]
    for ONE commit's first-parent diff (rename detection on). Returns {'newtest': 0/1, 'via': 'a'|'b'|'c'|None, 'n_test_code': k}.
    (a) a test-code file with status A; (b) a modified/renamed test-code file whose added test-definition lines outnumber the removed
    ones; (c) a production .rs file whose added #[test]-family attributes (not #[cfg(test)]) outnumber the removed ones.
    At most 20 test-code files (sorted by path) and 20 production .rs files are examined."""
    tc = sorted((f for f in files if is_test_code(f['path'])), key=lambda f: f['path'])[:MAX_FILES]
    if any(f['status'] == 'A' for f in tc): return {'newtest': 1, 'via': 'a', 'n_test_code': len(tc)}
    for f in tc:
        if f['status'] in ('M', 'R', 'C', 'T'):
            lang = LANG[ext(f['path'])]
            if def_count(f.get('added', []), lang) > def_count(f.get('removed', []), lang):
                return {'newtest': 1, 'via': 'b', 'n_test_code': len(tc)}
    rs = sorted((f for f in files if f['path'].endswith('.rs') and is_prod_path2(f['path']) and f['status'] != 'D'),
                key=lambda f: f['path'])[:MAX_FILES]
    for f in rs:
        if sum(rust_test_attr(l) for l in f.get('added', [])) > sum(rust_test_attr(l) for l in f.get('removed', [])):
            return {'newtest': 1, 'via': 'c', 'n_test_code': len(tc)}
    return {'newtest': 0, 'via': None, 'n_test_code': len(tc)}

# ---------------- git extraction ----------------
_HDR = re.compile(r'^diff --git a/(.*) b/(.*)$')
def parse_name_status(text):
    """`git diff-tree -r -M --name-status` lines -> [(status letter, old, new)]."""
    out = []
    for l in text.split('\n'):
        if not l.strip(): continue
        p = l.split('\t'); s = p[0][0]
        if s in 'RC' and len(p) >= 3: out.append((s, p[1], p[2]))
        elif len(p) >= 2: out.append((s, None, p[1]))
    return out

def parse_u0(text):
    """Multi-file `git diff -U0 -M` -> {new path: (added lines, removed lines)} (old path for deletions)."""
    res, cur = {}, None
    for l in text.split('\n'):
        m = _HDR.match(l)
        if m: cur = m.group(2); res[cur] = ([], []); continue
        if cur is None or l.startswith('+++') or l.startswith('---') or l.startswith('@@'): continue
        if l.startswith('+'): res[cur][0].append(l[1:])
        elif l.startswith('-'): res[cur][1].append(l[1:])
    return res

def _git(repo, *a, inp=None):
    return subprocess.run(['git', '-C', repo, *a], input=inp, capture_output=True, text=True, errors='replace', timeout=1800)

def commit_files(repo, h, want=lambda p: is_test_code(p) or (p.endswith('.rs') and is_prod_path2(p))):
    """First-parent diff of commit h with rename detection; returns classify() input for the relevant files only."""
    par = _git(repo, 'rev-parse', '-q', '--verify', f'{h}^1').stdout.strip() or EMPTY_TREE
    ns = [x for x in parse_name_status(_git(repo, 'diff-tree', '-r', '-M', '--name-status', '--no-commit-id', par, h).stdout) if want(x[2])]
    if not ns: return []
    paths = sorted({p for s, o, n in ns for p in (o, n) if p})
    u0 = parse_u0(_git(repo, 'diff', '-U0', '-M', '--no-color', '--no-ext-diff', par, h, '--', *paths).stdout)
    return [{'status': s, 'old': o, 'path': n, 'added': u0.get(n, ([], []))[0], 'removed': u0.get(n, ([], []))[1]} for s, o, n in ns]

def prefetch(repo, hs):
    """Batch-fetch the missing blobs of relevant files (as gate0.lines_changed) so diffs do not lazy-fetch one by one."""
    need = set()
    for h in hs:
        par = _git(repo, 'rev-parse', '-q', '--verify', f'{h}^1').stdout.strip() or EMPTY_TREE
        for l in _git(repo, 'diff-tree', '-r', '--no-renames', par, h).stdout.split('\n'):
            if not l.startswith(':'): continue
            meta, path = l.split('\t', 1); f = meta.split()
            if is_test_code(path) or is_test_path2(path) or (path.endswith('.rs') and is_prod_path2(path)):
                need.update(o for o in (f[2], f[3]) if set(o) != {'0'})
    if not need or _git(repo, 'config', '--get', 'remote.origin.promisor').stdout.strip() != 'true': return
    env = {**os.environ, 'GIT_NO_LAZY_FETCH': '1'}
    p = subprocess.run(['git', '-C', repo, 'cat-file', '--batch-check=%(objectname) %(objecttype)'], input='\n'.join(sorted(need)) + '\n',
                       capture_output=True, text=True, env=env)
    miss = [l.split()[0] for l in p.stdout.split('\n') if l.endswith(' missing')]
    for i in range(0, len(miss), 2000):
        _git(repo, '-c', 'fetch.negotiationAlgorithm=noop', 'fetch', '--no-tags', '--no-write-fetch-head', '--recurse-submodules=no',
             '--filter=blob:none', '--stdin', 'origin', inp='\n'.join(miss[i:i + 2000]) + '\n')

def rp(r, repos_dir=f'{CONF}/repos'): return f'{repos_dir}/{r.replace("/", "__")}.git'

# ---------------- gate ----------------
def gate(d=HERE):
    if not os.path.exists(f'{d}/CRITIC_CLEARED_E3'): sys.exit('REFUSED: CRITIC_CLEARED_E3 missing.')
    if not os.path.exists(f'{d}/E3.sha256'): sys.exit('REFUSED: E3.sha256 missing.')
    reg = dict(l.split()[::-1] for l in open(f'{d}/E3.sha256') if l.strip())
    for f in E3_FROZEN:
        if reg.get(f) != hashlib.sha256(open(f'{d}/{f}', 'rb').read()).hexdigest(): sys.exit(f'REFUSED: {f} missing from or changed after E3.sha256')

# ---------------- sample / packets ----------------
def primary(M):
    ctl = {}
    for c in M['controls_issue']: ctl.setdefault(c['case'], []).append(c)
    cases = [k for k in M['cases'] if ctl.get(k['case'])]
    return cases, ctl

def sample_packets(M, seed=PACKET_SEED, n=N_PER_ARM):
    """50 y=1 primary cases + 50 y=1 issue-linked controls (unique commits, sorted then seeded sample); only y is read."""
    cases, ctl = primary(M)
    sec = sorted({(k['repo'], k['h']) for k in cases if k['y'] == 1})
    con = sorted({(c['repo'], c['h']) for cc in ctl.values() for c in cc if c['y'] == 1} - set(sec))
    rng = random.Random(seed); a = rng.sample(sec, n); b = rng.sample(con, n)
    items = [('sec',) + x for x in a] + [('ctl',) + x for x in b]; rng.shuffle(items)
    return items

def packet_text(repo, h, repos_dir=f'{CONF}/repos'):
    r = rp(repo, repos_dir); par = _git(r, 'rev-parse', '-q', '--verify', f'{h}^1').stdout.strip() or EMPTY_TREE
    ns = parse_name_status(_git(r, 'diff-tree', '-r', '-M', '--name-status', '--no-commit-id', par, h).stdout)
    tp = [x for x in ns if is_test_path2(x[2]) or (x[1] and is_test_path2(x[1]))]
    note = ''
    if not tp:      # y came from the Rust inline rule: show the production .rs files that contain the test edits
        tp = [x for x in ns if x[2].endswith('.rs') and is_prod_path2(x[2])][:MAX_FILES]
        note = '(no test-directory files: the test code is inline in these Rust source files)\n'
    paths = sorted({p for s, o, n in tp for p in (o, n) if p})
    lst = '\n'.join(f'{s}\t{(o + " -> ") if o else ""}{n}' for s, o, n in tp)
    diff = _git(r, 'diff', '-M', '--no-color', '--no-ext-diff', par, h, '--', *paths).stdout.split('\n') if paths else []
    trunc = len(diff) > TRUNC
    return (f'repo: {repo}\n(commit message, hash and group withheld; only test files are shown; A = added, M = modified, '
            f'D = deleted, R = renamed)\n{note}\nFILES:\n{lst}\n\n'
            + (f'[diff truncated at {TRUNC} lines; the FILES list above is complete]\n' if trunc else '') + '\n'.join(diff[:TRUNC])), paths

def build_packets(out_dir=f'{HERE}/labelling/e3', key_path=f'{HERE}/out/e3_key.SEALED.json'):
    M = json.load(open(f'{CONF}/out/matched.json')); items = sample_packets(M)
    os.makedirs(f'{out_dir}/packet', exist_ok=True); key = {}
    by_repo = {}
    for _, repo, h in items: by_repo.setdefault(repo, []).append(h)
    for repo, hs in by_repo.items(): prefetch(rp(repo), hs)
    for j, (arm, repo, h) in enumerate(items, 1):
        pid = f'P{j:03d}'; txt, _ = packet_text(repo, h)
        open(f'{out_dir}/packet/{pid}.txt', 'w').write(txt)
        c = classify(commit_files(rp(repo), h))
        key[pid] = {'arm': arm, 'repo': repo, 'h': h, 'classifier_newtest': c['newtest'], 'classifier_via': c['via']}
    with open(f'{out_dir}/labels.csv', 'w') as f:
        f.write('id,label,note\n'); [f.write(f'{pid},,\n') for pid in key]
    kb = json.dumps(key, sort_keys=True).encode(); open(key_path, 'wb').write(kb)
    sha = hashlib.sha256(kb).hexdigest(); open(key_path + '.sha256', 'w').write(f'{sha}  {os.path.basename(key_path)}\n')
    print('packets', len(key), 'sec', sum(v['arm'] == 'sec' for v in key.values()), 'ctl', sum(v['arm'] == 'ctl' for v in key.values()),
          'key sha256', sha)       # never prints classifier output or agreement

# ---------------- classify (gated) ----------------
def classify_all(M, out=f'{HERE}/out/e3_classified.json', repos_dir=f'{CONF}/repos'):
    cases, ctl = primary(M); C = json.load(open(out)) if os.path.exists(out) else {}
    todo = {}
    for x in cases + [c for cc in ctl.values() for c in cc]:
        if x['y'] == 1 and x['h'] not in C: todo.setdefault(x['repo'], set()).add(x['h'])
    for repo, hs in sorted(todo.items()):                       # resumable: written after every repo
        r = rp(repo, repos_dir); prefetch(r, hs)
        for h in sorted(hs): C[h] = classify(commit_files(r, h))
        json.dump(C, open(out, 'w'))
    print('classified commits', len(C)); return C

# ---------------- score (pure core + gated wrapper) ----------------
def label_counts(key, labels):
    """labels: {pid: 0/1}; truth = label, prediction = classifier_newtest. Returns e3_gate args per arm."""
    g = {}
    for arm in ('sec', 'ctl'):
        ids = [i for i, v in key.items() if v['arm'] == arm and i in labels]
        pos = [i for i in ids if labels[i] == 1]; neg = [i for i in ids if labels[i] == 0]
        g[arm] = (sum(key[i]['classifier_newtest'] == labels[i] for i in ids), len(ids),
                  sum(key[i]['classifier_newtest'] == 0 for i in pos), len(pos), sum(key[i]['classifier_newtest'] == 1 for i in neg), len(neg))
    s, c = g['sec'], g['ctl']
    return g, (s[0], s[1], c[0], c[1], s[2], s[3], c[2], c[3], s[4], s[5], c[4], c[5])

def rows(M, cls, field='newtest'):
    """Rows (d_new, d, repo_id, newtest_case, mean newtest ctl, d_via_a): y=0 commits have NEWTEST 0 by construction."""
    cases, ctl = primary(M); repos = sorted({k['repo'] for k in cases}); rid = {r: i for i, r in enumerate(repos)}
    nt = lambda x: (cls[x['h']]['newtest'] if x['y'] == 1 else 0)
    na = lambda x: int(x['y'] == 1 and cls[x['h']]['via'] == 'a')
    R = []
    for k in cases:
        cc = ctl[k['case']]
        R.append((nt(k) - np.mean([nt(c) for c in cc]), k['y'] - np.mean([c['y'] for c in cc]), rid[k['repo']],
                  nt(k), np.mean([nt(c) for c in cc]), na(k) - np.mean([na(c) for c in cc])))
    return np.array(R, dtype=float).reshape(-1, 6)

def joint_boot(R, B=B, seed=SEED):
    """Same resampling as _lib/stats.bootstrap_ci (default_rng(seed), repo clusters) for D_new, D, D_other and share."""
    rng = np.random.default_rng(seed); cl = R[:, 2]; groups = [np.flatnonzero(cl == u) for u in np.unique(cl)]
    f = lambda X: (X[:, 0].mean(), X[:, 1].mean())
    dn, dd = f(R); draws = []
    for _ in range(B):
        X = R[np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))])]; a, b = f(X)
        draws.append((a, b, b - a, a / b if b != 0 else np.nan))
    D = np.array(draws); q = lambda j: [float(x) for x in np.nanpercentile(D[:, j], [2.5, 97.5])]
    pt = (dn, dd, dd - dn, dn / dd if dd != 0 else float('nan'))
    return {k: {'D': round(float(pt[j]), 4), 'lo': round(q(j)[0], 4), 'hi': round(q(j)[1], 4)}
            for j, k in enumerate(('D_new', 'D', 'D_other', 'share'))}

def fe_guard(M, cls, L):
    import gate0
    cases, ctl = primary(M)
    nt = lambda x: (cls[x['h']]['newtest'] if x['y'] == 1 else 0)
    cs = [{**k, 'y': nt(k)} for k in cases]; cc = [{**c, 'y': nt(c)} for v in ctl.values() for c in v]
    return gate0.boot_fe(gate0.fe_rows(cs, cc, L))

def score_core(M, cls, L, key, labels):
    g, args = label_counts(key, labels); gate_res = e3_gate(*args)
    R = rows(M, cls); J = joint_boot(R)
    import stats
    e, lo, hi = stats.bootstrap_ci(lambda X: float(X[:, 0].mean()), R, clusters=R[:, 2], B=B, seed=SEED)   # identical to J['D_new']
    fe = fe_guard(M, cls, L)
    dec = e3_decide(round(float(e), 4), round(float(lo), 4), round(float(hi), 4), gate_res.get('pass'), (fe['D'], fe['lo']))
    va = stats.bootstrap_ci(lambda X: float(X[:, 5].mean()), R, clusters=R[:, 2], B=B, seed=SEED)
    return {'label_gate': gate_res, 'label_counts': {a: dict(zip(('correct', 'n', 'fn', 'pos', 'fp', 'neg'), v)) for a, v in g.items()},
            'joint': J, 'fe_guard': fe, 'share_wording': share_wording(J['share']['D'], J['share']['lo'], J['share']['hi']),
            'descriptive': {'D_new_via_a_only (new test files)': {'D': round(float(va[0]), 4), 'lo': round(float(va[1]), 4), 'hi': round(float(va[2]), 4)},
                            'P_newtest_sec': round(float(R[:, 3].mean()), 4), 'P_newtest_ctl': round(float(R[:, 4].mean()), 4),
                            'n_cases': int(len(R)), 'n_repos': int(len(set(R[:, 2])))},
            'decision': dec}

def score():
    M = json.load(open(f'{CONF}/out/matched.json')); cls = json.load(open(f'{HERE}/out/e3_classified.json'))
    L = json.load(open(f'{CONF}/out/gate0_lines.json')); key = json.load(open(f'{HERE}/out/e3_key.SEALED.json'))
    import csv
    labels = {r['id']: int(r['label']) for r in csv.DictReader(open(f'{HERE}/labelling/e3/labels.csv')) if r['label'].strip() in ('0', '1')}
    res = score_core(M, cls, L, key, labels)
    json.dump(res, open(f'{HERE}/out/e3_results.json', 'w'), indent=1); print(json.dumps(res, indent=1)); print('FINAL CALL:', res['decision'])

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    for p in ('packets', 'classify', 'score'): g.add_argument('--' + p, action='store_true')
    a = ap.parse_args()
    if os.nice(0) < 19: os.nice(19 - os.nice(0))
    os.environ['OMP_NUM_THREADS'] = '1'; os.makedirs(f'{HERE}/logs', exist_ok=True)
    import e1
    if a.packets: e1.watchdog('e3_packets', f'{HERE}/logs'); build_packets()
    else:
        gate(); ph = 'e3_classify' if a.classify else 'e3_score'; e1.watchdog(ph, f'{HERE}/logs')
        classify_all(json.load(open(f'{CONF}/out/matched.json'))) if a.classify else score()
