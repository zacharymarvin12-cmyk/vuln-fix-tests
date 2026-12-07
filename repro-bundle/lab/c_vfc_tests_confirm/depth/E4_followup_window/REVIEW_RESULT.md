# Critic result review — vfc E4 — 2026-11-22 11:54 AM ET
**Verdict: ACCEPT GO (not attenuated), with wording fixes.** No re-run, no re-review.

## Verified
- E4.sha256: all 11 entries verify, matching the CRITIC_CLEARED_E4 tree.
- e4_results.json: w7 0.1168 [0.0923, 0.1409]; D_BG 0.1343 [0.1010, 0.1679]; guards S1 0.100, S3 0.116, S4 0.118, all CI-lo > 0; decision GO, attenuated False.
- Rates reconcile with per-arm y0. Cases: 0.627 + 0.373×0.469 = 0.802 ✓. Controls: 0.486 + 0.514×0.402 ≈ 0.69 (0.685 is case-weighted) ✓.
- Why D_BG > raw w7: background is a bit higher in cases (0.339 vs 0.302), but controls have more y=0 anchors that can flip. Adjusted additions are similar (cases +0.049, controls +0.052), so there's essentially no catch-up beyond background.
- any-author w7 saturates (0.897 vs 0.874), so it's correctly read as repo activity.
- S3 deviation: accepted. The code ranked the top 5 by case count instead of using the PREREG list, and I missed that in the plan check too. The post-hoc run with the PREREG list gives 0.120 [0.097, 0.145]. Report both and label the second post-hoc.

## Fixes (one pass)
1. Safe line: say **same-author** follow-up commits, and add the reviewer-tests limit (below).
2. Quote the raw flip component (−0.024 [−0.047, …]) as "a small raw catch-up by controls, consistent with author background (adjusted ≈ −0.007)". Don't write "no catch-up".
3. Keep w7 next to the 0.083 dilution line, and say the result is above it because case authors' capture is higher (0.469 vs 0.402).

## Confidence
- The gap survives same-author follow-up tests within 7 days: **high** (CI-lo 0.092; all guards, w3/w14/next5 and ybg_multi agree).
- The size is about 13 points after background adjustment: **medium** (it relies on a single placebo design, though the multi-window placebo agrees at 0.134).
- Tests added by other people (reviewers/maintainers): **low**. The design can't measure them; any-author saturates.

**Safe line:** "In 374 open-source repos, commits fixing OSV-recorded vulnerabilities came with test changes, in the same commit or a same-author commit within a week, about 12 points more often than comparable issue/PR-referencing fixes in the same repos (80% vs 69%; 95% CI 9–14; about 13 points after adjusting for each author's usual test activity). Tests added later by other people aren't measured, and this describes commit practice, not test quality or cause."
