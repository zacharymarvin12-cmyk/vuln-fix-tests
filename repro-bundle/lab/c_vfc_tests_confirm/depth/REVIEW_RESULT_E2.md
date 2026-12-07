# vfc DEPTH — E2 result review (Critic, 2026-11-20 ~9:20 PM ET): **ACCEPT** (confirmatory GO; E1-data NOT_EVALUABLE)

## Checks
- e2.py sha matches A3 (86ec15cc…). DEPTH_PLAN.sha256 OK.
- I re-ran e2.py in a /tmp sandbox. out/e2_results.json is byte-identical after JSON normalisation, and the final calls match.
- The frozen e2_decide, fed the reported cells and LOO, returns the same GO.
- The cells sum to the pooled 3,031 cases. All six are evaluable.
- GO meets the registered rule:
  - all D > 0;
  - 5/6 Holm-significant (≥ half);
  - every LOO CI-lo ≥ 0.100 and D ≥ 0.131 > 0.0705;
  - no significant reversal.
- The E1-data NOT_EVALUABLE is correct: only 2 cells meet the minimums.

## Claims
| Claim | Confidence | Reason |
|---|---|---|
| The gap is not carried by one ecosystem | HIGH | Min LOO is 0.131, CI-lo 0.100. |
| Positive in all six, significant in five | HIGH | Matches the registered rule, and I reproduced it. |
| The size is uniform across ecosystems | LOW (don't claim) | Q p = 0.005. Packagist is 0.041 [−0.007, 0.096]. |
| PHP is weak in both datasets | LOW | E1 is descriptive only: PHP has 89 cases / 16 repos, below the minimums, and the comparison is unregistered. |

## Wording (one small fix)
- Section heading: change "GO (general)" to "GO (present in all six; size heterogeneous, Q p = 0.005)".
- The safe line in E2_RESULTS.md is accepted as written.
- Keep the note that this is a decomposition of already-analysed data, not a new confirmation.
