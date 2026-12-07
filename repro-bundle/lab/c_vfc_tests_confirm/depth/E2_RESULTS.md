# vfc DEPTH — E2 RESULTS (ecosystem / language breakdown). INTERNAL ONLY. Critic ACCEPT 9:04 PM ET Nov 20 (REVIEW_RESULT_E2.md).
Run Fri Nov 20 2026 ~9:06 PM ET, `e2.py` (AMENDMENTS A3), existing data only, no clones; wall ≈ 2 s, peak RSS 0.035 GB,
min MemAvailable 10.9 GB, off-lock, nice 19. DEPTH_PLAN.sha256 verified OK beforehand. Call from frozen `decide_depth.e2_decide`.
No CRITIC_CLEARED_E2 marker exists; Critic's E2 CLEAR in REVIEW_PLAN.md is the authority (no gate requires a marker).
Per Critic: E2 on the confirmatory data is a registered decomposition of already-analysed data, not a new confirmation.

## Confirmatory data by OSV ecosystem — call: **GO** (present in all six; size heterogeneous, Q p = 0.005)
"all 6 cells D > 0; Holm-significant in Go, Maven, Other, PyPI, npm" (5 of 6). Pooled 0.141 [0.1125, 0.1697], 3,031 / 374.
| Cell | D | 95% CI | cases / repos | Holm p | LOO pooled D without cell [CI] |
|---|---|---|---|---|---|
| Go | 0.160 | [0.106, 0.213] | 474 / 67 | < 0.0001 | 0.137 [0.106, 0.168] |
| Maven | 0.163 | [0.056, 0.251] | 376 / 56 | 0.0021 | 0.138 [0.109, 0.167] |
| Packagist | 0.041 | [−0.007, 0.096] | 571 / 55 | 0.122 | 0.164 [0.134, 0.195] |
| PyPI | 0.172 | [0.112, 0.238] | 752 / 82 | < 0.0001 | 0.131 [0.100, 0.161] |
| npm | 0.156 | [0.100, 0.210] | 649 / 79 | < 0.0001 | 0.137 [0.106, 0.170] |
| Other (NuGet+RubyGems+crates.io) | 0.173 | [0.097, 0.261] | 209 / 35 | 0.0001 | 0.139 [0.109, 0.168] |
- LOO: every leave-one-ecosystem-out D ≥ 0.131 with CI-lo ≥ 0.100 → not driven by any one ecosystem.
- Significant reversals: none. Cells failing minimums (150 cases, 25 repos): none (Other's members are not separately evaluable).
- Cochran Q = 16.75, df 5, p = 0.005 → heterogeneous (reported only; does not change the call). The outlier is Packagist
  (PHP), 0.041 [−0.007, 0.096]: the gap is weak or absent there.

## E1 (MoreFixes external) by language family — call: **NOT_EVALUABLE** (2 evaluable cells < 4; descriptive only)
| Cell | D | 95% CI | cases / repos | meets minimums |
|---|---|---|---|---|
| C/C++ | 0.080 | [0.021, 0.142] | 353 / 64 | yes (raw p 0.009) |
| Other (incl. missing language) | 0.105 | [−0.005, 0.215] | 214 / 38 | yes (raw p 0.062) |
| Python | 0.197 | [−0.014, 0.282] | 85 / 15 | no |
| JS/TS | 0.082 | [−0.046, 0.197] | 96 / 24 | no |
| PHP | −0.014 | [−0.035, 0.000] | 89 / 16 | no |
| Java/Kotlin | 0.043 | [−0.114, 0.195] | 51 / 16 | no |
| Go | 0.067 | [−0.095, 0.246] | 26 / 12 | no |
LOO (evaluable cells): without C/C++ 0.089 [0.026, 0.149]; without Other 0.080 [0.034, 0.124]. No Holm or Q computed (rule
returns NOT_EVALUABLE first). Descriptively, PHP is again the weakest cell, matching Packagist above — unregistered, not tested.

## Safe one-line claim
"Across six package ecosystems in 374 open-source repos, the higher rate at which OSV-recorded security fixes changed test files
in the same commit was positive in all six ecosystems (Holm-significant in five; 4 to 17 points), and removing any one ecosystem left the gap at
13–16 points; it was weakest in PHP/Packagist (4 points, CI −1 to 10) and the gap varied across ecosystems. This describes commit
practice, not test quality or cause."

Outputs: out/e2_results.json, logs/e2.stdout, logs/e1_e2_mem.json. Code: e2.py (sha256 in AMENDMENTS A3).
