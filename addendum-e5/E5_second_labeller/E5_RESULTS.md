# E5 RESULTS: second blind labeller, independent codebook (vfc DEPTH_GAPS #5)
Analyst, 2026-11-25 EST. PREREG e1b5660e (A1 applied, Critic CLEARED). Every input is hashed in E5.sha256, in order: PREREG, code, dryrun, key, instructions, eligibility, packets, codebook, labels, guesses, adjudication map, adjudication labels. Scorer: `e5.py score` gives out/e5_results.json; supplements are in out/e5_blinding.json and out/e5_adjudication.json.

## Call: GO (pre-registered rule, section 5)
| Check | Value | Threshold | Pass |
|---|---|---|---|
| n labelled (sec/ctl) | 50 / 46 (4 U, all ctl) | ≥45 each | yes |
| Cohen's kappa, labeller vs classifier | **0.742 [0.556, 0.896]** | ≥0.60, CI-lo ≥0.40 | yes |
| D_new_corr | **0.192 [0.147, 0.241]** | CI-lo >0 | yes |
| FN gap (sec−ctl) | −0.004 (0.114 vs 0.118) | abs ≤0.15 | yes |
| FP gap | 0.000 (0 of 6 sec negatives, 0 of 12 ctl negatives) | abs ≤0.15 | yes |

Bootstrap: repo-cluster (75 repos), B 2000, seed 20261125. Undefined draws: 0 of 2000 for kappa, 0 of 2000 for D_corr.

**Secondary results:**
- PABAK is 0.813.
- Per-arm accuracy is 0.90 [0.79, 0.96] for sec and 0.91 [0.80, 0.97] for ctl.
- Per-arm kappa is 0.652 for sec and 0.796 for ctl.
- PPV is 1.00 in both arms (n 39 sec, 30 ctl).
- NPV is 0.545 for sec (n **11**) and 0.75 for ctl (n 16). The sec NPV rests on 11 packets, not the ~25 assumed at plan time.
- Classifier rules among the 100 packets: (a) 23, (b) 46, (c) 1, none 30.

## Disagreements (9 of 96, all classifier=0, labeller=1)
The labeller's own codebook rules account for all nine:
- R4, a new row in a case table or data provider, or a new `t.Run` subtest: 3, all sec (P031, P048, P035).
- R1/R12, a test style the patterns miss (QUnit.test, pytest-describe, a conditional runner): 5 (P034, P066, P011, P087, and P001 in sec).
- R5, a test split with added checks: 1 (P025, ctl).

So the main gap is that NEWTEST does not count added parametrised rows or subtests, together with a few runner idioms it doesn't recognise. The miss rate is the same in both arms (11% vs 12%).

## Adjudication (descriptive; Physical Systems, same codebook, blind, 9 disagreement packets mixed with 9 agreement packets)
- The adjudicator agreed with the labeller on 7 of the 9 disagreements (0.78 [0.45, 0.94]) and with the classifier on 2 (P001 and P031, both sec, both borderline).
- It matched the labeller on 9 of 9 agreement controls ([0.70, 1.00]).
- So most of the disagreements are classifier misses under this codebook, not labeller error.

## Blinding check (descriptive)
- The labeller identified the arm correctly in 46 of 50 sec packets (0.92 [0.81, 0.97]) and 42 of 50 ctl packets (0.84 [0.71, 0.92]). Confident guesses (confidence 3) leaned on vulnerability words visible in the test code, such as GHSA, XXE, SSRF and traversal.
- Blinding to arm therefore failed at the packet level. The E3 packets had the same view.
- Sensitivity check, excluding the 43 confident-correct packets (24 sec and 30 ctl remain): kappa 0.824 [0.641, 0.961], D_corr 0.179 [0.119, 0.242]. Both still pass the GO values, though n<45 would make this subset NOT_EVALUABLE as a primary.
- All errors run in the direction of classifier misses, at equal rates in both arms, so there is no sign that seeing the arm produced differential labelling (miss rates 11% vs 12%).

## Meaning for E3 (pre-registered, section 7)
- **The E3 GO and its safe line stand.** The line is: "added a new test about 17 points more often (48% vs 32%; 95% CI 14–20 points)".
- Replace the labeller disclosure with: "An independent agent labeller, writing its own codebook and blind to the classifier's labels (not to arm), agreed with the classifier (kappa 0.74, 95% CI 0.56–0.90). The classifier missed about 11–12% of new tests in both groups, mostly parametrised cases, and made no false positives among 69 classifier positives. Corrected for this, the gap is 19 points (95% CI 15–24, holding E3's classifications fixed)."
- Since the corrected gap is above the published 0.170, the published estimate is consistent with, and possibly slightly conservative relative to, the corrected one.
- I propose dropping nothing. The "accounts for all" condition (D_corr CI-lo ≥0.114) holds at 0.147.

## Limitations
- The truth comes from agents. Only the 9 disagreements were adjudicated, by one second agent, so agreement between two agents in the same lab may share priors.
- Blinding to arm failed at the packet level, as in E3. The test code itself names the vulnerability. Disclose this.
- Rule (c) (inline Rust) appeared once among the 100 packets and remains unvalidated. Test-path detection (y) is not validated, because packets show only test paths.
- D_corr CIs hold the E3 classifications fixed (E3's own sampling half-width is ±0.027) and use sec NPV n=11.
- The labeller reports using a scratch summary script in /tmp/e5, built only from the packets, and attests that it opened no other project files. This is not a breach under the PREREG; disclosed.
- The 4 U labels are all ctl (P032, P056, P064, P092: fixture-only or truncated packets).
- Cost: about 0.4 pt, $0. Nothing was made public.

## Critic result review (2026-11-25): ACCEPT GO with six wording fixes, F1-F6. F1-F5 are applied above. F6: the packet-hash recipe was moved to E5.sha256.log, so `sha256sum -c E5.sha256` passes.
