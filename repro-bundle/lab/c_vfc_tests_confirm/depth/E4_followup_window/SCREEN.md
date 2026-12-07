# E4 SCREEN — vfc DEPTH extension (Computer Systems, Sun 22 Nov 2026, ~11:10 AM ET). INTERNAL ONLY.
Assigned by Lead Innovator Sun 11:05 AM ET, budget ~2 pt. Read first: RULES.md (screen order, power-first), LESSONS (including 11-21 "estimate events, not cases" and "power-first"), RESULTS.md §8, DEPTH_PLAN, E3_RESULTS, AMENDMENTS.

## Options (RESULTS §8 limitations)
- **(a) Tests in a separate follow-up commit.** Window capture: same repo, same author, a test-touching non-merge commit within 7 days after. Compared against the same window after the matched issue/PR controls.
- **(b) Test-quality proxy.** Assertions added per test-touching commit, security fixes vs controls.

## Power (power-first; repo = clustering unit; SEs are realized repo-cluster bootstrap SEs on the same 3,031 cases / 374 repos)
Inputs: `logs/power_inputs.txt`. Outputs: `logs/power_screen.log` (tools/power_screen.py generic). Kish n_eff is 202.6 repos and the top repo holds 1.0% of cases.
| option | plausible effect (source) | SE | MDE (2.8×SE) | 0.7× effect | MDE / effect | verdict |
|---|---|---|---|---|---|---|
| (a) | **0.103**: confirmatory S1 (same author ±3 d), the nearest measured analogue of a window outcome on this frame | 0.0146 (primary; conservative) | **0.041** | 0.072 | **0.40** | PASS |
| (a) | 0.103 | 0.0116 (S1 realized) | 0.033 | 0.072 | 0.32 | PASS |
| (a) conservative | 0.085 (E1 external D, the attenuated replication) | 0.0146 | 0.041 | 0.060 | 0.48 | PASS |
| (b) | 0.126: E3 new-test share among test-touching commits, sec 0.485/0.627 = 0.774 vs ctl 0.315/0.486 = 0.648 | ≈0.018 (0.0146 × √(3031/1900), conditional sample) | 0.052 | 0.088 | 0.41 | PASS |

**Events, not just cases:**
- (a): 3,031 cases / 374 repos / 12,510 controls. In-commit test events: 1,900 among cases and ≈ 6,080 among controls.
- (a): potential flips are anchors with y = 0, which is 1,131 cases. S1's already-seen totals imply ≈ 528 case flips and ≈ 2,655 control flips within ±3 days, so window events are in the thousands.
- (b): about 1,900 test-touching cases.

## Choice: (a)
- Both pass power. (a) is chosen on validity and feasibility.
- **(a) is fully offline.** It needs trees and commit metadata only, with `GIT_NO_LAZY_FETCH=1`, and it was checked offline on one cached clone in 0.13 s.
- **(a)'s main artifact is automatable.** A window can pick up unrelated test commits (author activity). An author-matched placebo window, 30–37 days before the anchor, measures that without labels.
- **(a) has a clean plausible effect.** It comes from S1, which was measured on the same frame.
- **(b) rejected.** The proxy whose plausible effect can be derived from E1/E3 (≥1 assertion added | test touch) mostly re-measures E3's D_new, because new tests carry assertions. A quality-distinct proxy, such as assertions per test or per edited test, has no E1/E3 basis for a plausible effect.
- **(b) also needs a labelled validity sample.** A multi-language assertion regex has to be checked on labels, and I cannot dispatch a labeller.
- **(b) may not be fully offline.** It needs blobs, which are local only for the commits E3 diffed.

**Screen call: PASS → PREREG (E4 follow-up window).**
