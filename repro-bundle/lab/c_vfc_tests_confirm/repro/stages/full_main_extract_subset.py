"""OPTIONAL (make full): re-extract matched cases/controls from the LOCAL clones with the frozen run.extract() and e1.extract(),
offline (GIT_NO_LAZY_FETCH=1), and compare with the cached out/matched.json and depth/out/e1_matched.json repo by repo.
FULL_N = number of repos (first N in the frozen clone order; extraction is sequential and the cross-repo duplicate filter only
looks backwards, so the first N repos reproduce exactly). Default 15; FULL_N=all runs all 450 + 300 repos (~20 min on this box)."""
import os, sys, json, csv; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
import contextlib, io
N = os.environ.get('FULL_N', '15')
def strip(L, keep): return sorted((json.dumps(x, sort_keys=True) for x in L if x['repo'] in keep))
def compare(orig, new, keep):
    return {k: {'orig': len(strip(orig[k], keep)), 'repro': len(strip(new[k], keep)), 'identical': strip(orig[k], keep) == strip(new[k], keep)}
            for k in ('cases', 'controls_issue', 'controls_allfix')}
report = {}
with Timer(f'full_main_extract_N{N}'):
    sys.path.insert(0, PROJ); import run
    W = stage_dir('full_main'); cl = json.load(open(f'{PROJ}/data/cloned_repos.json')); sub = cl if N == 'all' else cl[:int(N)]
    json.dump(sub, open(f'{W}/cloned_subset.json', 'w'))
    with contextlib.redirect_stdout(io.StringIO()):
        run.extract(repos_dir=f'{PROJ}/repos', cloned_file=f'{W}/cloned_subset.json', out=f'{W}/out', lab=f'{W}/lab', timing=f'{W}/timing.csv')
    new = json.load(open(f'{W}/out/matched.json')); orig = json.load(open(f'{PROJ}/out/matched.json'))
    T = {r['item']: r for r in csv.DictReader(open(f'{PROJ}/logs/repo_timing_extract.csv'))}
    t_new = sum(float(r['wall_s']) for r in csv.DictReader(open(f'{W}/timing.csv')))
    t_orig = sum(float(T[r]['wall_s']) for r in sub); t_all = sum(float(r['wall_s']) for r in T.values())
    report['main'] = {'repos': len(sub), 'compare': compare(orig, new, set(sub)), 'wall_s_subset_repro': round(t_new, 1),
                      'wall_s_subset_original': round(t_orig, 1), 'wall_s_all_original': round(t_all, 1),
                      'est_wall_s_all_this_box': round(t_all * t_new / t_orig, 0) if t_orig else None}
    print('main', json.dumps(report['main']))
with Timer(f'full_e1_extract_N{N}'):
    sys.path.insert(0, DEPTH); import e1
    W = stage_dir('full_e1'); cl = json.load(open(f'{DEPTH}/data/e1_cloned.json')); sub = cl if N == 'all' else cl[:int(N)]
    json.dump(sub, open(f'{W}/cloned_subset.json', 'w'))
    orig_timer = e1.R0.Timer; e1.R0.Timer = lambda path: orig_timer(f'{W}/timing.csv')        # keep depth/logs untouched
    with contextlib.redirect_stdout(io.StringIO()): e1.extract(cloned_file=f'{W}/cloned_subset.json', out=W)
    e1.R0.Timer = orig_timer
    new = json.load(open(f'{W}/e1_matched.json')); orig = json.load(open(f'{DEPTH}/out/e1_matched.json'))
    T = {r['item']: r for r in csv.DictReader(open(f'{DEPTH}/logs/repo_timing_e1_extract.csv'))}
    t_new = sum(float(r['wall_s']) for r in csv.DictReader(open(f'{W}/timing.csv')))
    t_orig = sum(float(T[r]['wall_s']) for r in sub if r in T); t_all = sum(float(r['wall_s']) for r in T.values())
    report['e1'] = {'repos': len(sub), 'compare': compare(orig, new, set(sub)), 'wall_s_subset_repro': round(t_new, 1),
                    'wall_s_subset_original': round(t_orig, 1), 'wall_s_all_original': round(t_all, 1),
                    'est_wall_s_all_this_box': round(t_all * t_new / t_orig, 0) if t_orig else None}
    print('e1', json.dumps(report['e1']))
dump(report, f'full_extract_N{N}.json')
