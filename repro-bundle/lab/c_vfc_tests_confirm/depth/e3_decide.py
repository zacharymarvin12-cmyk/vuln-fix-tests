"""E3 decision rule (E3-a, Critic REVIEW_PLAN.md). Pure; tested in test_e3_decide.py. Supersedes decide_depth.e3_decide for E3
(decide_depth.py stays frozen for E1/E2). To be hashed in E3.sha256 after Critic's E3 code check."""
import math
GUARD_MIN_POINT = 0.015
SHARE_LINE = 0.5
def _bad(x): return x is None or (isinstance(x, float) and math.isnan(x))

def e3_decide(Dnew, lo_new, hi_new, gate_pass, fe_guard=None):
    """Dnew = P(NEWTEST|sec) - P(NEWTEST|ctl), repo-cluster bootstrap CI.
       NOT_EVALUABLE: Dnew/CI missing, or classifier gate failed / not run.
       KILL : Dnew CI-lo <= 0.
       GO   : Dnew CI-lo > 0 and the FE-LPM guard (repo + lines-bin + file-bin FE; (point, CI-lo)) has point >= 0.015 and CI-lo > 0.
       PIVOT: Dnew CI-lo > 0 but the FE guard is missing or fails. The share never enters the call."""
    if any(_bad(v) for v in (Dnew, lo_new, hi_new)): return {'call': 'NOT_EVALUABLE', 'reason': 'estimate missing'}
    if not lo_new <= Dnew <= hi_new: raise ValueError('estimate outside CI')
    if gate_pass is not True: return {'call': 'NOT_EVALUABLE', 'reason': 'classifier gate failed or not run'}
    if lo_new <= 0: return {'call': 'KILL', 'reason': f'Dnew CI-lo {lo_new:.4f} <= 0'}
    if fe_guard is None or any(_bad(x) for x in fe_guard): return {'call': 'PIVOT', 'reason': 'GO blocked, FE guard missing'}
    if fe_guard[0] < GUARD_MIN_POINT or fe_guard[1] <= 0: return {'call': 'PIVOT', 'reason': 'GO downgraded by FE guard'}
    return {'call': 'GO', 'reason': f'Dnew {Dnew:.4f} CI-lo {lo_new:.4f} > 0, FE guard passes'}

def share_wording(share, lo, hi):
    """Reporting rule for share = Dnew / D: 'mainly new tests' only if CI-lo >= 0.5; 'not mainly new tests' only if CI-hi < 0.5;
       otherwise 'share unresolved (point x, CI [lo, hi])'."""
    if any(_bad(v) for v in (share, lo, hi)): return 'share not estimable'
    if lo >= SHARE_LINE: return f'mainly new tests (share {share:.2f}, 95% CI {lo:.2f}-{hi:.2f})'
    if hi < SHARE_LINE: return f'not mainly new tests (share {share:.2f}, 95% CI {lo:.2f}-{hi:.2f})'
    return f'share unresolved (point {share:.2f}, 95% CI {lo:.2f}-{hi:.2f})'
