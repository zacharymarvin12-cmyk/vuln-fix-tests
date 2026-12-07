"""A1 fix 6: operating characteristics of decide() INCLUDING the S1-S4 guards (normal approximation, synthetic only).
Primary SE 0.0236 (screen, conservative). Guard SEs: S1 0.0236, S2 0.0264 (x1.12, fewer controls), S3 0.0243 (x1.03,
top-5 repos dropped), S4 0.0219 (screen). Estimates multivariate normal with common correlation rho; CI = est +/- 1.96 SE.
Label gate assumed passed. Base case: every guard has the same true value as the primary, rho 0.85.
Sensitivities: rho 0.70; S1 true value attenuated to 0.6 x primary. 200k draws, seed 20261118."""
import json, numpy as np
from decide import decide, GO_GUARDS
SE = np.array([0.0236, 0.0236, 0.0264, 0.0243, 0.0219])
def oc(true, rho=0.85, s1_mult=1.0, n=200_000, seed=20261118):
    mu = np.array([true, true * s1_mult, true, true, true]); C = rho * np.outer(SE, SE); np.fill_diagonal(C, SE ** 2)
    X = np.random.default_rng(seed).multivariate_normal(mu, C, n); out = {'GO': 0, 'KILL': 0, 'PIVOT': 0}
    for x in X:
        g = {k: (x[i + 1], x[i + 1] - 1.96 * SE[i + 1]) for i, k in enumerate(GO_GUARDS)}
        out[decide(x[0], x[0] - 1.96 * SE[0], x[0] + 1.96 * SE[0], g, True)['call']] += 1
    return {k: round(v / n, 3) for k, v in out.items()}
if __name__ == '__main__':
    R = {}
    for name, kw in (('base_rho0.85', {}), ('rho0.70', {'rho': 0.70}), ('S1_at_0.6x', {'s1_mult': 0.6})):
        R[name] = {str(t): oc(t, **kw) for t in (0.0, 0.05, 0.10, 0.15)}
    print(json.dumps(R, indent=1)); json.dump(R, open('logs/oc_guards.json', 'w'), indent=1)
