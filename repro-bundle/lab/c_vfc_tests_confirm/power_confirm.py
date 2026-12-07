"""Power screen for the confirmatory primary D (outcome-blind w.r.t. the NEW sample).
SE calibration: the first study's realized repo-cluster bootstrap CIs (OLD sample; allowed as calibration, POWER_SCREEN.md §8):
  S2 (issue-linked controls, filter of the 5 all-fix draws) CI [-0.128, -0.029] at 190 repos -> SE 0.0253 (used, conservative);
  G [-0.182, -0.098] -> 0.0214; S1 [-0.101, -0.019] -> 0.0209. Source: Critic-accepted RESULTS.md as relayed in Lead/agent
  messages (the file itself is not on the box after the restore; PREREG §9).
Projection: SE(R) = 0.0253 * sqrt(190 / R_eff), R_eff = 0.95 * N_REPOS (first study: 190 of 200 cloned repos had >= 1 case).
Guard OC: multivariate normal, rho 0.85; guard SE multipliers S1 1.00, S3 1.03, S4 1.10; label gate assumed passed."""
import sys, json, math, numpy as np
sys.path.insert(0, '/workspace/lab/tools'); sys.path.insert(0, '/workspace/lab/c_vfc_tests_confirm')
import power_screen as ps
from decide import decide, GO_GUARDS, GO_LINE, KILL_CI_UPPER
SE_CAL, R_CAL = 0.0253, 190
def se_at(n_repos): return SE_CAL * math.sqrt(R_CAL / (0.95 * n_repos))
def oc(true, se, rho=0.85, s1_mult=1.0, n=100_000, seed=20261119):
    m = np.array([1.0, 1.0, 1.03, 1.10]); SE = se * m
    mu = np.array([true, true * s1_mult, true, true]); C = rho * np.outer(SE, SE); np.fill_diagonal(C, SE ** 2)
    X = np.random.default_rng(seed).multivariate_normal(mu, C, n); out = {'GO': 0, 'KILL': 0, 'PIVOT': 0}
    for x in X:
        g = {k: (x[i + 1], x[i + 1] - 1.96 * SE[i + 1]) for i, k in enumerate(GO_GUARDS)}
        out[decide(x[0], x[0] - 1.96 * SE[0], x[0] + 1.96 * SE[0], g, True)['call']] += 1
    return {k: round(v / n, 3) for k, v in out.items()}
if __name__ == '__main__':
    R = {'calibration': {'SE_S2_first_study': SE_CAL, 'repos': R_CAL}, 'by_N': {}}
    for N in (200, 300, 400, 450, 500):
        se = se_at(N); R['by_N'][N] = {'SE': round(se, 4), 'MDE_2.8SE': round(ps.mde(se), 4), 'halfwidth': round(ps.ci_halfwidth(se), 4)}
    N = 450; se = se_at(N)
    print('=== tools/power_screen.py generic screen, N_REPOS=450 ===')
    scr = ps.screen(se, label='c_vfc_tests_confirm D (issue-linked primary)', thresholds=[KILL_CI_UPPER],
                    margin=None, worlds=[0.0, 0.02, 0.04, 0.06, 0.077],
                    rule_fn=lambda e, lo, hi: decide(e, lo, hi, {g: (e, lo) for g in GO_GUARDS}, True)['call'])
    R['N450'] = {'SE': se, 'MDE': ps.mde(se), 'halfwidth': ps.ci_halfwidth(se)}
    R['OC_with_guards'] = {}
    for name, kw in (('base_rho0.85', {}), ('rho0.70', {'rho': 0.70}), ('S1_at_0.6x', {'s1_mult': 0.6})):
        R['OC_with_guards'][name] = {str(t): oc(t, se, **kw) for t in (-0.02, 0.0, 0.02, 0.04, 0.06, 0.077)}
    R['OC_N300_base'] = {str(t): oc(t, se_at(300)) for t in (0.0, 0.06)}
    print(json.dumps(R, indent=1, default=str)); json.dump(R, open('logs/power_confirm.json', 'w'), indent=1, default=str)
