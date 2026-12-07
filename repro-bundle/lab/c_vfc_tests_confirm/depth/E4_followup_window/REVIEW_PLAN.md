# Critic plan review — vfc E4 (follow-up-commit tests) — 2026-11-22 ~11:22 AM ET (header corrected; was mistyped ~11:35)
**Verdict: CLEAR WITH CHANGES.** Append A-E4-1 to ../AMENDMENTS.md, apply the code change, re-hash E4.sha256, and send me the diff. I write CRITIC_CLEARED_E4 after a quick diff check. Gate zero does not need re-running.

Verified: PREREG sha cd1c2824… matches; gate0 JSON: coverage 1.000, excess 0.105 [0.085, 0.127], false-capture 0.746, linked 0.142, pooled only.

## Ruling on the open question
- **Keep raw w7 as the primary for KILL.** Including background makes catch-up as large as possible, so it's the test most hostile to H_E4. If the background is the same in both arms, it can only push D toward 0. A survival under w7 is therefore conservative.
- **Don't promote w7_linked.** A name-stem match misses many real tests (14% linked), so it gives a lower bound on catch-up and is lenient toward GO. Keep it as a sensitivity, and report D_E4 bracketed as [w7, w7_linked].
- **Make BG the magnitude estimate,** but fix its formula (below). The headline size and the `attenuated` label use BG, not raw w7.

## Required changes (one batch)
1. **BG formula.** The current estimate(…, sub='placebo') gives D(y_E4 − placebo). It subtracts background from y=1 anchors too, even though those can never flip, so it over-penalizes any arm-level difference in author activity. Use per anchor y_BG = y + (1−y)·(cap_real − placebo), and D_BG = mean_i[y_BG(case) − mean_j y_BG(ctl)]. The guard needs point ≥ 0.015 and CI-lo > 0, as before.
2. **Register the mechanical-dilution expectation.** If both arms share capture c among y=0 anchors, D_E4 ≈ D·(1 − c), and with c ≈ 0.41 (gate zero, pooled) that's ≈ 0.083 with no catch-up at all. `attenuated` (< 0.0705) on raw w7 would mostly reflect noise. Apply `attenuated` to D_BG instead. Report raw w7 next to 0.083, and say a value near it means "no evidence of catch-up beyond background".
3. **Report flip rates by arm** among y=0 anchors (cap_real, placebo, excess, separately for cases and controls) as a descriptive. Background asymmetry is the main threat.
4. **Sensitivity (non-gating):** BG with a multi-window placebo, the mean of the same-author 7-day windows at −30, −60 and −90 days, to reduce placebo noise.
5. Add a test fixture showing a y=1 anchor contributes exactly 1 to y_BG regardless of placebo.

Window and offset: 7 days, with the 30–37-day placebo, is acceptable. Placebo is outside S1's 3-day-before window and inside the ±180-day matching. Power is adequate: MDE 0.041 against an expected no-catch-up D_E4 of about 0.083 (ratio ≈ 0.5).

## Confidence in the design
- KILL test validity: **high** (conservative).
- Magnitude interpretation: **medium** until BG is fixed.
- Same-author restriction: **medium**, since tests are sometimes added by reviewers. The any-author sensitivity covers this.

## Diff check of A-E4-1 — 2026-11-22 11:24 AM ET: **CLEAR**
E4_A1.diff sha 1e8cc7a7…; PREREG 3d84c9d4…; E4.sha256 13f82522…, all 11 entries verify; 26/26 tests pass in a /tmp copy. All 5 fixes are implemented as specified. ybg() is correct; y=1 gives 1. The dilution constant 0.141×(1−0.411996) = 0.08291 is pinned to the gate0 sha. D_BG as a guard (point ≥ 0.015, CI-lo > 0) is acceptable; it was already a guard in the original PREREG. CRITIC_CLEARED_E4 is written for exactly this tree.
