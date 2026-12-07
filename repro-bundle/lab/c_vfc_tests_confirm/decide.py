"""Pre-registered decision rule for c_vfc_tests_confirm. Pure functions.
D = P(test touched | security fix) - mean P(test touched | matched issue-linked ordinary bug fix), same repo.
D > 0 means security fixes change test files in the same commit MORE often (the first study's reversed sign)."""
import math, sys, importlib.util
sys.path.insert(0, '/workspace/lab/_lib'); import stats  # noqa: E402
_spec = importlib.util.spec_from_file_location('decide_v1', '/workspace/lab/c_vfc_tests/decide.py')
_v1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_v1)   # first study's gate (frozen, hashed)

GO_LINE = 0.0           # directional confirmation: GO needs CI-lo > 0 (magnitude is reported with its CI, not thresholded)
KILL_CI_UPPER = 0.05    # KILL: CI-hi < 0.05 (an effect of 5 pp or more is excluded; first-study effects were 0.06-0.08) and CI-lo <= 0
GUARD_MIN_POINT = 0.015
GO_GUARDS = ('S1_author_3day_window', 'S3_leave_top5_repos', 'S4_repo_equal_weight')
LABEL_N = 60; LABEL_MIN_N = 54

def _bad(v): return v is None or (isinstance(v, float) and math.isnan(v))

def label_gate(correct_sec, n_sec, correct_ctl, n_ctl, fn_sec, pos_sec, fn_ctl, pos_ctl, fp_sec, neg_sec, fp_ctl, neg_ctl):
    """First study's gate unchanged (acc >= 0.90 per arm, |FN gap| <= 0.10, |FP gap| <= 0.10), with >= 54 labelled per arm."""
    if min(n_sec, n_ctl) < LABEL_MIN_N: return {'pass': False, 'reason': f'fewer than {LABEL_MIN_N} labelled commits in an arm'}
    return _v1.label_gate(correct_sec, n_sec, correct_ctl, n_ctl, fn_sec, pos_sec, fn_ctl, pos_ctl, fp_sec, neg_sec, fp_ctl, neg_ctl)

def corrected_D(p_sec_obs, p_ctl_obs, se_sec, sp_sec, se_ctl, sp_ctl):
    """Descriptive only: per-arm Rogan-Gladen corrected D (sign: sec - ctl)."""
    return -_v1.corrected_G(p_sec_obs, p_ctl_obs, se_sec, sp_sec, se_ctl, sp_ctl)

def decide(D, lo, hi, guards=None, gate_pass=None):
    """NOT_EVALUABLE: primary missing, or label gate failed / not run.
       GO   : CI-lo > 0, and every guard has point >= 0.015 and CI-lo > 0 (missing/failed guard: GO -> PIVOT).
       KILL : CI-hi < 0.05 and CI-lo <= 0 (guards never rescue or cause a KILL).
       PIVOT: otherwise."""
    if any(_bad(v) for v in (D, lo, hi)): return {'call': 'NOT_EVALUABLE', 'reason': 'primary missing'}
    if not lo <= D <= hi: raise ValueError('estimate outside CI')
    if gate_pass is not True: return {'call': 'NOT_EVALUABLE', 'reason': 'label gate failed or not run'}
    if lo > GO_LINE:
        guards = guards or {}
        miss = [g for g in GO_GUARDS if g not in guards or any(_bad(x) for x in guards[g])]
        if miss: return {'call': 'PIVOT', 'reason': f'GO blocked, guards missing {miss}'}
        bad = [g for g in GO_GUARDS if guards[g][0] < GUARD_MIN_POINT or guards[g][1] <= 0]
        if bad: return {'call': 'PIVOT', 'reason': f'GO downgraded by guards {bad}'}
        return {'call': 'GO', 'reason': f'D={D:.4f}, CI-lo {lo:.4f}>0, gate and guards pass'}
    if hi < KILL_CI_UPPER and lo <= 0:
        return {'call': 'KILL', 'reason': f'CI-hi {hi:.4f} < 0.05 and CI-lo {lo:.4f} <= 0'}
    return {'call': 'PIVOT', 'reason': f'D={D:.4f} CI [{lo:.4f},{hi:.4f}] meets neither line'}
