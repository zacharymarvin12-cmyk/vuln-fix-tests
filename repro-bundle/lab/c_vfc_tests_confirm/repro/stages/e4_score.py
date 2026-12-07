"""Stage E4 (follow-up window): the frozen depth/E4_followup_window/e4.py functions run exactly as `e4.py --main` does
(anchors -> extract -> gate0 -> main_analysis), plus the post-hoc S3 of posthoc_s3_conf_top5.py (same frozen e4 functions),
but writing e4_gate0.json, e4_results.json and posthoc_s3_conf_top5.json to $VFC_OUT instead of depth/E4_followup_window/out/.
Hash gate: the frozen e4.verify() is run with ONE in-memory path substitution (its E4.sha256 lists /workspace/lab/_lib/stats.py
as text, which the import shim cannot relocate); each substitution must match exactly once. No frozen file is written.
Input: out/matched.json (cached extract, as for main_score) + per-anchor git-log flags of the 15,541 anchors.
  FULL mode (repos/ present): flags are extracted from repos/ with the frozen e4.extract() (offline git log, ~12 min, one core)
    and compared with the cached copy; the fresh flags go to <out>/work/e4/e4_flags.json.
  CACHED mode (default, no clones): flags are read from repro/cached/e4_flags.json, i.e. the output of e4.extract() on the
    450 clones (8.8 GB, not shipped), built 23 Nov 2026 by this stage in FULL mode. Everything after extract() is recomputed."""
import os, sys, json, time, inspect, resource; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
E4D = f'{DEPTH}/E4_followup_window'; CACHE = f'{REPRO}/cached/e4_flags.json'
sys.path.insert(0, E4D); sys.path.insert(1, PROJ); import e4

def frozen_verify():
    src = inspect.getsource(e4.verify)
    subs = [("q = f if f.startswith('/') else os.path.join(HERE, f)", "q = f.replace('/workspace/lab', _LAB, 1) if f.startswith('/') else os.path.join(HERE, f)"),
            ("listed = {l.split(None, 1)[1].strip() for l in open(p)}", "listed = {l.split(None, 1)[1].strip().replace('/workspace/lab', _LAB, 1) for l in open(p)}")]
    for a, b in subs:
        assert src.count(a) == 1, f'patch must match exactly once: {a!r} x{src.count(a)}'
        src = src.replace(a, b)
    ns = dict(vars(e4)); ns['_LAB'] = LAB; exec(compile(src, e4.__file__ + ' (verify, relocated)', 'exec'), ns); ns['verify']()
    if not os.path.exists(f'{E4D}/CRITIC_CLEARED_E4'): sys.exit('REFUSED: CRITIC_CLEARED_E4 missing')

def flags_to_json(F, missing):
    return {'missing': missing, 'n': len(F), 'flags': [[c, h, F[(c, h)]] for (c, h) in sorted(F)]}

def mem():
    r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20
    a = next(int(l.split()[1]) for l in open('/proc/meminfo') if l.startswith('MemAvailable:')) / 2**20
    return {'peak_rss_gb': round(r, 3), 'min_avail_gb': round(a, 3)}   # machine fields (frozen run used watchdog.py samples)

with Timer('e4_score'):
    frozen_verify(); print('E4 hash gate OK (E4.sha256, 11 files; CRITIC_CLEARED_E4 present)')
    W = stage_dir('e4'); t0 = time.time()
    cases, ci = e4.anchors()
    if CLONES:
        F, missing = e4.extract(cases, ci)
        fj = flags_to_json(F, missing); json.dump(fj, open(f'{W}/e4_flags.json', 'w'), separators=(',', ':'))
        if os.path.exists(CACHE):
            same = json.load(open(CACHE)) == json.loads(json.dumps(fj))
            print('E4 flags extracted from repos/:', 'identical to cached repro/cached/e4_flags.json' if same else 'DIFFERENT from cached e4_flags.json')
            if not same: sys.exit('E4 flags differ from the cached extract')
        else: print('E4 flags extracted from repos/; wrote', f'{W}/e4_flags.json', '(no cached copy to compare)')
    else:
        fj = json.load(open(CACHE)); F = {(c, h): f for c, h, f in fj['flags']}; missing = fj['missing']
        print(f'E4 flags: CACHED extract repro/cached/e4_flags.json ({len(F)} anchors; git-log flags need repos/); gate0/estimates/decision recomputed')
    g0 = e4.gate0(cases, ci, F); g0.update(missing_anchors=missing, wall_s=round(time.time() - t0), mem=mem())
    print('wrote', dump(g0, 'e4_gate0.json'))
    res = e4.main_analysis(cases, ci, F, g0['gate']['pass']); res['gate0'] = g0
    print('E4 call:', res['decision']['call']); print('wrote', dump(res, 'e4_results.json'))
    # POST-HOC S3 (not registered): as posthoc_s3_conf_top5.py, top-5 from the reproduced results.json (main_score)
    t1 = time.time(); top5 = json.load(open(f'{OUT}/results.json'))['top5_repos_by_cases']
    r = e4.estimate(cases, ci, F, 'w7', drop=set(top5))[0]
    ph = dict(label='POST-HOC S3 with confirmatory top-5', top5=top5, est=r, guard_pass=bool(r['D'] >= 0.015 and r['lo'] > 0), wall_s=round(time.time() - t1), mem=mem())
    print('wrote', dump(ph, 'posthoc_s3_conf_top5.json'))
