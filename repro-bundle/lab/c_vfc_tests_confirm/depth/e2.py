"""DEPTH E2 runner (AMENDMENTS A3, operational): implements DEPTH_PLAN.md E2 exactly; call from frozen decide_depth.e2_decide.
Confirmatory: cells = modal OSV ecosystem (out/eco_map.json, frozen), Other = NuGet + RubyGems + crates.io pooled.
E1: cells = MoreFixes repo_language family (C/C++, PHP, Java/Kotlin, Python, JS/TS, Go, Other). Separate Holm families.
Per-cell D and LOO pooled D: repo-cluster bootstrap, _lib/stats.bootstrap_ci, B=2000, seed 20261119 (as the primary)."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, '/workspace/lab/_lib')
import stats
from decide_depth import e2_decide, cochran_q, holm, _norm_sf, E2_MIN_CASES, E2_MIN_REPOS
SEED = 20261119
OTHER_ECO = {'NuGet', 'RubyGems', 'crates.io'}
LANGFAM = {'C': 'C/C++', 'C++': 'C/C++', 'PHP': 'PHP', 'Java': 'Java/Kotlin', 'Kotlin': 'Java/Kotlin', 'Python': 'Python',
           'JavaScript': 'JS/TS', 'TypeScript': 'JS/TS', 'Go': 'Go'}

def rows(M):
    g = {}
    for c in M['controls_issue']: g.setdefault(c['case'], []).append(c['y'])
    return [(k['repo'], k['y'] - float(np.mean(g[k['case']]))) for k in M['cases'] if g.get(k['case'])]

def est(R):
    reps = sorted({r for r, _ in R}); rid = {r: i for i, r in enumerate(reps)}
    A = np.array([(d, rid[r]) for r, d in R])
    e, lo, hi = stats.bootstrap_ci(lambda x: float(x[:, 0].mean()), A, clusters=A[:, 1], B=2000, seed=SEED)
    return {'D': round(float(e), 4), 'lo': round(float(lo), 4), 'hi': round(float(hi), 4), 'n_cases': len(R), 'n_repos': len(reps)}

def run(R, cell_of):
    cells = sorted({cell_of(r) for r, _ in R}); out = {'cells': {}, 'loo': {}}
    for c in cells: out['cells'][c] = est([x for x in R if cell_of(x[0]) == c])
    ev = [c for c, v in out['cells'].items() if v['n_cases'] >= E2_MIN_CASES and v['n_repos'] >= E2_MIN_REPOS]
    for c in ev: out['loo'][c] = est([x for x in R if cell_of(x[0]) != c])
    out['pooled'] = est(R); out['evaluable'] = ev
    out['fail_minimums'] = {c: {'n_cases': v['n_cases'], 'n_repos': v['n_repos']} for c, v in out['cells'].items() if c not in ev}
    dec = e2_decide({c: (v['D'], v['lo'], v['hi'], v['n_cases'], v['n_repos']) for c, v in out['cells'].items()},
                    {c: (v['D'], v['lo'], v['hi']) for c, v in out['loo'].items()})
    out['decision'] = dec
    p = {c: min(1.0, 2 * _norm_sf(abs(v['D']) / ((v['hi'] - v['lo']) / 3.92))) for c, v in out['cells'].items() if c in ev}
    out['raw_p'] = {c: round(x, 5) for c, x in p.items()}
    out['reversals_holm_sig'] = [c for c in ev if dec.get('holm_p', {}).get(c, 1) < 0.05 and out['cells'][c]['D'] < 0]
    return out

if __name__ == '__main__':
    if os.nice(0) < 19: os.nice(19 - os.nice(0))
    os.environ['OMP_NUM_THREADS'] = '1'
    import e1; e1.watchdog('e2', f'{HERE}/logs')
    emap = json.load(open(f'{HERE}/out/eco_map.json'))
    conf = run(rows(json.load(open(f'{HERE}/../out/matched.json'))), lambda r: 'Other' if emap[r] in OTHER_ECO else emap[r])
    lang = json.load(open(f'{HERE}/data/e1_frame.json'))['language']
    ext = run(rows(json.load(open(f'{HERE}/out/e1_matched.json'))), lambda r: LANGFAM.get(lang.get(r), 'Other'))
    res = {'confirmatory_by_ecosystem': conf, 'E1_by_language_family': ext}
    json.dump(res, open(f'{HERE}/out/e2_results.json', 'w'), indent=1); print(json.dumps(res, indent=1))
    print('FINAL CALL confirmatory:', conf['decision']['call'], '| E1:', ext['decision']['call'])
