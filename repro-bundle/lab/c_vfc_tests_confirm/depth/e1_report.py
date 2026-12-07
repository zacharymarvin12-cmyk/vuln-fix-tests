"""E1 reporting-only amendments E1-a/b/c (AMENDMENTS.md). Never changes the call: it reads out/e1_results.json (call from the
frozen decide_depth.e1_decide) and adds (a) the KILL subtype + its safe line, (b) an outcome-blind HEAD-tree check (does rule v2
find >= 1 test path in each cloned repo's HEAD tree; tree-only `git ls-tree`, no blobs, no commit outcomes), split C/C++ vs other,
(c) S5's realized n and SE. Writes out/e1_report.json.
  python3 e1_report.py --headtree   (outcome-blind; may run any time after --clone)
  python3 e1_report.py --report     (after --score; also runs --headtree if missing)"""
import argparse, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from common_confirm import is_test_path2
CFAM = {'C', 'C++'}
LINE = 0.0705

def outcome_type(dec, D, lo, hi):
    c = dec['call']
    if c != 'KILL': return c
    return 'KILL-null' if lo <= 0 else 'KILL-attenuated'

def safe_line(kind, prim, n_repos, failed_guards=()):
    pts = lambda x: f'{100 * x:.0f}'
    base = (f"In {n_repos} open-source repos outside the original study's sample, CVE-fix commits listed in MoreFixes")
    tail = ' This describes commit practice, not test quality or cause.'
    rates = f"({pts(prim['p_sec'])}% vs {pts(prim['p_ctl'])}%; 95% CI {pts(prim['lo'])} to {pts(prim['hi'])} points)"
    if kind in ('GO', 'PIVOT'):
        s = (f"{base} changed test files in the same commit about {pts(prim['D'])} points more often than comparable issue- or "
             f"PR-referencing fix commits in the same repos {rates}.")
        if kind == 'PIVOT': s += f" The gap is fragile: robustness check(s) {', '.join(failed_guards) or '(missing)'} failed."
        return s + tail
    if kind == 'KILL-attenuated':
        return (f"{base} changed test files in the same commit more often than comparable issue- or PR-referencing fix commits in "
                f"the same repos, by about {pts(prim['D'])} points {rates}, but the gap is under half the original 14 points, "
                f"so the original size did not replicate (the direction did).{tail}")
    if kind == 'KILL-null':
        return (f"{base} did not change test files detectably more often than comparable issue- or PR-referencing fix commits "
                f"in the same repos {rates}; the original gap did not replicate externally.{tail}")
    return 'NOT_EVALUABLE: no safe line.'

def has_test_path(paths): return any(is_test_path2(p) for p in paths)

def headtree(repos_dir, cloned, lang, git=lambda rp: subprocess.run(['git', '-C', rp, 'ls-tree', '-r', '--name-only', 'HEAD'],
                                                                  capture_output=True, text=True, errors='replace')):
    per = {}
    for r in cloned:
        p = git(f'{repos_dir}/{r.replace("/", "__")}.git')
        per[r] = {'ok': p.returncode == 0, 'has_test_path': has_test_path(p.stdout.split('\n')) if p.returncode == 0 else None,
                  'cfam': lang.get(r) in CFAM}
    split = {}
    for g, name in ((True, 'C_Cpp'), (False, 'other')):
        v = [x for x in per.values() if x['cfam'] == g and x['ok']]
        k = sum(x['has_test_path'] for x in v); split[name] = {'repos': len(v), 'with_test_path': k, 'share': round(k / len(v), 4) if v else None}
    return {'split': split, 'per_repo': per, 'ls_tree_failures': sum(not x['ok'] for x in per.values())}

def s5_info(res):
    s = res['guards']['S5']
    return {'n_cases': s.get('n_cases'), 'n_repos': s.get('n_repos'), 'D': s['D'], 'lo': s['lo'], 'hi': s['hi'],
            'SE': round((s['hi'] - s['lo']) / 3.92, 4) if s.get('n_cases') else None,
            'share_of_primary_cases': round(s['n_cases'] / res['primary_D_issue_linked']['n_cases'], 4) if s.get('n_cases') else None}

def report(res, ht):
    prim = res['primary_D_issue_linked']; dec = res['decision']
    kind = outcome_type(dec, prim['D'], prim['lo'], prim['hi'])
    failed = [g for g, v in res['guards'].items() if not (v['D'] >= 0.015 and v['lo'] > 0)]
    return {'call': dec['call'], 'outcome_type': kind, 'safe_line': safe_line(kind, prim, prim['n_repos'], failed),
            'E1b_headtree': ht['split'], 'E1b_ls_tree_failures': ht['ls_tree_failures'], 'E1c_S5': s5_info(res),
            'note': 'reporting only (AMENDMENTS E1-a/b/c); the call is decide_depth.e1_decide unchanged'}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--headtree', action='store_true'); g.add_argument('--report', action='store_true'); a = ap.parse_args()
    F = json.load(open(f'{HERE}/data/e1_frame.json')); cl = json.load(open(f'{HERE}/data/e1_cloned.json'))
    htp = f'{HERE}/out/e1_headtree.json'
    if a.headtree or not os.path.exists(htp):
        ht = headtree(f'{HERE}/repos', cl, F['language']); json.dump(ht, open(htp, 'w'), indent=1); print(json.dumps(ht['split']))
    if a.report:
        out = report(json.load(open(f'{HERE}/out/e1_results.json')), json.load(open(htp)))
        json.dump(out, open(f'{HERE}/out/e1_report.json', 'w'), indent=1); print(json.dumps(out, indent=1))
