"""Recompute E5 supplements (adjudication, blinding, blinding sensitivity) from hashed inputs only.
Engineer, 2026-11-26, per CRITIC_E5_HOLD_LIFT.md (b4d1fbbb) C4. Definitions: PREREG §6 and A1.2; E5_RESULTS.md
(Adjudication; Blinding check). Reuses e5.py (b115f1d4) functions. Writes ONLY to recompute_20261126/ and never
uses the old names out/e5_adjudication.json or out/e5_blinding.json.
Inputs (all in E5.sha256): out/e5_key.SEALED.json, labelling/e5/labels.csv, labelling/e5/guesses.csv,
out/adj_map.SEALED.json, labelling/e5_adj/labels.csv; D terms come from e5.d_terms (same as e5.py score)."""
import csv, hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import e5
from e5 import wilson
OUT = f'{HERE}/recompute_20261126'
REG = {l.split()[1]: l.split()[0] for l in open(f'{HERE}/E5.sha256') if l.strip() and not l.startswith('#')}
def load(rel):
    b = open(f'{HERE}/{rel}', 'rb').read(); assert hashlib.sha256(b).hexdigest() == REG[rel], rel; return b
key = json.loads(load('out/e5_key.SEALED.json')); load('labelling/e5/labels.csv'); load('labelling/e5/guesses.csv')
amap = json.loads(load('out/adj_map.SEALED.json')); load('labelling/e5_adj/labels.csv')
L = e5.read_labels(f'{HERE}/labelling/e5/labels.csv'); AL = e5.read_labels(f'{HERE}/labelling/e5_adj/labels.csv')
G = {r['id']: (r['group'].strip().upper(), int(r['confidence'])) for r in csv.DictReader(open(f'{HERE}/labelling/e5/guesses.csv'))}
clf = lambda p: key[p]['classifier_newtest']
# ---- adjudication: disagreements = labelled packets where labeller != classifier (same rule as e5.score_core)
dis = sorted(p for p in key if L.get(p) in (0, 1) and L[p] != clf(p))
inv = {p: a for a, p in amap.items()}; assert len(inv) == len(amap) == 18
dis_detail = {p: {'A': inv[p], 'adj': AL[inv[p]], 'lab': L[p], 'clf': clf(p), 'arm': key[p]['arm']} for p in dis}
ctrl = sorted(p for p in inv if p not in dis)
k_lab = sum(d['adj'] == d['lab'] for d in dis_detail.values()); k_clf = sum(d['adj'] == d['clf'] for d in dis_detail.values())
k_ctrl = sum(AL[inv[p]] == L[p] for p in ctrl)
adj = {'disagreements_n': len(dis), 'all_disagreements_in_adj_set': all(p in inv for p in dis), 'agreement_controls_n': len(ctrl),
       'k_lab': k_lab, 'sides_with_labeller': wilson(k_lab, len(dis)), 'k_clf': k_clf, 'sides_with_classifier': wilson(k_clf, len(dis)),
       'clf_side_ids': sorted(p for p, d in dis_detail.items() if d['adj'] == d['clf']),
       'k_ctrl': k_ctrl, 'controls_match_labeller': wilson(k_ctrl, len(ctrl)), 'adj_U': sorted(a for a in amap if AL.get(a) not in (0, 1)),
       'dis_detail': dis_detail}
# ---- blinding: correct guess = S for sec, O for ctl; per arm over all 100 packets (PREREG §6)
corr = {p: G[p][0] == {'sec': 'S', 'ctl': 'O'}[key[p]['arm']] for p in key}
guess = {a: {'k': sum(corr[p] for p in key if key[p]['arm'] == a), 'n': sum(key[p]['arm'] == a for p in key)} for a in ('sec', 'ctl')}
for a in guess: guess[a]['correct'] = wilson(guess[a]['k'], guess[a]['n'])
cc = sorted(p for p in key if corr[p] and G[p][1] == 3)       # confident (conf 3) and correct
# sensitivity: re-run kappa and D_corr (e5.score_core, same seed and B) without the confident-correct packets
M = e5.load_M(); e5.frame(M); cls = json.load(open(f'{e5.DEPTH}/out/e3_classified.json')); terms = e5.d_terms(M, cls)
L2 = {p: ('U' if p in cc else v) for p, v in L.items()}
s = e5.score_core(key, L2, terms)
blind = {'guess': guess, 'total_correct': sum(corr.values()), 'confidence_counts': {str(c): sum(G[p][1] == c for p in key) for c in (1, 2, 3)},
         'confident_correct_n': len(cc), 'confident_correct_ids': cc,
         'sensitivity': {'excluded_n': len(cc), 'n_labelled_remaining': s['n_labelled'], 'kappa': s.get('kappa'), 'D_corr': s.get('D_corr'),
                         'undefined_draws': s.get('undefined_draws'), 'call_if_primary': s['call']},
         'errors_all_classifier_misses': all(d['lab'] == 1 and d['clf'] == 0 for d in dis_detail.values())}
os.makedirs(OUT, exist_ok=True)
for name, obj in (('e5_adjudication.RECOMPUTED_20261126.json', adj), ('e5_blinding.RECOMPUTED_20261126.json', blind)):
    with open(f'{OUT}/{name}', 'x') as f: json.dump(obj, f, indent=1, default=float)
print(json.dumps({k: adj[k] for k in ('disagreements_n', 'k_lab', 'sides_with_labeller', 'k_clf', 'clf_side_ids', 'k_ctrl', 'controls_match_labeller', 'agreement_controls_n', 'adj_U')}, default=float))
print(json.dumps({k: blind[k] for k in ('guess', 'total_correct', 'confident_correct_n', 'sensitivity')}, default=float))
