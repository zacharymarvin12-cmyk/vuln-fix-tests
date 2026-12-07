"""E4 decision rule (pure; tested in test_e4_decide.py). Hashed in E4.sha256."""
import math
GUARD_MIN_POINT = 0.015
ATTENUATION_LINE = 0.0705          # 0.5 x confirmatory D 0.141 (reporting label only; never changes the call; applied to D_BG, A-E4-1)
C_POOLED = 0.41199580932425356     # A-E4-1: pooled cap_real among y=0 anchors, out/e4_gate0.json (sha256 ce09b246...3e2d)
D_CONFIRMATORY = 0.141             # ../../out/results.json primary_D_issue_linked.D
DILUTION_EXPECTED = D_CONFIRMATORY * (1 - C_POOLED)   # = 0.08290859; raw w7 expected with no catch-up beyond background
GUARDS = ('S1_union_3day_before', 'S3_leave_top5_repos', 'S4_repo_equal_weight', 'BG_author_background_adjusted')
def _bad(x): return x is None or (isinstance(x, float) and math.isnan(x))

def e4_decide(D, lo, hi, gate_pass, guards, D_bg=None):
    """D = D_E4 (window outcome), repo-cluster bootstrap CI. guards: {name: (point, ci_lo)} for every name in GUARDS.
       NOT_EVALUABLE: estimate/CI missing, or gate zero not passed.
       KILL : CI-lo <= 0.
       PIVOT: CI-lo > 0 but any registered guard missing or (point < 0.015 or CI-lo <= 0).
       GO   : CI-lo > 0 and every guard passes.
       'attenuated' = D_BG < 0.0705 (A-E4-1: on the BG magnitude estimate, not raw w7; None if D_BG missing; never changes the call)."""
    att = None if _bad(D_bg) else bool(D_bg < ATTENUATION_LINE)
    if any(_bad(v) for v in (D, lo, hi)): return {'call': 'NOT_EVALUABLE', 'reason': 'estimate missing', 'attenuated': att}
    if not lo <= D <= hi: raise ValueError('estimate outside CI')
    if gate_pass is not True: return {'call': 'NOT_EVALUABLE', 'reason': 'gate zero failed or not run', 'attenuated': att}
    if lo <= 0: return {'call': 'KILL', 'reason': f'D_E4 CI-lo {lo:.4f} <= 0', 'attenuated': att}
    failed = [g for g in GUARDS if g not in (guards or {}) or any(_bad(x) for x in guards[g])
              or guards[g][0] < GUARD_MIN_POINT or guards[g][1] <= 0]
    if failed: return {'call': 'PIVOT', 'reason': 'GO downgraded by guard(s): ' + ', '.join(failed), 'attenuated': att}
    return {'call': 'GO', 'reason': f'D_E4 {D:.4f} CI-lo {lo:.4f} > 0, all guards pass', 'attenuated': att}

def gate0_decide(coverage, excess_lo, min_coverage=0.98):
    """Gate zero (validity/feasibility): PASS iff anchor coverage >= 0.98 AND pooled excess capture (real 7-day window minus the
       same author's placebo window 30-37 days before) has repo-cluster CI-lo > 0."""
    if _bad(coverage) or _bad(excess_lo): return {'pass': False, 'reason': 'missing'}
    if coverage < min_coverage: return {'pass': False, 'reason': f'coverage {coverage:.4f} < {min_coverage}'}
    if excess_lo <= 0: return {'pass': False, 'reason': f'excess capture CI-lo {excess_lo:.4f} <= 0'}
    return {'pass': True, 'reason': f'coverage {coverage:.4f}, excess CI-lo {excess_lo:.4f} > 0'}
