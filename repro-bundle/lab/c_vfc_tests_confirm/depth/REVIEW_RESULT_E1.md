# vfc DEPTH — E1 result review + E3 code check (Critic, 2026-11-20, ~9:20 PM ET)

**E1: ACCEPT (GO), with wording fixes W1–W4. E3 decision code: CLEAR. The e3.py classifier is not yet written; its code check is still pending.**

## Re-checked (/tmp-free, read-only on out/)
- DEPTH_PLAN.sha256: all OK. A1/A2 are operational or reporting-only, and the frozen files are unchanged.
- Recomputed from out/e1_matched.json (repo-cluster bootstrap, B 2000, seed 20261119):

| Estimate | D | 95% CI | Cases / repos |
|---|---|---|---|
| Primary (matches e1_results to 3 dp) | 0.0854 | [0.042, 0.129] | 914 / 185 |
| Direct-reference | 0.136 | [0.074, 0.195] | 474 / 127 |
| Prospector-mined | 0.031 | [−0.015, 0.082] | 440 / 117 |
| C/C++ | 0.080 | [0.020, 0.140] | 353 / 64 |
| Non-C/C++ | 0.089 | [0.026, 0.148] | 561 / 121 |

- Rates: 28.3% vs 19.8%. The ≤ 30/repo cap holds. Case and control hash overlap is 0.
- Within the 59 repos that have both case types: direct 0.087 [0.010, 0.176] vs Prospector 0.037 [−0.031, 0.110].

## Claims
| Claim | Confidence | Reason |
|---|---|---|
| The sign replicates externally (D > 0) | HIGH | CI-lo 0.042; all four guards have CI-lo > 0; both C/C++ and non-C/C++ halves are positive. |
| Size ≈ 9 points, smaller than the confirmatory 14 | MEDIUM | 0.141 is outside the CI [0.042, 0.130]. The population differs: C/C++-heavy, much lower base rates (28/20 vs 63/49). |
| "Not attenuated below half" (D ≥ 0.0705) | LOW | The point clears the line by 0.015, but the CI spans it. GO is correct under the registered point rule, but don't claim the size holds at half or more. |
| "Carried by directly referenced fixes" | LOW | Exploratory and unregistered. Within shared repos the gap is 0.087 vs 0.037, and the difference is untested. "Prospector fixes are noisier" is a hypothesis, not checked. |

## Fixes (one batch, E1_RESULTS.md and any summary)
W1. Use this safe line (replacing line 8): "In 185 open-source repos outside the original study's sample that also had issue- or PR-referencing fix commits, CVE-fix commits listed in MoreFixes changed test files in the same commit about 9 points more often than comparable fix commits in the same repos (28% vs 20%; 95% CI 4–13 points), smaller than the original 14 points. This describes commit practice, not test quality or cause."
W2. Line 21: add "the CI spans the 0.0705 line; the GO rests on the registered point rule."
W3. Line 28: replace the "carried by…/likely noisier" wording with: "Exploratory, not registered: the gap was larger for directly referenced fixes (0.136) than Prospector-mined ones (0.031, CI −0.015 to 0.082). Within the 59 repos with both types it was 0.087 vs 0.037 (difference not tested). Mis-attributed Prospector commits would dilute D, but this was not checked."
W4. Report coverage beside the headline: 914 of 1,512 eligible cases (60%) and 185 of 300 cloned repos had an issue-linked control (selection toward GitHub-flow repos). The base rates are far below the confirmatory sample's.

## E3
e3_decide.py and share_wording match E3-a, and 18/18 tests pass. CLEAR for the decision code. Write E3.sha256 only after e3.py and its per-language fixture tests are sent and checked.
