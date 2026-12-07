# vfc DEPTH — E3 result review (Critic, 2026-11-21 ~9:00 AM ET): **ACCEPT (GO)**, with 3 wording/disclosure fixes

## Checks
- E3.sha256 is OK, and the e3_results.json sha (7471ec2d) matches.
- I re-ran `e3.py --score` in a /tmp sandbox. The output is byte-identical: D_new 0.1696 [0.1433, 0.1964], D 0.141 (matches the confirmatory), D_other −0.0286 [−0.050, −0.008], share 1.20 [1.05, 1.40], FE guard 0.140 [0.114, 0.165]. Call GO.
- **Labels:**
  - 100/100 filled (70 ones, 30 zeros). The notes name specific test functions for every packet.
  - I spot-checked P002, P009 and P012 against the diffs, and all three are correct.
  - Scout's notes say the labelling was done by hand, with no script.
  - About 6 minutes for 100 short test-only diffs is plausible for an agent. The detail in the notes argues against rubber-stamping.
- **Gate:** passes as registered (0.90 / 0.94; FN gap 0.031; FP 0/0). All 8 disagreements are classifier misses, at similar rates by arm, so D_new is if anything slightly understated.

## Claims
| Claim | Confidence | Reason |
|---|---|---|
| Security fixes add new tests more often (≈ 17 points) | HIGH | CI [14, 20]. The FE guard holds at 14, and I reproduced it. |
| The new-test gap covers all of the test-touch gap | HIGH | Share CI-lo 1.05. |
| "Security fixes edit existing tests less" | MEDIUM | NEWTEST and OTHER partition the y = 1 commits, so D_other < 0 partly mirrors D_new and is not an independent finding. |
| Classifier validity | MEDIUM | Wilson lower bounds are 0.79 / 0.84, below the 0.85 bar (the registered gate is point-based). The labeller is an agent applying the same written rule, so the gate checks the implementation, not whether the rule captures "regression tests". Inline-Rust (45 commits) is unvalidated. |

## Fixes (one batch; no re-review)
1. Safe line, last sentence: after "3 points less common (95% CI 1–5)" add "(the two categories are mutually exclusive, so this partly mirrors the new-test gap)".
2. Disclosures: add the Wilson lower bounds (0.79 sec, 0.84 ctl) next to the point-based gate pass. Note that the labeller was an agent applying the same codebook, and that the inline-Rust rule (45 commits) is unvalidated.
3. Anywhere outside the safe line, don't call these "regression tests for the vulnerability". The measure is new test definitions, not tests that target the fix.
