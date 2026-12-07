"""E5 second blind labeller (PREREG b2b72564 + AMENDMENTS A1). Usage: python e5.py check|dryrun|draw|score
check: frame asserts only. dryrun: synthetic scorer test (no real labels). draw: packets + sealed key. score: real scoring."""
import csv, hashlib, json, os, random, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DEPTH = os.path.dirname(HERE); CONF = os.path.dirname(DEPTH)
sys.path.insert(0, DEPTH); sys.path.append('/workspace/lab/_lib')
import e3
from stats import wilson
E5_SEED = 20261125; N = 50; B = 2000
FRAME_SHA = '8e3114470d8bfb12bbba0a4e0c89efd25ba76ccf2dfd01edeb051e7e8d075704'; N_SEC, N_CTL = 1850, 4726
MATCHED_SHA = '33674d3ee50655e58dd0e95a3795d7c719d672e84f7bfc512c7ed9b5af584562'
E3KEY_SHA = 'f1541d680d0ff4d2ffd16af99cff95ecc308f7b85896827d6196fd965898c37b'
PKT = f'{HERE}/labelling/e5'; KEY = f'{HERE}/out/e5_key.SEALED.json'
sha = lambda b: hashlib.sha256(b).hexdigest()

def e3_hashes():
    b = open(f'{DEPTH}/out/e3_key.SEALED.json', 'rb').read(); assert sha(b) == E3KEY_SHA
    return {v['h'] for v in json.loads(b).values()}          # hashes only

def load_M():
    b = open(f'{CONF}/out/matched.json', 'rb').read(); assert sha(b) == MATCHED_SHA; return json.loads(b)

def frame(M):
    cases, ctl = e3.primary(M); ex = e3_hashes()
    sec = sorted({(k['repo'], k['h']) for k in cases if k['y'] == 1})
    con = sorted({(c['repo'], c['h']) for cc in ctl.values() for c in cc if c['y'] == 1} - set(sec))
    s2 = [x for x in sec if x[1] not in ex]; c2 = [x for x in con if x[1] not in ex]
    assert (len(s2), len(c2)) == (N_SEC, N_CTL), (len(s2), len(c2))
    assert sha(json.dumps({'sec': s2, 'ctl': c2}).encode()) == FRAME_SHA
    return s2, c2, ex

def sample(s2, c2):
    rng = random.Random(E5_SEED); a = rng.sample(s2, N); b = rng.sample(c2, N)
    items = [('sec',) + tuple(x) for x in a] + [('ctl',) + tuple(x) for x in b]; rng.shuffle(items); return items

def draw():
    M = load_M(); s2, c2, ex = frame(M); items = sample(s2, c2)
    assert not ({h for _, _, h in items} & ex), 'drawn hash in E3 key'
    assert len({h for _, _, h in items}) == 2 * N
    assert not os.path.exists(KEY), 'key exists: draw already done'
    os.makedirs(f'{PKT}/packet', exist_ok=True); os.makedirs(os.path.dirname(KEY), exist_ok=True)
    by = {}
    for _, r, h in items: by.setdefault(r, []).append(h)
    for r, hs in by.items(): e3.prefetch(e3.rp(r), hs)
    key = {}
    for j, (arm, r, h) in enumerate(items, 1):
        pid = f'P{j:03d}'; txt, _ = e3.packet_text(r, h); open(f'{PKT}/packet/{pid}.txt', 'w').write(txt)
        c = e3.classify(e3.commit_files(e3.rp(r), h))
        key[pid] = {'arm': arm, 'repo': r, 'h': h, 'classifier_newtest': c['newtest'], 'classifier_via': c['via']}
    kb = json.dumps(key, sort_keys=True).encode(); open(KEY, 'wb').write(kb)
    with open(f'{PKT}/labels.csv', 'w') as f: f.write('id,label,reason\n'); [f.write(f'{p},,\n') for p in key]
    print('packets', len(key), 'sec', sum(v['arm'] == 'sec' for v in key.values()), 'repos', len(by), 'key sha256', sha(kb))

# ---------------- scoring ----------------
def kappa(l, c):
    if len(l) == 0: return np.nan
    po = np.mean(l == c); pl, pc = l.mean(), c.mean(); pe = pl * pc + (1 - pl) * (1 - pc)
    return np.nan if pe >= 1 else (po - pe) / (1 - pe)

def d_terms(M, cls):
    """D_corr = ppv_s*a + u_s*b - ppv_c*A - u_c*Bc (linear in E3 rows; y=0 commits contribute 0)."""
    cases, ctl = e3.primary(M)
    f1 = lambda x: int(x['y'] == 1 and cls[x['h']]['newtest'] == 1); f0 = lambda x: int(x['y'] == 1 and cls[x['h']]['newtest'] == 0)
    a = np.mean([f1(k) for k in cases]); b = np.mean([f0(k) for k in cases])
    A = np.mean([np.mean([f1(c) for c in ctl[k['case']]]) for k in cases]); Bc = np.mean([np.mean([f0(c) for c in ctl[k['case']]]) for k in cases])
    return a, b, A, Bc, len(cases)

def arm_rates(arm, l, c):
    m1 = (arm == 'sec') & (c == 1); m0 = (arm == 'sec') & (c == 0); n1 = (arm == 'ctl') & (c == 1); n0 = (arm == 'ctl') & (c == 0)
    f = lambda m: l[m].mean() if m.any() else np.nan
    return f(m1), f(m0), f(n1), f(n0), (int(m1.sum()), int(m0.sum()), int(n1.sum()), int(n0.sum()))

def score_core(key, labels, terms, seed=E5_SEED, B=B):
    ids = [p for p in sorted(key) if labels.get(p) in (0, 1)]
    nU = {a: sum(1 for p in key if key[p]['arm'] == a and labels.get(p) not in (0, 1)) for a in ('sec', 'ctl')}
    l = np.array([labels[p] for p in ids]); c = np.array([key[p]['classifier_newtest'] for p in ids])
    arm = np.array([key[p]['arm'] for p in ids]); rep = np.array([key[p]['repo'] for p in ids])
    n_arm = {a: int((arm == a).sum()) for a in ('sec', 'ctl')}
    a_, b_, A_, B_, ncase = terms
    if min(n_arm.values()) == 0: return {'n_labelled': n_arm, 'n_U': nU, 'call': 'NOT_EVALUABLE'}
    def dcorr(idx):
        ps, us, pc, uc, _ = arm_rates(arm[idx], l[idx], c[idx]); return ps * a_ + us * b_ - pc * A_ - uc * B_
    rng = np.random.default_rng(seed); ur = np.unique(rep); grp = [np.flatnonzero(rep == u) for u in ur]
    K, D = [], []
    for _ in range(B):
        idx = np.concatenate([grp[i] for i in rng.integers(0, len(grp), len(grp))]); K.append(kappa(l[idx], c[idx])); D.append(dcorr(idx))
    K, D = np.array(K), np.array(D)
    kc = (kappa(l, c), *np.nanpercentile(K, [2.5, 97.5])); dc = (dcorr(np.arange(len(l))), *np.nanpercentile(D, [2.5, 97.5]))
    per = {}
    for a in ('sec', 'ctl'):
        m = arm == a; pos = m & (l == 1); neg = m & (l == 0)
        per[a] = {'n': int(m.sum()), 'acc': wilson(int((l[m] == c[m]).sum()), int(m.sum())),
                  'fn': wilson(int((c[pos] == 0).sum()), int(pos.sum())) if pos.any() else None,
                  'fp': wilson(int((c[neg] == 1).sum()), int(neg.sum())) if neg.any() else None,
                  'kappa': kappa(l[m], c[m]), 'n_pos': int(pos.sum()), 'n_neg': int(neg.sum())}
    fn_gap = (per['sec']['fn'][0] if per['sec']['fn'] else 0) - (per['ctl']['fn'][0] if per['ctl']['fn'] else 0)
    fp_gap = (per['sec']['fp'][0] if per['sec']['fp'] else 0) - (per['ctl']['fp'][0] if per['ctl']['fp'] else 0)
    ps, us, pc, uc, nn = arm_rates(arm, l, c)
    out = {'n_labelled': n_arm, 'n_U': nU, 'kappa': kc, 'pabak': 2 * np.mean(l == c) - 1, 'per_arm': per,
           'fn_gap': fn_gap, 'fp_gap': fp_gap,
           'ppv_npv': {'ppv_sec': ps, 'n_ppv_sec': nn[0], 'npv_sec': 1 - us, 'n_npv_sec': nn[1],
                       'ppv_ctl': pc, 'n_ppv_ctl': nn[2], 'npv_ctl': 1 - uc, 'n_npv_ctl': nn[3]},
           'D_corr': dc, 'D_terms': [a_, b_, A_, B_, ncase],
           'undefined_draws': {'kappa': int(np.isnan(K).sum()), 'D_corr': int(np.isnan(D).sum()), 'B': B},
           'disagreements': [p for p in ids if labels[p] != key[p]['classifier_newtest']]}
    out['call'] = decide(out); return out

def decide(o, breach=False):
    if breach or min(o['n_labelled'].values()) < 45: return 'NOT_EVALUABLE'
    k, klo, khi = o['kappa']; d, dlo, dhi = o['D_corr']
    if khi < 0.40 or dhi < 0.085: return 'KILL'
    if k >= 0.60 and klo >= 0.40 and dlo > 0 and abs(o['fn_gap']) <= 0.15 and abs(o['fp_gap']) <= 0.15: return 'GO'
    return 'PIVOT'

def dryrun():
    """Synthetic key/labels only; real E3 classifications for D terms (already public in E3 results)."""
    M = load_M(); s2, c2, ex = frame(M); items = sample(s2, c2)
    assert not ({h for _, _, h in items} & ex)
    cls = json.load(open(f'{DEPTH}/out/e3_classified.json')); terms = d_terms(M, cls)
    d_e3 = terms[0] - terms[2]
    print('D_new reproduced from terms (PPV=1,NPV=1):', round(d_e3, 4)); assert abs(d_e3 - 0.170) < 0.0015, d_e3
    rng = np.random.default_rng(1); res = {}
    for name, flip in (('perfect', 0.0), ('E3-like', 0.08), ('noisy', 0.35)):
        key = {f'S{j:03d}': {'arm': 'sec' if j <= 50 else 'ctl', 'repo': f'r{j % 37}', 'h': f'x{j}', 'classifier_newtest': int(rng.random() < 0.72)} for j in range(1, 101)}
        lab = {p: (1 - v['classifier_newtest'] if rng.random() < flip else v['classifier_newtest']) for p, v in key.items()}
        lab['S001'] = 'U'
        o = score_core(key, lab, terms, B=400); res[name] = (o['call'], round(o['kappa'][0], 3), [round(x, 3) for x in o['D_corr']], o['undefined_draws'])
        print(name, res[name])
    assert res['perfect'][0] == 'GO' and abs(res['perfect'][2][0] - d_e3) < 1e-3
    assert res['noisy'][0] in ('KILL', 'PIVOT')
    o = score_core(key, {p: 'U' for p in key}, terms, B=50); assert o['call'] == 'NOT_EVALUABLE'
    print('DRYRUN PASS')

def read_labels(path):
    L = {}
    for r in csv.DictReader(open(path)):
        v = (r['label'] or '').strip().upper(); L[r['id']] = int(v) if v in ('0', '1') else 'U'
    return L

def score():
    M = load_M(); frame(M); key = json.load(open(KEY)); cls = json.load(open(f'{DEPTH}/out/e3_classified.json'))
    o = score_core(key, read_labels(f'{PKT}/labels.csv'), d_terms(M, cls))
    json.dump(o, open(f'{HERE}/out/e5_results.json', 'w'), indent=1, default=float); print(o['call'], o['kappa'], o['D_corr'])

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check': M = load_M(); s, c, _ = frame(M); print('frame OK', len(s), len(c))
    else: {'dryrun': dryrun, 'draw': draw, 'score': score}[cmd]()
