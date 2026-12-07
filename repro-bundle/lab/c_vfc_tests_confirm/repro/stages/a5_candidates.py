"""Scripted re-derivation of the A5 '82 inline-only candidates' (RESULTS.md §4) from the LOCAL clones, offline, read-only.
Uses the frozen a5.py functions (added_rs_test_lines, rs_diff, select_inline) on the same arm-blind pool as a5.build()
(cases + issue + all-fix controls deduplicated by repo+hash, yp == 0), but writes NOTHING outside repro/out/ (a5.build() itself
is not called: it would rewrite labelling/a5_packet and the sealed key). Any failed `git diff` (e.g. a missing blob with
GIT_NO_LAZY_FETCH=1) is counted, so an undercount cannot pass silently. The selected 30 are compared with the sealed A5 key."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__)); from _common import PROJ, Timer, dump, check_venv
sys.path.insert(0, PROJ); import a5
check_venv()
fails = []
_git = a5.git
def git_checked(repo, *a, **k):
    p = _git(repo, *a, **k)
    if a and a[0] == 'diff' and p.returncode != 0: fails.append((repo, a[-3] if len(a) > 3 else '', p.stderr.strip()[:120]))
    return p
a5.git = git_checked
if __name__ == '__main__':
    with Timer('a5_candidates'):
        M = json.load(open(f'{PROJ}/out/matched.json'))
        info = {}
        for x in M['cases']: info[(x['repo'], x['h'])] = ('sec', x['y'], x['yp'])
        for x in M['controls_issue'] + M['controls_allfix']: info.setdefault((x['repo'], x['h']), ('ctl', x['y'], x['yp']))
        pool = [k for k, v in info.items() if v[2] == 0]
        cand, sel = a5.select_inline(pool, lambda r, h: a5.added_rs_test_lines(a5.rs_diff(a5.rp(r), h)) > 0)
        key = json.load(open(f'{PROJ}/out/a5_key.SEALED.json'))
        key_inline = sorted((v['repo'], v['h']) for v in key.values() if v['subset'] == 'inline_only')
        log = json.load(open(f'{PROJ}/logs/a5_build.json'))
        res = {'pool_yp0_commits_scanned': len(pool), 'inline_only_candidates_total': len(cand), 'inline_only_selected': len(sel),
               'git_diff_failures': len(fails), 'git_diff_failure_examples': fails[:5],
               'selection_equals_sealed_key_inline_only': sorted(map(tuple, sel)) == key_inline,
               'cached_log_logs/a5_build.json': {k: log[k] for k in ('pool_yp0_commits_scanned', 'inline_only_candidates_total', 'inline_only_selected')},
               'candidates': [list(c) for c in cand]}
        dump(res, 'a5_candidates.json')
        print({k: v for k, v in res.items() if k != 'candidates'})
