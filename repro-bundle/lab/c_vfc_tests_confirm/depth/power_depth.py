"""Outcome-blind power screens for DEPTH E1-E3 (writes out/power_depth.json, prints tools/power_screen.py blocks).
Calibration (already seen, accepted confirmatory data): per-case sd of d_i = 0.458, repo ICC rho = 0.1705, realized primary
SE 0.0146 (3,031 cases / 374 repos; the design-effect formula below gives 0.0153 there, i.e. it is ~5% conservative).
E1 cases per repo m_i = round(min(30, listed reliable fixes) * keep); keep scenarios 0.40 / 0.52 / 0.65
(confirmatory: found-and-eligible 0.69 x has-issue-linked-control 0.745 = 0.52)."""
import json, os, sys, math
import numpy as np
sys.path.insert(0, '/workspace/lab/tools'); import power_screen as PS
from decide_depth import e1_decide, KILL_FRAC, REF_D
HERE = os.path.dirname(os.path.abspath(__file__))
SD, RHO, SE_CONF, REPOS_CONF = 0.458, 0.1705, 0.0146, 374
def se_design(m):
    m = np.asarray([x for x in m if x > 0]); N = m.sum()
    return SD / math.sqrt(N) * math.sqrt(1 + ((m ** 2).sum() / N - 1) * RHO), int(N), int(len(m))
def e1(F, n_repos, keep, fail=0.10):
    order = [r for r in F['order'] if not F.get('excluded_big', {}).get(r)][:int(round(n_repos / (1 - fail)))][:n_repos]
    return se_design([round(min(30, len(F['fixes'][r])) * keep) for r in order])
if __name__ == '__main__':
    F = json.load(open(f'{HERE}/data/e1_frame.json')); big = set(json.load(open(f'{HERE}/out/e1_big_excluded.json')))
    F['order'] = [r for r in F['order'] if r not in big]
    out = {'calibration': {'sd_d': SD, 'rho': RHO, 'SE_conf': SE_CONF}, 'E1': {}, 'E2': {}, 'E3': {}}
    for n in (200, 300, 400):
        for keep in (0.40, 0.52, 0.65):
            se, N, k = e1(F, n, keep); out['E1'][f'{n}_repos_keep{keep}'] = {'SE': round(se, 4), 'MDE_2.8SE': round(2.8 * se, 4), 'cases': N, 'repos': k}
    se300 = out['E1']['300_repos_keep0.4']['SE']          # registered screen: N=300 cloned, pessimistic keep 0.40
    rule = lambda est, lo, hi: e1_decide(est, lo, hi, 1000, 300, {'S1': (est, lo), 'S3': (est, lo), 'S4': (est, lo), 'S5': (est, lo)})['call']
    out['E1']['branch_probs_N300_keep0.40'] = {str(t): PS.branch_probs(rule, t, se300, nsim=10000) for t in (0.0, 0.035, 0.0705, 0.10, 0.141)}
    (PS.screen(se=se300, D=REF_D, label='DEPTH E1 D (MoreFixes external, N=300 repos, keep 0.40)',
                              thresholds=[KILL_FRAC * REF_D], rule_fn=rule, worlds=[0.0, 0.035, 0.0705, 0.10, 0.141]))
    cells = json.load(open(f'{HERE}/out/e2_cells.json'))['cells']
    for e, v in cells.items():
        se = SE_CONF * math.sqrt(REPOS_CONF / v['repos']); out['E2'][e] = {**v, 'SE_proj': round(se, 4), 'MDE_2.8SE': round(2.8 * se, 4)}
    oth = {k: cells[k] for k in ('NuGet', 'RubyGems', 'crates.io')}
    r_o = sum(v['repos'] for v in oth.values()); se = SE_CONF * math.sqrt(REPOS_CONF / r_o)
    out['E2']['Other(NuGet+RubyGems+crates.io)'] = {'cases': sum(v['cases'] for v in oth.values()), 'repos': r_o, 'SE_proj': round(se, 4), 'MDE_2.8SE': round(2.8 * se, 4)}
    # Q-test power, k=6 cells: noncentrality for a +/-0.07 spread between two halves of the cells
    ses = [out['E2'][e]['SE_proj'] for e in ('Go', 'Maven', 'Packagist', 'PyPI', 'npm', 'Other(NuGet+RubyGems+crates.io)')]
    w = np.array([1 / s ** 2 for s in ses]); dlt = np.array([0.035, -0.035] * 3); dlt = dlt - (w * dlt).sum() / w.sum()
    out['E2']['Q_noncentrality_for_+-0.035_spread'] = round(float((w * dlt ** 2).sum()), 2)
    # E3: D_new SE ~ primary SE (binary outcome, same design); share = D_new / D, delta-method SE ignoring covariance
    out['E3'] = {'SE_Dnew_proj': SE_CONF, 'MDE_Dnew': round(2.8 * SE_CONF, 4), 'kill_line_Dnew_at_D0.141': round(0.5 * 0.141, 4),
                 'SE_share_proj': round(SE_CONF / 0.141 * math.sqrt(2), 3), 'note': 'share CI half-width ~0.29 -> rule uses the share POINT (>= 0.5); CI reported only'}
    se_sh = out['E3']['SE_share_proj']
    out['E3']['P_share_point_ge_0.5'] = {str(t): round(float(PS.np.mean(PS.np.random.default_rng(20261116).normal(t, se_sh, 20000) >= 0.5)), 3) for t in (0.2, 0.35, 0.5, 0.65, 0.8)}
    PS.screen(se=SE_CONF, D=0.0705, label='DEPTH E3 D_new (confirmatory data; branch labels = tool default, not the E3 rule)', thresholds=[0.0705])
    json.dump(out, open(f'{HERE}/out/power_depth.json', 'w'), indent=1); print(json.dumps(out, indent=1))
