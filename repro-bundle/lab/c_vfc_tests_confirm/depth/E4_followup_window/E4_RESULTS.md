# E4 RESULTS: tests that land in a separate follow-up commit (vfc DEPTH). INTERNAL ONLY.
**Critic ACCEPT GO 11:54 AM ET** (REVIEW_RESULT.md, not attenuated; wording fixes applied 11:55 AM ET, reporting only, numbers unchanged).
Run Sun 22 Nov 2026, 11:25:08–11:37:52 AM ET, via `run_e4_chain.sh`. Checks before the run: CRITIC_CLEARED_E4 present (Critic CLEAR 11:24 AM ET), PREREG 3d84c9d4… and E4.sha256 13f82522…; e4.py `verify()` OK.
Mode: off cpu.lock, 1 core, nice 19, OMP_NUM_THREADS=1, `GIT_NO_LAZY_FETCH=1` (offline). Watchdog peak group RSS **0.775 GB**; min MemAvailable 7.4 GB. Wall time about 12.7 min (extraction plus gate 762 s; bootstraps the rest).
Output: `out/e4_results.json` (sha256 a0f67b69be9559687efe92369fde83d67fe838f17b2f08eb92a1a5eeeccde5e6). Gate zero was recomputed inside `--main` and matches the earlier `out/e4_gate0.json` exactly (excess 0.1045 [0.0853, 0.1273], coverage 1.000, PASS).

## 1. Call: **GO**, not attenuated
Frozen e4_decide: "D_E4 0.1168 CI-lo 0.0923 > 0, all guards pass"; `attenuated` = False (D_BG 0.134 ≥ 0.0705).

## 2. Primary and magnitude (3,031 cases / 374 repos / 12,510 issue-linked controls; repo-cluster bootstrap B = 2000, seed 20261122)
| quantity | estimate | 95% CI | P(sec) | P(ctl) |
|---|---|---|---|---|
| **Raw w7 D_E4** (KILL primary: in-commit test, or same-author test commit ≤ 7 d after) | **0.117** | **[0.092, 0.141]** | 0.802 | 0.685 |
| Registered dilution line D·(1−c), c = 0.41200 (both arms capture at the pooled rate) | 0.0829 | — | | |
| w7_linked (name-stem-linked follow-ups only) | 0.134 | [0.107, 0.162] | 0.651 | 0.516 |
| **Bracket [w7, linked]** | **[0.117, 0.134]** | | | |
| **D_BG** (magnitude; y + (1−y)(cap − placebo)) | **0.134** | **[0.101, 0.168]** | 0.676 | 0.541 |
| Same-commit D (check; equals the confirmatory) | 0.141 | [0.112, 0.169] | 0.627 | 0.486 |

Raw w7, 0.117, lies **above** the 0.0829 dilution line. The line assumes both arms capture follow-up tests at the pooled rate (0.412). In fact security-fix commits without a test have a **higher capture rate than controls (0.469 vs 0.402**, §4), so fewer of the gap points are diluted.
The raw flip component D(w7 − y) = **−0.024 [−0.047, −0.001]**. This is a small raw catch-up by the controls, which have more y=0 anchors that can flip. It is consistent with author background: after adjustment the change is about −0.007 (D_BG 0.134 vs same-commit 0.141).

## 3. Guards (downgrade-only; need point ≥ 0.015 and CI-lo > 0). All pass.
| guard | D | 95% CI | cases / repos |
|---|---|---|---|
| S1 (+ same-author test commit ≤ 3 d before) | 0.100 | [0.077, 0.123] | 3,031 / 374 |
| S3, frozen code's result (top-5 by primary-case count: airflow, jackson-databind, gogs, snipe-it, keycloak) | 0.116 | [0.094, 0.141] | 2,881 / 369 |
| S3, **post-hoc**, PREREG list (airflow, contao, craftcms/cms, jackson-databind, grav); not part of the call | 0.120 | [0.097, 0.145] | 2,893 / 369 |
| S4 (repo-equal weight) | 0.118 | [0.087, 0.149] | — / 374 |
| BG (author-background adjusted) | 0.134 | [0.101, 0.168] | 3,031 / 374 |

**Deviation (disclosed; see LESSONS):** PREREG said S3 uses "the same list as the confirmatory (airflow, contao, craftcms/cms, jackson-databind, grav)". The frozen e4.py instead ranks repos by the 3,031 primary cases, which gives a different list. A post-hoc S3 with the confirmatory list is in §6. It does not enter the call.

## 4. Per-arm flips among y = 0 anchors (descriptive; A-E4-1 (3))
| arm | n (y = 0) | cap_real (7 d after) | placebo (30–37 d before) | excess |
|---|---|---|---|---|
| security cases | 1,131 | 0.469 | 0.339 | **0.131** |
| issue/PR controls | 6,505 | 0.402 | 0.302 | **0.100** |
After a fix with no test, the security-fix authors are not less likely to commit a test in the following week. If anything they are more likely, both raw and above their own background. Their background is also slightly higher (0.339 vs 0.302). That asymmetry is why BG is the size estimate.

## 5. Sensitivities (non-gating)
| variant | D | 95% CI |
|---|---|---|
| w3 (3 d after) | 0.123 | [0.098, 0.147] |
| w14 (14 d after) | 0.112 | [0.090, 0.135] |
| next-5 same-author commits (≤ 30 d) | 0.096 | [0.074, 0.119] |
| **any-author w7** | **0.024** | **[0.010, 0.037]** |
| placebo alone (author background, arm difference) | 0.082 | [0.055, 0.111] |
| **multi-window placebo y_BG (−30/−60/−90 d)** | **0.134** | **[0.104, 0.164]** |
- The any-author window saturates: P is about 0.90 vs 0.87, because some test commit lands within a week in most active repos. It mostly measures repo activity, so its near-zero D says little about whether controls gain tests later. It is still the weakest point of the "survives" reading and is flagged here.
- The placebo arm difference (0.082) shows that security-fix authors commit tests more often in general. The BG and multi-window adjustments remove that from the y=0 anchors, and the gap stays at 0.134.

## 6. Post-hoc
S3 with the **confirmatory** top-5 list (airflow, contao, craftcms/cms, jackson-databind, grav), from `posthoc_s3_conf_top5.py` (sha256 cd1cd14c29f5c334…, not hashed into the call; same frozen e4 functions):
- **0.120 [0.097, 0.145]**, 2,893 cases / 369 repos; it would pass the guard rule.
- Output: `out/posthoc_s3_conf_top5.json` (0285bfc18c5c5532…). Run 11:43–11:51 AM ET, peak RSS 0.77 GB.
- The registered-code S3 (0.116 [0.094, 0.141]) and this one agree, so the deviation cannot change the call.

## 7. Assumptions
- Same-author attribution is by lower-cased author email.
- Author time is used.
- Window commits use path rule v2 with no inline check.
- Merges and bots are excluded.
- Window commits that belong to other anchors are counted in both arms.
- The 7 d window and 30–37 d placebo are as registered. Placebo and capture are binary.

## 8. Limitations
- Commit practice only. A captured follow-up is "a test-file change by the same author within a week", not necessarily a test for that fix: only 14% of captures are name-linked.
- Reviewer- or maintainer-added tests are missed by design. The any-author variant shows that the window approach cannot separate those from background in active repos.
- Same frame and caveats as the confirmatory (RESULTS §8): OSV-recorded fixes, regex-selected controls, possibly contaminated controls, blobless shallow clones since 2016.
- S3 deviation (§3). Observational; no causal reading.

## 9. Confidence
- KILL-test validity: **high**. The raw w7 primary is conservative; it includes all background.
- Magnitude (D_BG 0.134): **medium**. It depends on the 30–37 d placebo representing background, though the multi-window placebo agrees (0.134).
- The gap survives same-author follow-up tests within 7 days: **high** (Critic).
- Tests added later by other people (reviewers, maintainers): **low**. The design cannot measure them, and any-author saturates.

## 10. Safe line (Critic, verbatim)
"In 374 open-source repos, commits fixing OSV-recorded vulnerabilities came with test changes, in the same commit or a same-author commit within a week, about 12 points more often than comparable issue/PR-referencing fixes in the same repos (80% vs 69%; 95% CI 9–14; about 13 points after adjusting for each author's usual test activity). Tests added later by other people aren't measured, and this describes commit practice, not test quality or cause."
