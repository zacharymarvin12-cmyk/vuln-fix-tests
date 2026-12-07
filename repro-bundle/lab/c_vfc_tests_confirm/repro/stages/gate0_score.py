"""Stage GATE0 (exploratory leg): the frozen gate0.py pure functions, run in the same order as gate0.main(), on the CACHED
per-commit lines-changed table out/gate0_lines.json (computing it needed blob fetches; see `make full`). Uses the reproduced
repro/out/results.json for the primary-D consistency assert. gate0.gate_check() verifies GATE0.sha256."""
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
with Timer('gate0_score'):
    sys.path.insert(0, PROJ); import gate0 as G, numpy as np
    G.gate_check(); print('GATE0 hash gate OK')
    res = json.load(open(f'{OUT}/results.json'))
    assert res['decision']['call'] == 'GO'
    M = json.load(open(f'{PROJ}/out/matched.json')); cases, ctrls = M['cases'], M['controls_issue']
    L = json.load(open(f'{PROJ}/out/gate0_lines.json'))
    missing = [x['h'] for x in cases + ctrls if x['h'] not in L]; assert not missing, f'{len(missing)} commits missing from cache'
    P = G.primary_rows(cases, ctrls); Dp = float(P[:, 0].mean())
    assert abs(Dp - res['primary_D_issue_linked']['D']) < 1e-3, 'primary D mismatch vs results.json'
    S = G.size_matched_rows(cases, ctrls, L); size = G.boot_mean(S); fe = G.boot_fe(G.fe_rows(cases, ctrls, L))
    out = {'D_primary': round(Dp, 4), 'size_matched': size, 'fe_lpm': fe,
           'descriptive': {'size_matched_adjacent_bin': G.boot_mean(G.size_matched_rows(cases, ctrls, L, adjacent=True)),
                           'size_matched_repo_equal_avg': round(G.repo_avg(S), 4),
                           'cases_kept_size_matched': int(len(S)), 'cases_primary': int(len(P)),
                           'L_bin_counts_cases': np.bincount([G.lbin(L[k['h']]) for k in cases], minlength=9).tolist(),
                           'L_bin_counts_controls': np.bincount([G.lbin(L[c['h']]) for c in ctrls], minlength=9).tolist()},
           'decision': G.gate0_decide(Dp, size, fe)}
    print('GATE0 call:', out['decision']); print('wrote', dump(out, 'gate0_results.json'))
