# E4 PREREG — tests landing in a separate follow-up commit (vfc DEPTH, RESULTS §8 limitation 2). INTERNAL ONLY.
Owner: Computer Systems. Assigned by Lead Innovator Sun 22 Nov 2026 11:05 AM ET. Written ~11:10 AM ET. It is hashed with the code in `E4.sha256` before gate zero. Later changes go only in `../AMENDMENTS.md` (append-only, ET). Frozen E1–E3 files and outputs are not changed.
**Already seen:** the confirmatory D = 0.141 [0.113, 0.170] and S1 (same author ±3 d) 0.103 [0.080, 0.126], with P(sec) 0.801 and P(ctl) 0.698. Also seen: E1 0.085, E3 D_new 0.170, and pooled case/control counts. **No E4 outcome has been computed.** Gate zero, below, is pooled over arms and never splits by arm.

## Hypothesis (falsifiable)
H_E4: once tests that the same author commits within 7 days after the fix are counted, the gap persists. Security-fix commits still have tests more often than matched issue/PR-referencing fix commits: **D_E4 > 0**.
H_E4 is falsified if CI-lo ≤ 0, meaning controls "catch up" through separate test commits.

## Sample (identical to the confirmatory primary; outcome-blind)
- The 3,031 cases / 374 repos with ≥1 issue-linked control, and their 12,510 controls, taken from `../../out/matched.json` (hash-pinned).
- Controls: same repo, same production-file-count bin, ±180 days, non-merge, non-bot, FIX_MSG and not SEC_MSG, plus an issue/PR ref.

## Outcome and estimand
- **Commit table:** `git log --all --no-renames --name-only` on the cached blobless clones, offline (`GIT_NO_LAZY_FETCH=1`), shallow-boundary commits dropped. A window commit x is test-touching if any file passes `common_confirm.is_test_path2` (path rule v2; no inline check for window commits, as in S1). It must also be non-merge (≤1 parent), non-bot (`BOT` regex) and x ≠ the anchor.
- **y_E4(c) (primary, w7):** the frozen confirmatory y(c), OR a test-touching commit x by the same author email (lower-cased) with 0 < t_x − t_c ≤ 7 days (author time).
- **D_E4** = mean over cases i of [y_E4(case_i) − mean_j y_E4(ctl_ij)]. CI: percentile repo-cluster bootstrap (`_lib/stats.bootstrap_ci`), **B = 2000, seed 20261122**.
- An anchor commit missing from the table is dropped from its case's mean. A case with no case or control left is dropped. Counts are reported.

## Strongest cheap baseline
- The same-repo, same-bin, ±180-day issue/PR controls under the identical window (built into D).
- **Plus the author background:** the same-author 7-day window ending 30 days before the anchor (placebo). *(A-E4-1)* BG uses the per-anchor y_BG = y + (1−y)·(cap_real − placebo), where cap_real is the 0–7-day after-window hit. D_BG = mean_i[y_BG(case_i) − mean_j y_BG(ctl_ij)]. A y=1 anchor contributes exactly 1. This replaces D(y_E4 − placebo).

## Guards (downgrade-only; GO → PIVOT; each needs point ≥ 0.015 and CI-lo > 0)
- **S1_union_3day_before:** y_E4 OR a same-author test-touching commit within 3 days before (tests landed first).
- **S3_leave_top5_repos:** drop the top 5 repos by case count, the same list as the confirmatory (airflow, contao, craftcms/cms, jackson-databind, grav).
- **S4_repo_equal_weight:** bootstrap over repo means.
- **BG_author_background_adjusted:** D_BG as above (A-E4-1 formula). D_BG is also the **magnitude estimate** (A-E4-1).

## Decision (`e4_decide.py`, pure; `test_e4_decide.py`, 12 fixtures)
- NOT_EVALUABLE if the estimate is missing or gate zero did not pass.
- **KILL if CI-lo ≤ 0.**
- PIVOT if CI-lo > 0 but any guard is missing or fails.
- GO otherwise.
- *(A-E4-1)* Label `attenuated` if **D_BG** < 0.0705 (half of 0.141). It is not applied to raw w7, is reported with every call, and never changes it.
- Raw w7 stays the KILL primary.

## Sensitivities (all reported; none enters the call)
- Windows: w3, w14, any-author w7, and next-5 same-author non-merge commits within 30 days.
- `w7_linked`: a captured test file name contains a ≥4-char stem of a production file in the anchor.
- `placebo` D, on its own.
- *(A-E4-1, 4)* `ybg_multi`: y_BG using the mean of same-author 7-day placebo windows ending 30, 60 and 90 days before the anchor.
- The flip component D(y_E4 − y), i.e. the window-only additions. A negative value means controls gain more from follow-ups.

## How it could pass or fail for the wrong reason
- **Background test activity.** Active authors commit tests anyway. This is addressed by the BG guard and by gate zero's excess capture.
- **Window commits belonging to other anchors.** These are counted as-is; both arms are treated the same.
- **Author-email aliasing.** This lowers capture in both arms. The any-author sensitivity is reported.
- **Commit-date vs author-date skew from rebases.** Author time is used, as in the confirmatory.

## Gate zero (run now, after hashing; validity/feasibility, NOT the outcome; `gate0_decide`)
- **G1 coverage:** the share of all anchors (cases + controls, pooled) found in their repo table. It must be ≥ 0.98.
- **G2 excess capture:** pooled over arms, among anchors with y = 0, mean[cap_real − placebo], where cap_real is the 7-day after-window hit. Repo-cluster bootstrap B = 2000, seed 20261122. It must have **CI-lo > 0**: the window captures more than the author's background.
- **Reported, not gating:** false-capture share = placebo / cap_real; linked share of captures; event counts.
- If the gate fails, E4 goes back to Critic as NOT_EVALUABLE. No re-windowing.

## Run lock
`e4.py --main` refuses unless `CRITIC_CLEARED_E4` exists and every E4.sha256 entry verifies. `run_e4_chain.sh` checks the marker first. Operation: nice 19, OMP_NUM_THREADS=1, off cpu.lock under the watchdog (group RSS ≤ 2 GB, MemAvailable ≥ 1.5 GB). Offline: no network, no money, no registration.

## A-E4-1 (Critic CLEAR WITH CHANGES, REVIEW_PLAN.md, 11:22 AM ET; applied Sun 22 Nov 2026 ~11:23 AM ET, before any outcome)
1. **BG formula** fixed as above: y_BG = y + (1−y)(cap_real − placebo).
2. **No-catch-up dilution expectation:** if both arms share capture c among y=0 anchors, then D_E4 ≈ D·(1 − c).
   - c = **0.41199580932425356**: pooled `capture_real` among the 7,636 y=0 anchors in `out/e4_gate0.json` (sha256 ce09b2468ddfd9ec69642f99337cf6eabf497479441f5dc4c99a1a08f5803e2d).
   - D = 0.141 (`../../out/results.json` primary_D_issue_linked.D).
   - Expected **0.141 × 0.58800419 = 0.08290859** (`e4_decide.DILUTION_EXPECTED`).
   - Raw w7 is reported next to 0.0829. A raw w7 near 0.0829 is worded "no evidence of catch-up beyond background".
   - `attenuated` applies to D_BG only.
3. **Descriptive per-arm flip rates** among y=0 anchors: cap_real, placebo and excess, separately for cases and controls (`per_arm_y0`). Background asymmetry between arms is the main threat.
4. **Multi-window placebo sensitivity** (−30/−60/−90 d), non-gating.
5. **Fixture:** a y=1 anchor gives y_BG = 1 regardless of placebo (`test_e4.py::test_ybg_y1_is_one_regardless_of_placebo`).
6. **Ruling:**
   - Raw w7 stays the KILL primary (CI-lo ≤ 0 → KILL).
   - w7_linked is NOT promoted. D_E4 is reported as the bracket [w7, w7_linked].
   - D_BG is the headline magnitude.
- Gate zero was not re-run (its code path is unchanged). No outcome has been computed. CRITIC_CLEARED_E4 is written by Critic only.
