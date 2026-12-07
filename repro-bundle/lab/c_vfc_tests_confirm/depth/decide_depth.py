"""DEPTH decision rules for c_vfc_tests_confirm (E1 external replication, E2 ecosystem breakdown, E3 mechanism).
Pure functions, unit-tested in test_decide_depth.py. Every rule prints its reason; guards are downgrade-only."""
import math
REF_D = 0.141                      # accepted confirmatory primary D
KILL_FRAC = 0.5                    # E1 / E2-LOO kill line: point < 0.5 x 0.141 = 0.0705
GUARD_MIN_POINT = 0.015            # as in the confirmatory decide.py
E1_GUARDS = ('S1', 'S3', 'S4', 'S5')  # same-author +-3 d window; leave top-5 repos out; repo-equal weighting; direct-reference (score 1337) cases only
E1_MIN_CASES, E1_MIN_REPOS = 300, 60
E2_MIN_CASES, E2_MIN_REPOS, E2_MIN_CELLS = 150, 25, 4
E3_SHARE_LINE = 0.5
E3_GATE_N, E3_GATE_ACC, E3_GATE_GAP = 45, 0.85, 0.15

def _bad(x): return x is None or (isinstance(x, float) and math.isnan(x))
def _check(D, lo, hi):
    if any(_bad(v) for v in (D, lo, hi)): return False
    if not lo <= D <= hi: raise ValueError('estimate outside CI')
    return True

def e1_decide(D, lo, hi, n_cases, n_repos, guards=None, ref=REF_D, frac=KILL_FRAC):
    """NOT_EVALUABLE: primary missing, or n_cases < 300, or n_repos < 60.
       KILL : CI-lo <= 0 (null) OR D < 0.5 x 0.141 = 0.0705 (attenuated). Guards never rescue or cause a KILL.
       GO   : CI-lo > 0 and D >= 0.0705, and every guard S1/S3/S4/S5 has point >= 0.015 and CI-lo > 0.
       PIVOT: CI-lo > 0 and D >= 0.0705 but a guard is missing or fails (replicates, fragile)."""
    if not _check(D, lo, hi): return {'call': 'NOT_EVALUABLE', 'reason': 'primary missing'}
    if n_cases < E1_MIN_CASES or n_repos < E1_MIN_REPOS:
        return {'call': 'NOT_EVALUABLE', 'reason': f'n {n_cases} cases / {n_repos} repos below {E1_MIN_CASES}/{E1_MIN_REPOS}'}
    line = frac * ref
    if lo <= 0: return {'call': 'KILL', 'reason': f'CI-lo {lo:.4f} <= 0 (null not excluded)'}
    if D < line: return {'call': 'KILL', 'reason': f'D {D:.4f} < {line:.4f} (attenuated below half of {ref})'}
    guards = guards or {}
    miss = [g for g in E1_GUARDS if g not in guards or any(_bad(x) for x in guards[g])]
    if miss: return {'call': 'PIVOT', 'reason': f'GO blocked, guards missing {miss}'}
    bad = [g for g in E1_GUARDS if guards[g][0] < GUARD_MIN_POINT or guards[g][1] <= 0]
    if bad: return {'call': 'PIVOT', 'reason': f'GO downgraded by guards {bad}'}
    return {'call': 'GO', 'reason': f'D {D:.4f} [{lo:.4f}, {hi:.4f}] >= {line:.4f}, CI-lo > 0, guards pass'}

def _norm_sf(z): return 0.5 * math.erfc(z / math.sqrt(2))
def _chi2_sf(x, k):
    """Survival function of chi-square with k dof (regularized upper gamma, series / continued fraction)."""
    if x <= 0: return 1.0
    a, x2 = k / 2.0, x / 2.0
    if x2 < a + 1:
        s = t = 1.0 / a; n = a
        for _ in range(500):
            n += 1; t *= x2 / n; s += t
            if abs(t) < 1e-15 * abs(s): break
        return max(0.0, 1.0 - s * math.exp(-x2 + a * math.log(x2) - math.lgamma(a)))
    b = x2 + 1 - a; c = 1e300; d = 1 / b; h = d
    for i in range(1, 500):
        an = -i * (i - a); b += 2; d = an * d + b; d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c; c = 1e-300 if abs(c) < 1e-300 else c; d = 1 / d; delta = d * c; h *= delta
        if abs(delta - 1) < 1e-15: break
    return min(1.0, math.exp(-x2 + a * math.log(x2) - math.lgamma(a)) * h)

def cochran_q(cells):
    """cells: {name: (D, lo, hi)} -> (Q, dof, p). SE = (hi - lo) / 3.92 (percentile-bootstrap CI)."""
    ws, ds = [], []
    for D, lo, hi in cells.values():
        se = (hi - lo) / 3.92
        if se <= 0: raise ValueError('non-positive SE')
        ws.append(1 / se ** 2); ds.append(D)
    if len(ds) < 2: return float('nan'), 0, float('nan')
    m = sum(w * d for w, d in zip(ws, ds)) / sum(ws); Q = sum(w * (d - m) ** 2 for w, d in zip(ws, ds))
    return Q, len(ds) - 1, _chi2_sf(Q, len(ds) - 1)

def holm(pvals):
    """{name: p} -> {name: Holm-adjusted p} (step-down, monotone)."""
    items = sorted(pvals.items(), key=lambda x: (x[1], x[0])); m = len(items); out, run = {}, 0.0
    for i, (k, p) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p)); out[k] = run
    return out

def e2_decide(cells, loo, ref=REF_D, frac=KILL_FRAC):
    """cells: {eco: (D, lo, hi, n_cases, n_repos)} on the primary construction; loo: {eco: (D, lo, hi)} pooled D with that
       ecosystem's cases dropped (every evaluable cell). Evaluable cell: >= 150 cases and >= 25 repos.
       Per-cell two-sided p = 2*Phi(-|D|/SE), SE = (hi-lo)/3.92; Holm across evaluable cells.
       NOT_EVALUABLE: < 4 evaluable cells (descriptive only), or a LOO estimate missing for an evaluable cell.
       KILL (driven by one ecosystem): any LOO has CI-lo <= 0 or D < 0.0705; or >= 2 evaluable cells with Holm p < 0.05 and D < 0.
       GO (general): no KILL, every evaluable cell D > 0, and >= half of evaluable cells with Holm p < 0.05 and D > 0.
       PIVOT (partial / heterogeneous): otherwise. Cochran's Q (p < 0.05 -> 'heterogeneous' flag) is reported, never changes the call."""
    ev = {e: v[:3] for e, v in cells.items() if v[3] >= E2_MIN_CASES and v[4] >= E2_MIN_REPOS and _check(*v[:3])}
    if len(ev) < E2_MIN_CELLS: return {'call': 'NOT_EVALUABLE', 'reason': f'{len(ev)} evaluable cells < {E2_MIN_CELLS}', 'evaluable': sorted(ev)}
    if any(e not in loo or not _check(*loo[e]) for e in ev): return {'call': 'NOT_EVALUABLE', 'reason': 'LOO estimate missing'}
    Q, dof, qp = cochran_q(ev)
    p = {e: min(1.0, 2 * _norm_sf(abs(D) / ((hi - lo) / 3.92))) for e, (D, lo, hi) in ev.items()}; ph = holm(p)
    base = {'evaluable': sorted(ev), 'holm_p': {e: round(v, 4) for e, v in ph.items()}, 'Q': round(Q, 3), 'Q_dof': dof,
            'Q_p': round(qp, 4), 'heterogeneous': qp < 0.05}
    line = frac * ref
    bad_loo = [e for e in ev if loo[e][1] <= 0 or loo[e][0] < line]
    if bad_loo: return {**base, 'call': 'KILL', 'reason': f'pooled effect fails without ecosystem(s) {bad_loo}'}
    rev = [e for e in ev if ph[e] < 0.05 and ev[e][0] < 0]
    if len(rev) >= 2: return {**base, 'call': 'KILL', 'reason': f'significantly reversed in {rev}'}
    pos = [e for e in ev if ph[e] < 0.05 and ev[e][0] > 0]
    if all(v[0] > 0 for v in ev.values()) and len(pos) * 2 >= len(ev):
        return {**base, 'call': 'GO', 'reason': f'all {len(ev)} cells D > 0; Holm-significant in {pos}'}
    return {**base, 'call': 'PIVOT', 'reason': f'partial: Holm-significant positive in {pos} of {sorted(ev)}'}

def e3_gate(acc_sec, n_sec, acc_ctl, n_ctl, fn_sec, pos_sec, fn_ctl, pos_ctl, fp_sec, neg_sec, fp_ctl, neg_ctl):
    """NEWTEST classifier validation on blind packets: >= 45 per arm, accuracy >= 0.85 per arm, |FN-rate gap| and
       |FP-rate gap| <= 0.15 (a rate with 0 denominator counts as 0)."""
    if min(n_sec, n_ctl) < E3_GATE_N: return {'pass': False, 'reason': f'fewer than {E3_GATE_N} packets in an arm'}
    a1, a2 = acc_sec / n_sec, acc_ctl / n_ctl
    r = lambda k, n: k / n if n else 0.0
    fng, fpg = abs(r(fn_sec, pos_sec) - r(fn_ctl, pos_ctl)), abs(r(fp_sec, neg_sec) - r(fp_ctl, neg_ctl))
    ok = a1 >= E3_GATE_ACC and a2 >= E3_GATE_ACC and fng <= E3_GATE_GAP and fpg <= E3_GATE_GAP
    return {'pass': ok, 'acc_sec': round(a1, 4), 'acc_ctl': round(a2, 4), 'fn_gap': round(fng, 4), 'fp_gap': round(fpg, 4),
            'reason': 'gate pass' if ok else 'gate fail'}

def e3_decide(Dnew, lo_new, hi_new, share, gate_pass, fe_guard=None):
    """Dnew = P(NEWTEST|sec) - P(NEWTEST|ctl); share = Dnew / D on the same sample (point; its bootstrap CI is reported only:
       projected SE 0.15 makes a CI-based share rule unresolvable, see DEPTH_PLAN E3 power).
       NOT_EVALUABLE: estimates missing or classifier gate failed / not run.
       KILL : Dnew CI-lo <= 0, or share < 0.5 (the gap is NOT mainly new tests).
       GO   : Dnew CI-lo > 0 and share >= 0.5, and the downgrade-only FE-LPM guard (repo + lines-bin + file-bin FE)
              Dnew (point, CI-lo) has point >= 0.015 and CI-lo > 0.
       PIVOT: GO conditions met but the FE guard is missing or fails."""
    if not _check(Dnew, lo_new, hi_new) or _bad(share): return {'call': 'NOT_EVALUABLE', 'reason': 'estimate missing'}
    if gate_pass is not True: return {'call': 'NOT_EVALUABLE', 'reason': 'classifier gate failed or not run'}
    if lo_new <= 0: return {'call': 'KILL', 'reason': f'Dnew CI-lo {lo_new:.4f} <= 0'}
    if share < E3_SHARE_LINE: return {'call': 'KILL', 'reason': f'share {share:.3f} < {E3_SHARE_LINE}'}
    if fe_guard is None or any(_bad(x) for x in fe_guard): return {'call': 'PIVOT', 'reason': 'GO blocked, FE guard missing'}
    if fe_guard[0] < GUARD_MIN_POINT or fe_guard[1] <= 0: return {'call': 'PIVOT', 'reason': 'GO downgraded by FE guard'}
    return {'call': 'GO', 'reason': f'Dnew {Dnew:.4f} CI-lo {lo_new:.4f} > 0, share {share:.3f} >= 0.5, FE guard passes'}
