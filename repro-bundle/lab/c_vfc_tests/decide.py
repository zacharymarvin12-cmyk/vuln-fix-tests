"""Pre-registered decision rule for c_vfc_tests. Pure functions. G = P(test touched | matched ordinary bug fix)
- P(test touched | security fix), same repo; G > 0 means security fixes ship tests less often.
Uses _lib/stats: wilson() for the labelling gate, decide() for the KILL leg."""
import math, sys
sys.path.insert(0, '/workspace/lab/_lib'); import stats  # noqa: E402
GO_LINE = 0.10; KILL_CI_UPPER = 0.10
GUARD_MIN_POINT = 0.05
GO_GUARDS = ('S1_author_3day_window', 'S2_issue_linked_controls', 'S3_leave_top5_repos', 'S4_repo_equal_weight')
LABEL_MIN_ACC = 0.90; LABEL_MAX_FN_GAP = 0.10; LABEL_MAX_FP_GAP = 0.10; LABEL_N = 50   # A1 fix 3: FP gap

def _bad(v): return v is None or (isinstance(v, float) and math.isnan(v))

def label_gate(correct_sec, n_sec, correct_ctl, n_ctl, fn_sec, pos_sec, fn_ctl, pos_ctl,
               fp_sec=None, neg_sec=None, fp_ctl=None, neg_ctl=None):
    """Rule-vs-blind-label gate. Pass iff n >= 45 labelled per arm, accuracy >= 0.90 in EACH arm,
    |FN rate(sec) - FN rate(ctl)| <= 0.10 (FN: rule 0 / label 1, over label-1 items), and (A1)
    |FP rate(sec) - FP rate(ctl)| <= 0.10 (FP: rule 1 / label 0, over label-0 items). FP counts are required."""
    if min(n_sec, n_ctl) < 45: return {'pass': False, 'reason': 'fewer than 45 labelled commits in an arm'}
    if None in (fp_sec, neg_sec, fp_ctl, neg_ctl): return {'pass': False, 'reason': 'FP counts missing'}
    a_s, a_c = correct_sec / n_sec, correct_ctl / n_ctl
    f_s = fn_sec / pos_sec if pos_sec else 0.0; f_c = fn_ctl / pos_ctl if pos_ctl else 0.0
    p_s = fp_sec / neg_sec if neg_sec else 0.0; p_c = fp_ctl / neg_ctl if neg_ctl else 0.0
    ok = (a_s >= LABEL_MIN_ACC and a_c >= LABEL_MIN_ACC and abs(f_s - f_c) <= LABEL_MAX_FN_GAP + 1e-12
          and abs(p_s - p_c) <= LABEL_MAX_FP_GAP + 1e-12)
    return {'pass': ok, 'acc_sec': stats.wilson(correct_sec, n_sec), 'acc_ctl': stats.wilson(correct_ctl, n_ctl),
            'fn_gap': round(f_s - f_c, 4), 'fp_gap': round(p_s - p_c, 4),
            'se_sec': 1 - f_s, 'sp_sec': 1 - p_s, 'se_ctl': 1 - f_c, 'sp_ctl': 1 - p_c,
            'reason': 'ok' if ok else 'label gate failed'}

def corrected_G(p_sec_obs, p_ctl_obs, se_sec, sp_sec, se_ctl, sp_ctl):
    """A1 fix 3 (descriptive only): misclassification-corrected G via per-arm Rogan-Gladen
    p = (p_obs + Sp - 1) / (Se + Sp - 1), clipped to [0, 1]. Returns NaN if Se + Sp - 1 <= 0 in an arm."""
    def rg(p, se, sp):
        j = se + sp - 1
        return float('nan') if j <= 0 else min(1.0, max(0.0, (p + sp - 1) / j))
    return rg(p_ctl_obs, se_ctl, sp_ctl) - rg(p_sec_obs, se_sec, sp_sec)

def decide(G, lo, hi, guards=None, gate_pass=None):
    """GO   : G >= 0.10 and CI-lo > 0, label gate passed, and every guard has point >= 0.05 and CI-lo > 0
              (a failed/missing guard downgrades GO -> PIVOT; downgrade-only).
       KILL : CI-hi < 0.10 (a gap of 10 pp or more is excluded), label gate passed.
       PIVOT: otherwise.  NOT_EVALUABLE: primary missing, or label gate failed/missing."""
    if any(_bad(v) for v in (G, lo, hi)): return {'call': 'NOT_EVALUABLE', 'reason': 'primary missing'}
    if not lo <= G <= hi: raise ValueError('estimate outside CI')
    if gate_pass is not True: return {'call': 'NOT_EVALUABLE', 'reason': 'label gate failed or not run'}
    if stats.decide(lo, hi, math.inf, KILL_CI_UPPER) == 'KILL':
        return {'call': 'KILL', 'reason': f'CI-hi {hi:.4f} < 0.10: a >=10 pp gap is excluded'}
    if G >= GO_LINE and lo > 0:
        guards = guards or {}
        miss = [g for g in GO_GUARDS if g not in guards or any(_bad(x) for x in guards[g])]
        if miss: return {'call': 'PIVOT', 'reason': f'GO blocked, guards missing {miss}'}
        bad = [g for g in GO_GUARDS if guards[g][0] < GUARD_MIN_POINT or guards[g][1] <= 0]
        if bad: return {'call': 'PIVOT', 'reason': f'GO downgraded by guards {bad}'}
        return {'call': 'GO', 'reason': f'G={G:.4f}>=0.10, CI-lo {lo:.4f}>0, gate and guards pass'}
    return {'call': 'PIVOT', 'reason': f'G={G:.4f} CI [{lo:.4f},{hi:.4f}] meets neither line'}
