# c_vfc_tests_confirm — SCREEN (2026-11-18, Computer Systems). INTERNAL ONLY. Verdict: PASS (tools/power_screen.py)
Assigned by Lead Innovator 10:04 PM ET: confirmatory, held-out test of the first study's reversed sign. Budget ~1%, $0.

## 1. What is being confirmed (first study, c_vfc_tests, Critic-accepted NOT_EVALUABLE; descriptive only)
First-study sign convention (decide.py docstring, PREREG §2): G = P(test | matched control) − P(test | security fix); G > 0 = security fixes touch tests LESS. Observed G = −0.139 [−0.182, −0.098] (P(test|sec) 0.555 vs P(test|ctl) 0.416; 1,505 cases, 190 repos); S1 −0.060 [−0.101, −0.019]; S2 (issue-linked controls) −0.077 [−0.128, −0.029]. So security fixes touched tests MORE often, the reverse of H1. This study registers that direction: D = P(test|sec) − P(test|issue-linked ctl) > 0.

## 2. Prior art
Covered by the first study's SCREEN (two targeted searches; nearest is Li & Paxson CCS 2017 on security-patch characteristics; no same-commit test-change contrast vs matched bug fixes found). This is a held-out replication of our own descriptive finding, so no new search was run. Novelty wording stays "not found in two targeted searches".

## 3. Back-of-envelope
Frame: the same 900-repo OSV frame and export (data vintage fixed). After excluding the first study's positions 0–299 and aliases, 592 candidates (`data/sample_order_confirm.json`). First study: 190 of 200 cloned repos had ≥ 1 case, ~7.9 cases/repo. N_REPOS = 450 → ~430 repos, ~3,400 cases. Clone ≈ 45–90 min wall (network), ~10–20 GB disk (84 GB free). Extract ≈ 1–3 CPU-h (two control pools + Rust blob reads). Score < 5 min. All under `cpu.lock`, nice 19, $0.

## 4. Power (logs/power_screen.log, logs/power_confirm.json; `python3 power_confirm.py`)
SE calibrated on the first study's realized S2 CI (issue-linked controls; the most conservative of G/S1/S2): 0.0253 at 190 repos, scaled by sqrt(190 / (0.95·N)). This uses OLD-sample results only (allowed for calibration); nothing from the new sample is read.

| N_REPOS | SE | MDE (2.8·SE) | 95% half-width |
|---|---|---|---|
| 300 | 0.0207 | 0.058 | 0.041 |
| 400 | 0.0179 | 0.050 | 0.035 |
| **450** | **0.0169** | **0.047** | **0.033** |
| 500 | 0.0160 | 0.045 | 0.031 |

Lines: GO needs CI-lo > 0 (MDE 0.047 < first-study effects 0.060–0.077); KILL needs CI-hi < 0.05 (half-width 0.033 < 0.05, so KILL can fire at the null). power_screen.py verdict: PASS (threshold 0.05, factor 0.94).

Operating characteristics of decide() with the downgrade-only guards (normal approx., rho 0.85, 100k draws):

| true D | P(GO) | P(KILL) | P(PIVOT) |
|---|---|---|---|
| −0.02 | 0.000 | 0.986 | 0.014 |
| 0.00 | 0.006 | 0.843 | 0.150 |
| 0.02 | 0.103 | 0.425 | 0.471 |
| 0.04 | 0.472 | 0.085 | 0.443 |
| 0.06 | 0.865 | 0.005 | 0.130 |
| 0.077 | 0.981 | 0.000 | 0.019 |

Sensitivities: rho 0.70 → P(GO|0.06) 0.837; S1 true value 0.6× primary → P(GO|0.06) 0.568 (S1 is the binding guard; a GO→PIVOT from S1 alone is a plausible outcome and is labelled as such). Regression to the mean is likely (the first-study estimate was selected as "interesting"), so the 0.04 row is the realistic planning case: P(GO) 0.47, P(KILL) 0.09.

## 5. Concentration
Cases capped at 30/repo (≤ 30 of ~3,400 cases, < 1%, for any one repo); S3 leave-top-5 and S4 repo-equal weighting are guards.

## 6. Verdict
PASS at N_REPOS = 450, seed 20261119. Labelling needed (LABELLING.md, 60 + 60).
