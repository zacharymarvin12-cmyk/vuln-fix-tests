"""Outcome-blind held-out sample (OSV advisory metadata + `git ls-remote HEAD` only; no commit contents, no clones).
Frame = the first study's 900-repo frame (same OSV export, data-vintage held fixed: ../c_vfc_tests/data/osv_*.zip).
EXCLUDED = positions 0..FIRST_STUDY_EXCLUDE_POSITIONS-1 of the first study's order (a superset of every repo it attempted).
A remaining repo is also dropped if (a) any of its OSV advisory commit prefixes prefix-matches one of an excluded repo
(forks/renames sharing fixes), or (b) its ls-remote HEAD sha equals an excluded repo's HEAD (redirect alias / mirror), or
(c) ls-remote failed (cannot alias-check). Duplicate HEADs within the remainder keep the first in sorted order.
Writes data/sample_order_confirm.json (seeded permutation, SEED 20261119) and data/heads.json."""
import json, subprocess, sys, os, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/workspace/lab/c_vfc_tests_confirm')
from common_confirm import FIRST, SEED, FIRST_STUDY_EXCLUDE_POSITIONS, HERE
import random

def prefix_overlap(a, b):
    """True if any hash prefix in a is a prefix of one in b or vice versa."""
    for x in a:
        for y in b:
            if x.startswith(y) or y.startswith(x): return True
    return False

def head(r):
    try:
        p = subprocess.run(['git', 'ls-remote', f'https://github.com/{r}.git', 'HEAD'], capture_output=True, text=True, timeout=60,
                           env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
        return r, (p.stdout.split() or [None])[0] if p.returncode == 0 else None
    except subprocess.TimeoutExpired:
        return r, None

def build():
    S1 = json.load(open(f'{FIRST}/data/sample_order.json')); order = S1['order']; adv = S1['advisory_commits']
    excl = order[:FIRST_STUDY_EXCLUDE_POSITIONS]; rest = sorted(order[FIRST_STUDY_EXCLUDE_POSITIONS:])
    ex_adv = [a for r in excl for a in adv[r]]
    drop = {}
    for r in rest:
        if prefix_overlap(adv[r], ex_adv): drop[r] = 'shares_advisory_commit_with_first_study'
    if os.path.exists(f'{HERE}/data/heads.json'): H = json.load(open(f'{HERE}/data/heads.json'))['heads']
    else:
        with ThreadPoolExecutor(8) as ex: H = dict(ex.map(head, order))
        json.dump({'when_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'heads': H}, open(f'{HERE}/data/heads.json', 'w'), indent=0)
    ex_heads = {H[r] for r in excl if H.get(r)}; seen = {}
    for r in rest:
        if r in drop: continue
        h = H.get(r)
        if h is None: drop[r] = 'ls_remote_failed'
        elif h in ex_heads: drop[r] = 'head_equals_first_study_repo'
        elif h in seen: drop[r] = f'head_duplicate_of:{seen[h]}'
        else: seen[h] = r
    cand = [r for r in rest if r not in drop]
    new = cand[:]; random.Random(SEED).shuffle(new)
    assert not set(new) & set(excl)
    assert not any(prefix_overlap(adv[r], ex_adv) for r in new)
    assert not {H[r] for r in new} & ex_heads
    json.dump({'seed': SEED, 'first_study_positions_excluded': FIRST_STUDY_EXCLUDE_POSITIONS, 'n_excluded': len(excl),
               'n_remainder': len(rest), 'dropped': drop, 'order': new,
               'advisory_commits': {r: adv[r] for r in new}, 'advisory_types': {r: S1['advisory_types'][r] for r in new}},
              open(f'{HERE}/data/sample_order_confirm.json', 'w'))
    from collections import Counter
    print('excluded', len(excl), 'remainder', len(rest), 'dropped', dict(Counter(v.split(':')[0] for v in drop.values())),
          'candidates', len(new), 'first5', new[:5])

if __name__ == '__main__': build()
