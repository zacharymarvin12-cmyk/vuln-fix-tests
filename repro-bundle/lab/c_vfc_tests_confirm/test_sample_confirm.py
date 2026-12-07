"""Held-out disjointness and gating tests (outcome-blind; reads only sample files and OSV metadata)."""
import json, os, subprocess, sys; sys.path.insert(0, '/workspace/lab/c_vfc_tests_confirm')
from common_confirm import FIRST, HERE, FIRST_STUDY_EXCLUDE_POSITIONS, N_REPOS
from sample_confirm import prefix_overlap
S1 = json.load(open(f'{FIRST}/data/sample_order.json')); S2 = json.load(open(f'{HERE}/data/sample_order_confirm.json'))
H = json.load(open(f'{HERE}/data/heads.json'))['heads']
EXCL = S1['order'][:FIRST_STUDY_EXCLUDE_POSITIONS]

def test_exclusion_covers_first_study_attempts():
    # first study took the first 200 repos that cloned OK, in order; every surviving first-study clone is inside EXCL
    assert FIRST_STUDY_EXCLUDE_POSITIONS >= 200
    have = {d[:-4].replace('__', '/', 1) for d in os.listdir(f'{FIRST}/repos') if d.endswith('.git')}
    assert have and have <= set(EXCL)
def test_repo_disjoint():
    assert not set(S2['order']) & set(S1['order'][:FIRST_STUDY_EXCLUDE_POSITIONS])
    assert set(S2['order']) <= set(S1['order'][FIRST_STUDY_EXCLUDE_POSITIONS:])
def test_alias_disjoint():
    ex_heads = {H[r] for r in EXCL if H.get(r)}
    assert all(H.get(r) for r in S2['order']) and not {H[r] for r in S2['order']} & ex_heads
    assert len({H[r] for r in S2['order']}) == len(S2['order'])          # no duplicate repos (aliases) inside the new sample
def test_advisory_commit_disjoint():
    ex = [a for r in EXCL for a in S1['advisory_commits'][r]]
    assert not any(prefix_overlap(S2['advisory_commits'][r], ex) for r in S2['order'])
def test_enough_candidates(): assert len(S2['order']) >= N_REPOS + 50
def test_seed_and_frame(): assert S2['seed'] == 20261119 and S1['frame_size'] == 900
def test_prefix_overlap():
    assert prefix_overlap(['abc1234'], ['abc1234def567']) and prefix_overlap(['abc1234def567'], ['abc1234'])
    assert not prefix_overlap(['abc1234'], ['abd1234'])
def test_run_refuses_without_clearance():
    if os.path.exists(f'{HERE}/CRITIC_CLEARED'): return
    for ph in ('--clone', '--extract', '--score'):
        p = subprocess.run([sys.executable, f'{HERE}/run.py', ph], capture_output=True, text=True, timeout=60)
        assert p.returncode != 0 and 'REFUSED: CRITIC_CLEARED missing' in (p.stderr + p.stdout)
