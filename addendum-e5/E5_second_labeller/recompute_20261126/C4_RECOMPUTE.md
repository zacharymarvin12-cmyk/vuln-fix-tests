# C4 recompute of the E5 supplements (CRITIC_E5_HOLD_LIFT.md b4d1fbbb, C4)
Engineer, Thu 26 Nov 2026 (America/New_York). Script: `../recompute_supplements.py`. Inputs are hashed only and each is sha-checked against E5.sha256 at run time: key fb9f92f3, labels 273d1715, guesses, adj_map 56cf28d4, e5_adj labels. D terms come from `e5.d_terms`; the sensitivity rerun uses `e5.score_core` (seed 20261125, B 2000).
Definitions follow PREREG §6 and A1.2 and E5_RESULTS.md, and were set before comparing:
- disagreement = labelled packet where labeller ≠ classifier
- controls = the adj_map packets that are not disagreements
- correct guess = S for sec, O for ctl
- confident = confidence 3
- sensitivity = confident-correct packets set to U, then re-scored
Nothing was tuned. The old names e5_adjudication.json and e5_blinding.json were not written.

**Result: 20/20 MATCH.**

| # | Quantity | Recorded (source) | Recomputed | Status |
|---|---|---|---|---|
| R1 | Adjudication: disagreements adjudicated | 9 (RESULTS §Adjudication) | 9 | MATCH |
| R2 | Sides with labeller k/n | 7 of 9 (RESULTS; NUMBER_CHECK B9 k_lab 7) | 7 of 9 | MATCH |
| R3 | Sides with labeller, Wilson | 0.78 [0.45, 0.94] (RESULTS) | 0.78 [0.45, 0.94] | MATCH |
| R4 | Sides with labeller, JSON precision | 0.777… [0.4526…, 0.9368…] (NUMBER_CHECK B9) | 0.7777777777777778 [0.4526, 0.9368] | MATCH |
| R5 | Sides with classifier | 2: P001, P031 (RESULTS; B9 k_clf 2) | 2: P001, P031 | MATCH |
| R6 | Those 2 are both sec | both sec (RESULTS) | both sec | MATCH |
| R7 | Agreement controls matched | 9 of 9 (RESULTS; B9 k_ctrl 9, n 9) | 9 of 9 | MATCH |
| R8 | Controls Wilson CI | [0.70, 1.00] (RESULTS) | [0.70, 1.00] | MATCH |
| R9 | dis_detail all lab 1, clf 0 | yes (NUMBER_CHECK B6) | yes | MATCH |
| R10 | Blinding sec correct | 46 of 50 (RESULTS; B10) | 46 of 50 | MATCH |
| R11 | Blinding ctl correct | 42 of 50 (RESULTS; B10) | 42 of 50 | MATCH |
| R12 | Blinding total | 88/100 (B10) | 88/100 | MATCH |
| R13 | sec Wilson | 0.92 [0.81, 0.97] (RESULTS) | 0.92 [0.81, 0.97] | MATCH |
| R14 | ctl Wilson | 0.84 [0.71, 0.92] (RESULTS) | 0.84 [0.71, 0.92] | MATCH |
| R15 | sec/ctl CI, JSON precision | sec [0.8116…, 0.9685…], ctl [0.7149…, 0.9166…] (B11) | sec [0.8116, 0.9685], ctl [0.7149, 0.9166] | MATCH |
| R16 | Confident-correct excluded | 43 (RESULTS) | 43 | MATCH |
| R17 | Remaining labelled sec/ctl | 24 / 30 (RESULTS) | 24 / 30 | MATCH |
| R18 | Sensitivity kappa | 0.824 [0.641, 0.961] (RESULTS) | 0.824 [0.641, 0.961] | MATCH |
| R19 | Sensitivity D_corr | 0.179 [0.119, 0.242] (RESULTS) | 0.179 [0.119, 0.242] | MATCH |
| R20 | Subset as primary | NOT_EVALUABLE (n<45) (RESULTS) | NOT_EVALUABLE | MATCH |

Note: the recorded `e5_adjudication.json` and `e5_blinding.json` are lost, so byte identity with them cannot be checked. These are new files with new names (shas are in RECOMPUTED.sha256). Undefined bootstrap draws in the sensitivity rerun: 0/2000 for kappa and 0/2000 for D_corr.
