# MATCH — vfc paper v2 reproducibility check

Generated 2026-11-22 11:10 AM ET by `repro/check_match.py` (re-runnable; reads repro/out/*.json and the RESULTS files).

**Summary: 545 MATCH / 623 result tokens** (5 MISMATCH, 71 NOT_REPRODUCED, 2 UNSCRIPTED); 91 further tokens are constants, identifiers or dates (NOT_A_RESULT); 714 numeric tokens in total. Reproduced JSONs identical to the originals: **9 / 9**.

Precision rule: a token matches when a reproduced value (or 100× it, for % and points; sign-free for whole points) rounds to the printed token at the token's own number of decimals (half-up or half-even both accepted, since both are valid roundings of the stored value). Each line may only draw on the JSON subtrees named for it in `check_match.SPEC`.

## 1. Reproduced JSON vs original output (every numeric leaf)

| original | reproduced | numeric leaves | identical | whole JSON equal |
|---|---|---|---|---|
| `out/results.json` | `repro/out/results.json` | 99 | 99 | True |
| `out/gate0_results.json` | `repro/out/gate0_results.json` | 38 | 38 | True |
| `out/a5_results.json` | `repro/out/a5_results.json` | 33 | 33 | True |
| `depth/out/e1_results.json` | `repro/out/e1_results.json` | 93 | 93 | True |
| `depth/out/e1_report.json` | `repro/out/e1_report.json` | 15 | 15 | True |
| `depth/out/e1_headtree.json` | `repro/out/e1_headtree.json` | 7 | 7 | True |
| `depth/out/e2_results.json` | `repro/out/e2_results.json` | 144 | 144 | True |
| `depth/out/e3_results.json` | `repro/out/e3_results.json` | 42 | 42 | True |
| `depth/out/e3_disclosures.json` | `repro/out/e3_disclosures.json` | 50 | 50 | True |

## 2. MISMATCH, NOT_REPRODUCED and UNSCRIPTED (with cause)

| file:line | token | status | cause |
|---|---|---|---|
| RESULTS.md:6 | 20 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:6 | 2 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:6 | 0.05 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:31 | −0.139 | NOT_REPRODUCED | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | 0.555 | NOT_REPRODUCED | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | 0.416 | NOT_REPRODUCED | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | −0.077 | NOT_REPRODUCED | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | −0.128 | NOT_REPRODUCED | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | −0.029 | NOT_REPRODUCED | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:39 | 0 | MISMATCH | RESULTS.md over-statement: 1 of 120 main-gate packets is inline-only (L103, control arm; rule y=1 with no test path, yp=0; recomputed from the frozen packet draw a5.main_gate_items). Already an erratum in paper/NUMBER_CHECK.md; label and rule agree, so no estimate changes. |
| RESULTS.md:39 | 53 | MISMATCH | RESULTS.md miscount: labelling/labeller_notes.md has 67 + 51 template notes and 2 non-template notes (L060, L103), not 67 + 53. Logged as conflict C1 in paper/NUMBER_CHECK.md. |
| RESULTS.md:48 | 0.908 | MISMATCH | Rounding error in RESULTS.md: Clopper–Pearson lower bound 0.907487… rounds to 0.907 (reproduced value identical to out/a5_results.json). Logged as C6 in paper/NUMBER_CHECK.md; PAPER uses 0.907. |
| RESULTS.md:52 | 0 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 2.59 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 0 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 4,875 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 0.26 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 2.28 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:57 | 0 | MISMATCH | Same over-statement as §3: 1 inline-only main-gate packet (L103). |
| RESULTS.md:62 | 19 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 5 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 0.75 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 7.86 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 974 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 689 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:72 | 5 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 8 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 2026 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 11 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 18 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 2016 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| depth/E1_RESULTS.md:4 | 0.129 | MISMATCH | Critic's separate bootstrap recompute quoted in the header (REVIEW_RESULT_E1.md line 11); the registered e1_results.json hi is 0.1303 → 0.130, reproduced exactly. Already logged as conflict C7 in paper/NUMBER_CHECK.md |
| depth/E1_RESULTS.md:5 | 20 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:5 | 2026 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:5 | 960 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:7 | 10.5281 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| depth/E1_RESULTS.md:7 | 4.0 | NOT_REPRODUCED | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| depth/E1_RESULTS.md:27 | 0.40 | NOT_REPRODUCED | planning power screen (depth/out/power_depth.json) |
| depth/E1_RESULTS.md:27 | 0.0207 | NOT_REPRODUCED | planning power screen (depth/out/power_depth.json) |
| depth/E1_RESULTS.md:44 | 3.4 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:44 | 60 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:45 | 19 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:45 | 0.19 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:45 | 3.10 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 0.647 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 4.35 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 0.036 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 10.95 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 10 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 15 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 2 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 5 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 17 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 1 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 1 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 960 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:2 | 20 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:2 | 2026 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:2 | 2 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:2 | 0.035 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:3 | 10.9 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:3 | 19 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:45 | 14 | UNSCRIPTED | count produced by no script: Critic's read of the 100 E3 gate packets for security words; the word list was never recorded (REVIEW_PLAN.md gives only 'cve, xss, injection…'), so any script would be a new definition, not a reproduction |
| depth/E3_RESULTS.md:53 | 44 | UNSCRIPTED | count produced by no script: exploratory looser config-name match from an ad hoc run; its pattern was never recorded (only the strict CONF regex is in e3_disclose.py), so it cannot be re-run as written |
| depth/E3_RESULTS.md:68 | 19 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:68 | 1 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:68 | 2 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:68 | 1.5 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 87 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 44 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 144 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 45 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 0.12 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 8.89 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 9.11 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 7.78 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:72 | 0827 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:72 | -0828 | NOT_REPRODUCED | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |

## 3. Paper (paper/PAPER.md)

- `paper/check_numbers.py` re-run unchanged against the REPRODUCED JSONs (wrapper `stages/paper_check.py`, output `repro/out/paper_NUMBER_CHECK.md`): exit 0; its internal asserts on rounded values all pass; its claim table reports 389 MATCH / 0 MISMATCH / 0 other claims. Caveat: that script hard-codes most claim statuses as MATCH (default argument of `add()`); only its `assert` lines and the token whitelist actually compute, so its count is not an independent check.
- Independent sweep (weak: any reproduced value, not line-specific): 985 of 1149 PAPER.md numeric tokens (excluding integers < 10) equal some reproduced value at printed precision; 164 do not (run facts, dates, first-study, prior-art and citation numbers; list in match.json `paper_sweep`). Because all reproduced JSONs are identical to the originals the paper was checked against, every paper number traced to those JSONs is reproduced.

## 4. Every token

| file:line | token | status | reproduced | JSON path / reason |
|---|---|---|---|---|
| RESULTS.md:1 | 2026 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:1 | 11 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:1 | 20 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:3 | 0.1410 | MATCH | 0.141 | results>decision>reason><str> |
| RESULTS.md:3 | 0.1125 | MATCH | 0.1125 | results>decision>reason><str> |
| RESULTS.md:3 | 0 | MATCH | 0.0 | results>decision>reason><str> |
| RESULTS.md:4 | 450 | MATCH | 450 | derived>main>clone_ok |
| RESULTS.md:4 | 427 | MATCH | 427 | derived>main>repos_with_case |
| RESULTS.md:4 | 1 | NOT_A_RESULT |  | registered constant: "≥ 1 case" |
| RESULTS.md:4 | 374 | MATCH | 374 | results>primary_D_issue_linked>n_repos |
| RESULTS.md:4 | 0.141 | MATCH | 0.141 | results>primary_D_issue_linked>D |
| RESULTS.md:4 | 0.113 | MATCH | 0.1125 | results>primary_D_issue_linked>lo |
| RESULTS.md:4 | 0.170 | MATCH | 0.1697 | results>primary_D_issue_linked>hi |
| RESULTS.md:4 | 2000 | NOT_A_RESULT |  | registered constant: bootstrap B |
| RESULTS.md:4 | 20261119 | NOT_A_RESULT |  | registered constant: seed |
| RESULTS.md:4 | 3,031 | MATCH | 3031 | results>primary_D_issue_linked>n_cases |
| RESULTS.md:4 | 0.627 | MATCH | 0.6269 | results>primary_D_issue_linked>p_sec |
| RESULTS.md:4 | 0.486 | MATCH | 0.4858 | results>primary_D_issue_linked>p_ctl |
| RESULTS.md:6 | 20 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:6 | 2 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:6 | 0.05 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:9 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| RESULTS.md:11 | 0.141 | MATCH | 0.141 | results>primary_D_issue_linked>D |
| RESULTS.md:11 | 0.113 | MATCH | 0.1125 | results>primary_D_issue_linked>lo |
| RESULTS.md:11 | 0.170 | MATCH | 0.1697 | results>primary_D_issue_linked>hi |
| RESULTS.md:11 | 3,031 | MATCH | 3031 | results>primary_D_issue_linked>n_cases |
| RESULTS.md:11 | 374 | MATCH | 374 | results>primary_D_issue_linked>n_repos |
| RESULTS.md:11 | 0.627 | MATCH | 0.6269 | results>primary_D_issue_linked>p_sec |
| RESULTS.md:11 | 0.486 | MATCH | 0.4858 | results>primary_D_issue_linked>p_ctl |
| RESULTS.md:12 | 3 | NOT_A_RESULT |  | registered constant: ±3-day window |
| RESULTS.md:12 | 0.103 | MATCH | 0.1031 | results>guards>S1_author_3day_window>D |
| RESULTS.md:12 | 0.080 | MATCH | 0.0804 | results>guards>S1_author_3day_window>lo |
| RESULTS.md:12 | 0.126 | MATCH | 0.1257 | results>guards>S1_author_3day_window>hi |
| RESULTS.md:12 | 3,031 | MATCH | 3031 | results>guards>S1_author_3day_window>n_cases |
| RESULTS.md:12 | 374 | MATCH | 374 | results>guards>S1_author_3day_window>n_repos |
| RESULTS.md:12 | 0.801 | MATCH | 0.8011 | results>guards>S1_author_3day_window>p_sec |
| RESULTS.md:12 | 0.698 | MATCH | 0.698 | results>guards>S1_author_3day_window>p_ctl |
| RESULTS.md:13 | 5 | NOT_A_RESULT |  | registered constant: top-5 definition |
| RESULTS.md:13 | 0.148 | MATCH | 0.1475 | results>guards>S3_leave_top5_repos>D |
| RESULTS.md:13 | 0.120 | MATCH | 0.1203 | results>guards>S3_leave_top5_repos>lo |
| RESULTS.md:13 | 0.175 | MATCH | 0.1745 | results>guards>S3_leave_top5_repos>hi |
| RESULTS.md:13 | 2,893 | MATCH | 2893 | results>guards>S3_leave_top5_repos>n_cases |
| RESULTS.md:13 | 369 | MATCH | 369 | results>guards>S3_leave_top5_repos>n_repos |
| RESULTS.md:13 | 0.639 | MATCH | 0.6388 | results>guards>S3_leave_top5_repos>p_sec |
| RESULTS.md:13 | 0.491 | MATCH | 0.4913 | results>guards>S3_leave_top5_repos>p_ctl |
| RESULTS.md:14 | 0.152 | MATCH | 0.1524 | results>guards>S4_repo_equal_weight>D |
| RESULTS.md:14 | 0.119 | MATCH | 0.1193 | results>guards>S4_repo_equal_weight>lo |
| RESULTS.md:14 | 0.185 | MATCH | 0.1848 | results>guards>S4_repo_equal_weight>hi |
| RESULTS.md:14 | 374 | MATCH | 374 | results>guards>S4_repo_equal_weight>n_repos |
| RESULTS.md:16 | 0.015 | NOT_A_RESULT |  | registered constant: guard minimum point |
| RESULTS.md:16 | 0 | NOT_A_RESULT |  | registered constant: CI-lo > 0 |
| RESULTS.md:16 | 0.141 | MATCH | 0.141 | results>primary_D_issue_linked>D |
| RESULTS.md:16 | 0.103 | MATCH | 0.1031 | results>guards>S1_author_3day_window>D |
| RESULTS.md:19 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| RESULTS.md:21 | 0.187 | MATCH | 0.187 | results>descriptive>D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)>D |
| RESULTS.md:21 | 0.162 | MATCH | 0.1615 | results>descriptive>D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)>lo |
| RESULTS.md:21 | 0.213 | MATCH | 0.2132 | results>descriptive>D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)>hi |
| RESULTS.md:21 | 3,752 | MATCH | 3752 | results>descriptive>D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)>n_cases |
| RESULTS.md:21 | 427 | MATCH | 427 | results>descriptive>D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)>n_repos |
| RESULTS.md:22 | 0.142 | MATCH | 0.1423 | results>descriptive>D_S2filter_v2rule (first-study S2 construction)>D |
| RESULTS.md:22 | 0.112 | MATCH | 0.1117 | results>descriptive>D_S2filter_v2rule (first-study S2 construction)>lo |
| RESULTS.md:22 | 0.172 | MATCH | 0.1715 | results>descriptive>D_S2filter_v2rule (first-study S2 construction)>hi |
| RESULTS.md:22 | 2,629 | MATCH | 2629 | results>descriptive>D_S2filter_v2rule (first-study S2 construction)>n_cases |
| RESULTS.md:22 | 356 | MATCH | 356 | results>descriptive>D_S2filter_v2rule (first-study S2 construction)>n_repos |
| RESULTS.md:23 | 0.144 | MATCH | 0.1437 | results>descriptive>D_issue_linked_v1rule (first-study path rule, no inline)>D |
| RESULTS.md:23 | 0.115 | MATCH | 0.1149 | results>descriptive>D_issue_linked_v1rule (first-study path rule, no inline)>lo |
| RESULTS.md:23 | 0.173 | MATCH | 0.173 | results>descriptive>D_issue_linked_v1rule (first-study path rule, no inline)>hi |
| RESULTS.md:23 | 3,031 | MATCH | 3031 | results>descriptive>D_issue_linked_v1rule (first-study path rule, no inline)>n_cases |
| RESULTS.md:23 | 374 | MATCH | 374 | results>descriptive>D_issue_linked_v1rule (first-study path rule, no inline)>n_repos |
| RESULTS.md:24 | 0.141 | MATCH | 0.1409 | results>descriptive>D_issue_linked_pathv2_no_inline>D |
| RESULTS.md:24 | 0.112 | MATCH | 0.112 | results>descriptive>D_issue_linked_pathv2_no_inline>lo |
| RESULTS.md:24 | 0.170 | MATCH | 0.1696 | results>descriptive>D_issue_linked_pathv2_no_inline>hi |
| RESULTS.md:24 | 3,031 | MATCH | 3031 | results>descriptive>D_issue_linked_pathv2_no_inline>n_cases |
| RESULTS.md:24 | 374 | MATCH | 374 | results>descriptive>D_issue_linked_pathv2_no_inline>n_repos |
| RESULTS.md:25 | 0.151 | MATCH | 0.1508 | results>descriptive>D_issue_linked_osv_FIX_type_cases>D |
| RESULTS.md:25 | 0.093 | MATCH | 0.0926 | results>descriptive>D_issue_linked_osv_FIX_type_cases>lo |
| RESULTS.md:25 | 0.208 | MATCH | 0.2077 | results>descriptive>D_issue_linked_osv_FIX_type_cases>hi |
| RESULTS.md:25 | 541 | MATCH | 541 | results>descriptive>D_issue_linked_osv_FIX_type_cases>n_cases |
| RESULTS.md:25 | 111 | MATCH | 111 | results>descriptive>D_issue_linked_osv_FIX_type_cases>n_repos |
| RESULTS.md:26 | 0.138 | MATCH | 0.1381 | results>descriptive>D_issue_linked_nonmerge_cases>D |
| RESULTS.md:26 | 0.110 | MATCH | 0.1095 | results>descriptive>D_issue_linked_nonmerge_cases>lo |
| RESULTS.md:26 | 0.168 | MATCH | 0.1675 | results>descriptive>D_issue_linked_nonmerge_cases>hi |
| RESULTS.md:26 | 2,870 | MATCH | 2870 | results>descriptive>D_issue_linked_nonmerge_cases>n_cases |
| RESULTS.md:26 | 364 | MATCH | 364 | results>descriptive>D_issue_linked_nonmerge_cases>n_repos |
| RESULTS.md:27 | 1 | MATCH | 1.0 | results>label_gate>se_sec |
| RESULTS.md:27 | 0.141 | MATCH | 0.1411 | results>descriptive>D_corrected_rogan_gladen (50-60 item Se/Sp; sanity only) |
| RESULTS.md:29 | 0.144 | MATCH | 0.1437 | results>descriptive>D_issue_linked_v1rule (first-study path rule, no inline)>D |
| RESULTS.md:29 | 0.141 | MATCH | 0.1409 | results>descriptive>D_issue_linked_pathv2_no_inline>D |
| RESULTS.md:29 | 0.141 | MATCH | 0.1409 | results>descriptive>D_issue_linked_pathv2_no_inline>D |
| RESULTS.md:29 | 17 | MATCH | 17 | results>descriptive>inline_rule_flips_0_to_1>sec |
| RESULTS.md:29 | 41 | MATCH | 41 | results>descriptive>inline_rule_flips_0_to_1>ctl_issue |
| RESULTS.md:29 | 0 | NOT_A_RESULT |  | registered constant: flip 0→1 |
| RESULTS.md:29 | 1 | NOT_A_RESULT |  | registered constant: flip 0→1 |
| RESULTS.md:30 | 0.0146 | MATCH | 0.0146 | results>descriptive>realized_SE_primary |
| RESULTS.md:30 | 0.0169 | MATCH | 0.0169 | results>descriptive>screen_SE_projection |
| RESULTS.md:31 | −0.139 | NOT_REPRODUCED |  | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | 0.555 | NOT_REPRODUCED |  | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | 0.416 | NOT_REPRODUCED |  | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | −0.077 | NOT_REPRODUCED |  | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | −0.128 | NOT_REPRODUCED |  | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | −0.029 | NOT_REPRODUCED |  | first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope |
| RESULTS.md:31 | 0.187 | MATCH | 0.187 | results>descriptive>D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)>D |
| RESULTS.md:31 | 0.142 | MATCH | 0.1423 | results>descriptive>D_S2filter_v2rule (first-study S2 construction)>D |
| RESULTS.md:34 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| RESULTS.md:34 | 0 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:34 | 1 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:34 | 1 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:34 | 0 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:36 | 60 | MATCH | 60 | derived>main>label_gate>sec>acc>0 |
| RESULTS.md:36 | 60 | MATCH | 60 | derived>main>label_gate>sec>acc>0 |
| RESULTS.md:36 | 60 | MATCH | 60 | derived>main>label_gate>sec>acc>0 |
| RESULTS.md:36 | 1.000 | MATCH | 1.0 | derived>main>label_gate>sec>acc>3 |
| RESULTS.md:36 | 0.940 | MATCH | 0.9398281469657729 | derived>main>label_gate>sec>acc>2 |
| RESULTS.md:36 | 1.000 | MATCH | 1.0 | derived>main>label_gate>sec>acc>3 |
| RESULTS.md:36 | 0 | MATCH | 0 | derived>main>label_gate>sec>fn>0 |
| RESULTS.md:36 | 42 | MATCH | 42 | derived>main>label_gate>sec>fn>1 |
| RESULTS.md:36 | 0 | MATCH | 0 | derived>main>label_gate>sec>fn>0 |
| RESULTS.md:36 | 0 | MATCH | 0 | derived>main>label_gate>sec>fn>0 |
| RESULTS.md:36 | 0.084 | MATCH | 0.08379879207691124 | derived>main>label_gate>sec>fn>3 |
| RESULTS.md:36 | 0 | MATCH | 0 | derived>main>label_gate>sec>fn>0 |
| RESULTS.md:36 | 18 | MATCH | 18 | derived>main>label_gate>sec>fp>1 |
| RESULTS.md:36 | 0 | MATCH | 0 | derived>main>label_gate>sec>fn>0 |
| RESULTS.md:36 | 0 | MATCH | 0 | derived>main>label_gate>sec>fn>0 |
| RESULTS.md:36 | 0.176 | MATCH | 0.17587922593328437 | derived>main>label_gate>sec>fp>3 |
| RESULTS.md:37 | 60 | MATCH | 60 | derived>main>label_gate>ctl>acc>0 |
| RESULTS.md:37 | 60 | MATCH | 60 | derived>main>label_gate>ctl>acc>0 |
| RESULTS.md:37 | 60 | MATCH | 60 | derived>main>label_gate>ctl>acc>0 |
| RESULTS.md:37 | 1.000 | MATCH | 1.0 | derived>main>label_gate>ctl>acc>3 |
| RESULTS.md:37 | 0.940 | MATCH | 0.9398281469657729 | derived>main>label_gate>ctl>acc>2 |
| RESULTS.md:37 | 1.000 | MATCH | 1.0 | derived>main>label_gate>ctl>acc>3 |
| RESULTS.md:37 | 0 | MATCH | 0 | derived>main>label_gate>ctl>fn>0 |
| RESULTS.md:37 | 26 | MATCH | 26 | derived>main>label_gate>ctl>fn>1 |
| RESULTS.md:37 | 0 | MATCH | 0 | derived>main>label_gate>ctl>fn>0 |
| RESULTS.md:37 | 0 | MATCH | 0 | derived>main>label_gate>ctl>fn>0 |
| RESULTS.md:37 | 0.129 | MATCH | 0.12872892362858793 | derived>main>label_gate>ctl>fn>3 |
| RESULTS.md:37 | 0 | MATCH | 0 | derived>main>label_gate>ctl>fn>0 |
| RESULTS.md:37 | 34 | MATCH | 34 | derived>main>label_gate>ctl>fp>1 |
| RESULTS.md:37 | 0 | MATCH | 0 | derived>main>label_gate>ctl>fn>0 |
| RESULTS.md:37 | 0 | MATCH | 0 | derived>main>label_gate>ctl>fn>0 |
| RESULTS.md:37 | 0.102 | MATCH | 0.10151455559221921 | derived>main>label_gate>ctl>fp>3 |
| RESULTS.md:38 | 0.000 | MATCH | 0.0 | results>label_gate>fn_gap |
| RESULTS.md:38 | 0.000 | MATCH | 0.0 | results>label_gate>fn_gap |
| RESULTS.md:38 | 0.10 | NOT_A_RESULT |  | registered constant: gap limit |
| RESULTS.md:39 | 0 | MISMATCH |  | RESULTS.md over-statement: 1 of 120 main-gate packets is inline-only (L103, control arm; rule y=1 with no test path, yp=0; recomputed from the frozen packet draw a5.main_gate_items). Already an erratum in paper/NUMBER_CHECK.md; label and rule agree, so no estimate changes. |
| RESULTS.md:39 | 120 | MATCH | 120 | derived>main>gate_packets |
| RESULTS.md:39 | 120 | MATCH | 120 | derived>main>gate_packets |
| RESULTS.md:39 | 67 | MATCH | 67 | derived>main>notes_template_test |
| RESULTS.md:39 | 53 | MISMATCH |  | RESULTS.md miscount: labelling/labeller_notes.md has 67 + 51 template notes and 2 non-template notes (L060, L103), not 67 + 53. Logged as conflict C1 in paper/NUMBER_CHECK.md. |
| RESULTS.md:39 | 120 | MATCH | 120 | derived>main>gate_packets |
| RESULTS.md:39 | 120 | MATCH | 120 | derived>main>gate_packets |
| RESULTS.md:39 | 38 | MATCH | 38 | derived>a5>n_labels_1 |
| RESULTS.md:39 | 1 | NOT_A_RESULT |  | registered constant: label value 1 |
| RESULTS.md:42 | 13,384 | MATCH | 13384 | derived>a5>pool_yp0_commits |
| RESULTS.md:42 | 82 | MATCH | 82 | a5_candidates>inline_only_candidates_total |
| RESULTS.md:42 | 30 | MATCH | 30 | derived>a5>inline_selected |
| RESULTS.md:42 | 20261120 | NOT_A_RESULT |  | registered constant: A5 seed |
| RESULTS.md:42 | 8 | MATCH | 8 | derived>a5>truncated |
| RESULTS.md:42 | 5,000 | NOT_A_RESULT |  | registered constant: packet line cap |
| RESULTS.md:42 | 3 | MATCH | 3 | derived>a5>still_truncated |
| RESULTS.md:42 | 38 | MATCH | 38 | derived>a5>packets |
| RESULTS.md:44 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| RESULTS.md:44 | 1 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:44 | 0 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:44 | 0 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:44 | 1 | NOT_A_RESULT |  | heading / label / date line |
| RESULTS.md:46 | 30 | MATCH | 30 | a5_results>inline_only>agree |
| RESULTS.md:46 | 30 | MATCH | 30 | a5_results>inline_only>agree |
| RESULTS.md:46 | 1.00 | MATCH | 1.0 | a5_results>inline_only>agreement |
| RESULTS.md:46 | 0.884 | MATCH | 0.8842966917779722 | a5_results>inline_only>cp95>0 |
| RESULTS.md:46 | 1.000 | MATCH | 1.0 | a5_results>inline_only>agreement |
| RESULTS.md:46 | 0 | MATCH | 0 | a5_results>inline_only>rule1_label0 |
| RESULTS.md:46 | 0 | MATCH | 0 | a5_results>inline_only>rule1_label0 |
| RESULTS.md:47 | 8 | MATCH | 8 | a5_results>truncated>agree |
| RESULTS.md:47 | 8 | MATCH | 8 | a5_results>truncated>agree |
| RESULTS.md:47 | 1.00 | MATCH | 1.0 | a5_results>truncated>agreement |
| RESULTS.md:47 | 0.631 | MATCH | 0.6305833524471807 | a5_results>truncated>cp95>0 |
| RESULTS.md:47 | 1.000 | MATCH | 1.0 | a5_results>truncated>agreement |
| RESULTS.md:47 | 0 | MATCH | 0 | a5_results>truncated>rule1_label0 |
| RESULTS.md:47 | 0 | MATCH | 0 | a5_results>truncated>rule1_label0 |
| RESULTS.md:48 | 38 | MATCH | 38 | a5_results>all>agree |
| RESULTS.md:48 | 38 | MATCH | 38 | a5_results>all>agree |
| RESULTS.md:48 | 1.00 | MATCH | 1.0 | a5_results>all>agreement |
| RESULTS.md:48 | 0.908 | MISMATCH |  | Rounding error in RESULTS.md: Clopper–Pearson lower bound 0.907487… rounds to 0.907 (reproduced value identical to out/a5_results.json). Logged as C6 in paper/NUMBER_CHECK.md; PAPER uses 0.907. |
| RESULTS.md:48 | 1.000 | MATCH | 1.0 | a5_results>all>agreement |
| RESULTS.md:48 | 0 | MATCH | 0 | a5_results>all>rule1_label0 |
| RESULTS.md:48 | 0 | MATCH | 0 | a5_results>all>rule1_label0 |
| RESULTS.md:49 | 38 | MATCH | 38 | derived>a5>packets |
| RESULTS.md:49 | 1 | NOT_A_RESULT |  | registered constant: label value 1 |
| RESULTS.md:49 | 8 | MATCH | 8 | derived>a5>truncated |
| RESULTS.md:49 | 30 | MATCH | 30 | derived>a5>inline_selected |
| RESULTS.md:52 | 374 | MATCH | 374 | gate0_results>fe_lpm>n_repos |
| RESULTS.md:52 | 15,541 | MATCH | 15541 | gate0_results>fe_lpm>n_rows |
| RESULTS.md:52 | 0.112 | MATCH | 0.1122 | gate0_results>fe_lpm>D |
| RESULTS.md:52 | 0.086 | MATCH | 0.0855 | gate0_results>fe_lpm>lo |
| RESULTS.md:52 | 0.140 | MATCH | 0.14 | gate0_results>fe_lpm>hi |
| RESULTS.md:52 | 0.80 | MATCH | 0.7957446808510639 | derived>main>gate0_fe_over_primary |
| RESULTS.md:52 | 0.141 | MATCH | 0.141 | gate0_results>D_primary |
| RESULTS.md:52 | 0.102 | MATCH | 0.1021 | gate0_results>size_matched>D |
| RESULTS.md:52 | 0.069 | MATCH | 0.0686 | gate0_results>size_matched>lo |
| RESULTS.md:52 | 0.135 | MATCH | 0.1348 | gate0_results>size_matched>hi |
| RESULTS.md:52 | 1,674 | MATCH | 1674 | gate0_results>size_matched>n_cases |
| RESULTS.md:52 | 319 | MATCH | 319 | gate0_results>size_matched>n_repos |
| RESULTS.md:52 | 55 | MATCH | 55.229297261629824 | derived>main>gate0_legA_case_share_pct |
| RESULTS.md:52 | 3,031 | MATCH | 3031 | gate0_results>descriptive>cases_primary |
| RESULTS.md:52 | 0.72 | MATCH | 0.724113475177305 | derived>main>gate0_size_over_primary |
| RESULTS.md:52 | 0.5 | NOT_A_RESULT |  | registered constant: GATE0 shrink line 0.5 |
| RESULTS.md:52 | 0.141 | MATCH | 0.141 | gate0_results>D_primary |
| RESULTS.md:52 | 0.0705 | MATCH | 0.0705 | derived>main>gate0_threshold |
| RESULTS.md:52 | 0 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 0.0705 | MATCH | 0.0705 | derived>main>gate0_threshold |
| RESULTS.md:52 | 0.116 | MATCH | 0.1157 | gate0_results>descriptive>size_matched_adjacent_bin>D |
| RESULTS.md:52 | 0.088 | MATCH | 0.088 | gate0_results>descriptive>size_matched_adjacent_bin>lo |
| RESULTS.md:52 | 0.143 | MATCH | 0.1433 | gate0_results>descriptive>size_matched_adjacent_bin>hi |
| RESULTS.md:52 | 2,606 | MATCH | 2606 | gate0_results>descriptive>size_matched_adjacent_bin>n_cases |
| RESULTS.md:52 | 354 | MATCH | 354 | gate0_results>descriptive>size_matched_adjacent_bin>n_repos |
| RESULTS.md:52 | 0.109 | MATCH | 0.1089 | gate0_results>descriptive>size_matched_repo_equal_avg |
| RESULTS.md:52 | 20 | MATCH | 20.425531914893615 | derived>main>gate0_size_account_pct_low |
| RESULTS.md:52 | 28 | MATCH | 27.588652482269506 | derived>main>gate0_size_account_pct_high |
| RESULTS.md:52 | 55 | MATCH | 55.229297261629824 | derived>main>gate0_legA_case_share_pct |
| RESULTS.md:52 | 2.59 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 0 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 4,875 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 0.26 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:52 | 2.28 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:55 | 1 | MATCH | 1 | derived>main>clone_failed |
| RESULTS.md:55 | 451 | MATCH | 451 | derived>main>clone_attempted |
| RESULTS.md:55 | 0 | MATCH | 0 | derived>main>clone_timeout |
| RESULTS.md:55 | 0 | MATCH | 0 | derived>main>clone_timeout |
| RESULTS.md:55 | 0.2 | MATCH | 0.22172949002217296 | derived>main>clone_fail_pct |
| RESULTS.md:55 | 33 | NOT_A_RESULT |  | registered constant: plan threshold ~33% |
| RESULTS.md:55 | 0 | MATCH | 0 | derived>main>clone_timeout |
| RESULTS.md:55 | 299 | NOT_A_RESULT |  | registered constant: plan positions 0–299 |
| RESULTS.md:55 | 100 | NOT_A_RESULT |  | registered constant: plan f > 100 |
| RESULTS.md:56 | 721 | MATCH | 721 | derived>main>cases_without_issue_control |
| RESULTS.md:56 | 3,752 | MATCH | 3752 | derived>main>cases_total |
| RESULTS.md:56 | 19.2 | MATCH | 19.21641791044776 | derived>main>share_without_issue_control_pct |
| RESULTS.md:56 | 53 | MATCH | 53 | derived>main>repos_only_without_issue_control |
| RESULTS.md:56 | 427 | MATCH | 427 | derived>main>repos_with_case |
| RESULTS.md:56 | 374 | MATCH | 374 | results>primary_D_issue_linked>n_repos |
| RESULTS.md:56 | 0.638 | MATCH | 0.6380027739251041 | derived>main>p_test_sec_dropped |
| RESULTS.md:56 | 721 | MATCH | 721 | derived>main>cases_without_issue_control |
| RESULTS.md:56 | 0.627 | MATCH | 0.626855823160673 | derived>main>p_test_sec_kept |
| RESULTS.md:56 | 3,031 | MATCH | 3031 | results>primary_D_issue_linked>n_cases |
| RESULTS.md:57 | 0 | MISMATCH |  | Same over-statement as §3: 1 inline-only main-gate packet (L103). |
| RESULTS.md:62 | 19 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 5 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 0.75 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 7.86 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 974 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:62 | 689 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| RESULTS.md:65 | 7,159 | MATCH | 7159 | derived>integrity>amendments_prefix_bytes_if_sha_ok |
| RESULTS.md:65 | 7159 | MATCH | 7159 | derived>integrity>amendments_prefix_bytes_if_sha_ok |
| RESULTS.md:65 | 20 | NOT_A_RESULT |  | date / timestamp / version label |
| RESULTS.md:71 | 180 | NOT_A_RESULT |  | registered constant: ±180-day matching window |
| RESULTS.md:72 | 5 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 8 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 2026 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 11 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 18 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:72 | 2016 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| RESULTS.md:76 | 0 | NOT_A_RESULT |  | registered constant: "toward 0" |
| RESULTS.md:79 | 20 | NOT_A_RESULT |  | date / timestamp / version label |
| RESULTS.md:79 | 374 | MATCH | 374 | results>primary_D_issue_linked>n_repos |
| RESULTS.md:79 | 14 | MATCH | 0.141 | results>primary_D_issue_linked>D |
| RESULTS.md:79 | 63 | MATCH | 0.6269 | results>primary_D_issue_linked>p_sec |
| RESULTS.md:79 | 49 | MATCH | 0.4858 | results>primary_D_issue_linked>p_ctl |
| RESULTS.md:79 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| RESULTS.md:79 | 11 | MATCH | 0.1125 | results>primary_D_issue_linked>lo |
| RESULTS.md:79 | 17 | MATCH | 0.1697 | results>primary_D_issue_linked>hi |
| depth/E1_RESULTS.md:2 | 20 | NOT_A_RESULT |  | heading / label / date line |
| depth/E1_RESULTS.md:2 | 2026 | NOT_A_RESULT |  | heading / label / date line |
| depth/E1_RESULTS.md:3 | 9 | MATCH | 0.0854 | e1_results>primary_D_issue_linked>D |
| depth/E1_RESULTS.md:3 | 14 | MATCH | 0.141 | results>primary_D_issue_linked>D |
| depth/E1_RESULTS.md:3 | 0.0705 | NOT_A_RESULT |  | registered constant: E1 kill line 0.5 × 0.141 |
| depth/E1_RESULTS.md:4 | 0.0854 | MATCH | 0.0854 | e1_results>primary_D_issue_linked>D |
| depth/E1_RESULTS.md:4 | 0.042 | MATCH | 0.0416 | e1_results>primary_D_issue_linked>lo |
| depth/E1_RESULTS.md:4 | 0.129 | MISMATCH |  | Critic's separate bootstrap recompute quoted in the header (REVIEW_RESULT_E1.md line 11); the registered e1_results.json hi is 0.1303 → 0.130, reproduced exactly. Already logged as conflict C7 in paper/NUMBER_CHECK.md |
| depth/E1_RESULTS.md:4 | 914 | MATCH | 914 | e1_results>primary_D_issue_linked>n_cases |
| depth/E1_RESULTS.md:4 | 185 | MATCH | 185 | e1_results>primary_D_issue_linked>n_repos |
| depth/E1_RESULTS.md:5 | 20 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:5 | 2026 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:5 | 960 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:7 | 10.5281 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| depth/E1_RESULTS.md:7 | 4.0 | NOT_REPRODUCED |  | sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result |
| depth/E1_RESULTS.md:9 | 0.0854 | MATCH | 0.0854 | e1_results>decision>reason><str> |
| depth/E1_RESULTS.md:9 | 0.0416 | MATCH | 0.0416 | e1_results>decision>reason><str> |
| depth/E1_RESULTS.md:9 | 0.1303 | MATCH | 0.1303 | e1_results>decision>reason><str> |
| depth/E1_RESULTS.md:9 | 0.0705 | NOT_A_RESULT |  | registered constant: E1 kill line |
| depth/E1_RESULTS.md:9 | 0 | MATCH | 0.0 | e1_results>decision>reason><str> |
| depth/E1_RESULTS.md:11 | 185 | MATCH | 185 | e1_results>primary_D_issue_linked>n_repos |
| depth/E1_RESULTS.md:11 | 9 | MATCH | 0.0854 | e1_results>primary_D_issue_linked>D |
| depth/E1_RESULTS.md:11 | 28 | MATCH | 0.2834 | e1_results>primary_D_issue_linked>p_sec |
| depth/E1_RESULTS.md:11 | 20 | MATCH | 0.198 | e1_results>primary_D_issue_linked>p_ctl |
| depth/E1_RESULTS.md:11 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E1_RESULTS.md:11 | 4 | MATCH | 0.0416 | e1_results>primary_D_issue_linked>lo |
| depth/E1_RESULTS.md:11 | 13 | MATCH | 0.1303 | e1_results>primary_D_issue_linked>hi |
| depth/E1_RESULTS.md:11 | 14 | MATCH | 0.141 | results>primary_D_issue_linked>D |
| depth/E1_RESULTS.md:13 | 2000 | NOT_A_RESULT |  | registered constant: bootstrap B |
| depth/E1_RESULTS.md:13 | 20261119 | NOT_A_RESULT |  | registered constant: seed |
| depth/E1_RESULTS.md:14 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E1_RESULTS.md:16 | 0.0854 | MATCH | 0.0854 | e1_results>primary_D_issue_linked>D |
| depth/E1_RESULTS.md:16 | 0.0416 | MATCH | 0.0416 | e1_results>primary_D_issue_linked>lo |
| depth/E1_RESULTS.md:16 | 0.1303 | MATCH | 0.1303 | e1_results>primary_D_issue_linked>hi |
| depth/E1_RESULTS.md:16 | 914 | MATCH | 914 | e1_results>primary_D_issue_linked>n_cases |
| depth/E1_RESULTS.md:16 | 185 | MATCH | 185 | e1_results>primary_D_issue_linked>n_repos |
| depth/E1_RESULTS.md:16 | 0.283 | MATCH | 0.2834 | e1_results>primary_D_issue_linked>p_sec |
| depth/E1_RESULTS.md:16 | 0.198 | MATCH | 0.198 | e1_results>primary_D_issue_linked>p_ctl |
| depth/E1_RESULTS.md:18 | 914 | MATCH | 914 | e1_results>primary_D_issue_linked>n_cases |
| depth/E1_RESULTS.md:18 | 1,512 | MATCH | 1512 | derived>e1>cases_total |
| depth/E1_RESULTS.md:18 | 60 | MATCH | 60.44973544973545 | derived>e1>coverage_pct |
| depth/E1_RESULTS.md:18 | 185 | MATCH | 185 | e1_results>primary_D_issue_linked>n_repos |
| depth/E1_RESULTS.md:18 | 300 | MATCH | 300 | derived>e1>clone_ok |
| depth/E1_RESULTS.md:19 | 28 | MATCH | 0.2834 | e1_results>primary_D_issue_linked>p_sec |
| depth/E1_RESULTS.md:19 | 20 | MATCH | 0.198 | e1_results>primary_D_issue_linked>p_ctl |
| depth/E1_RESULTS.md:19 | 63 | MATCH | 0.6269 | results>primary_D_issue_linked>p_sec |
| depth/E1_RESULTS.md:19 | 49 | MATCH | 0.4858 | results>primary_D_issue_linked>p_ctl |
| depth/E1_RESULTS.md:21 | 3 | NOT_A_RESULT |  | registered constant: ±3-day window |
| depth/E1_RESULTS.md:21 | 0.0523 | MATCH | 0.0523 | e1_results>guards>S1>D |
| depth/E1_RESULTS.md:21 | 0.0103 | MATCH | 0.0103 | e1_results>guards>S1>lo |
| depth/E1_RESULTS.md:21 | 0.0943 | MATCH | 0.0943 | e1_results>guards>S1>hi |
| depth/E1_RESULTS.md:21 | 914 | MATCH | 914 | e1_results>guards>S1>n_cases |
| depth/E1_RESULTS.md:21 | 185 | MATCH | 185 | e1_results>guards>S1>n_repos |
| depth/E1_RESULTS.md:21 | 0.452 | MATCH | 0.4519 | e1_results>guards>S1>p_sec |
| depth/E1_RESULTS.md:21 | 0.400 | MATCH | 0.3996 | e1_results>guards>S1>p_ctl |
| depth/E1_RESULTS.md:22 | 5 | NOT_A_RESULT |  | registered constant: top-5 |
| depth/E1_RESULTS.md:22 | 0.0717 | MATCH | 0.0717 | e1_results>guards>S3>D |
| depth/E1_RESULTS.md:22 | 0.0351 | MATCH | 0.0351 | e1_results>guards>S3>lo |
| depth/E1_RESULTS.md:22 | 0.1070 | MATCH | 0.107 | e1_results>guards>S3>hi |
| depth/E1_RESULTS.md:22 | 771 | MATCH | 771 | e1_results>guards>S3>n_cases |
| depth/E1_RESULTS.md:22 | 180 | MATCH | 180 | e1_results>guards>S3>n_repos |
| depth/E1_RESULTS.md:22 | 0.250 | MATCH | 0.2503 | e1_results>guards>S3>p_sec |
| depth/E1_RESULTS.md:22 | 0.179 | MATCH | 0.1786 | e1_results>guards>S3>p_ctl |
| depth/E1_RESULTS.md:23 | 0.0813 | MATCH | 0.0813 | e1_results>guards>S4>D |
| depth/E1_RESULTS.md:23 | 0.0382 | MATCH | 0.0382 | e1_results>guards>S4>lo |
| depth/E1_RESULTS.md:23 | 0.1260 | MATCH | 0.126 | e1_results>guards>S4>hi |
| depth/E1_RESULTS.md:23 | 185 | MATCH | 185 | e1_results>guards>S4>n_repos |
| depth/E1_RESULTS.md:24 | 1337 | NOT_A_RESULT |  | registered constant: MoreFixes direct-reference score |
| depth/E1_RESULTS.md:24 | 0.1360 | MATCH | 0.136 | e1_results>guards>S5>D |
| depth/E1_RESULTS.md:24 | 0.0729 | MATCH | 0.0729 | e1_results>guards>S5>lo |
| depth/E1_RESULTS.md:24 | 0.1942 | MATCH | 0.1942 | e1_results>guards>S5>hi |
| depth/E1_RESULTS.md:24 | 474 | MATCH | 474 | e1_results>guards>S5>n_cases |
| depth/E1_RESULTS.md:24 | 127 | MATCH | 127 | e1_results>guards>S5>n_repos |
| depth/E1_RESULTS.md:24 | 0.378 | MATCH | 0.3776 | e1_results>guards>S5>p_sec |
| depth/E1_RESULTS.md:24 | 0.242 | MATCH | 0.2417 | e1_results>guards>S5>p_ctl |
| depth/E1_RESULTS.md:25 | 0.015 | NOT_A_RESULT |  | registered constant: guard minimum |
| depth/E1_RESULTS.md:25 | 0 | NOT_A_RESULT |  | registered constant: CI-lo > 0 |
| depth/E1_RESULTS.md:25 | 474 | MATCH | 474 | e1_report>E1c_S5>n_cases |
| depth/E1_RESULTS.md:25 | 127 | MATCH | 127 | e1_report>E1c_S5>n_repos |
| depth/E1_RESULTS.md:25 | 51.9 | MATCH | 0.5186 | e1_report>E1c_S5>share_of_primary_cases |
| depth/E1_RESULTS.md:25 | 0.0309 | MATCH | 0.0309 | e1_report>E1c_S5>SE |
| depth/E1_RESULTS.md:26 | 0.0705 | NOT_A_RESULT |  | registered constant: kill line |
| depth/E1_RESULTS.md:26 | 0.015 | MATCH | 0.01490000000000001 | derived>e1>point_minus_kill_line |
| depth/E1_RESULTS.md:26 | 0.0705 | NOT_A_RESULT |  | registered constant: kill line |
| depth/E1_RESULTS.md:26 | 0.141 | MATCH | 0.141 | results>primary_D_issue_linked>D |
| depth/E1_RESULTS.md:27 | 0.0226 | MATCH | 0.0226 | e1_results>descriptive>realized_SE |
| depth/E1_RESULTS.md:27 | 0.40 | NOT_REPRODUCED |  | planning power screen (depth/out/power_depth.json) |
| depth/E1_RESULTS.md:27 | 0.0207 | NOT_REPRODUCED |  | planning power screen (depth/out/power_depth.json) |
| depth/E1_RESULTS.md:30 | 0.0663 | MATCH | 0.0663 | e1_results>descriptive>D_allfix_controls>D |
| depth/E1_RESULTS.md:30 | 0.0378 | MATCH | 0.0378 | e1_results>descriptive>D_allfix_controls>lo |
| depth/E1_RESULTS.md:30 | 0.0963 | MATCH | 0.0963 | e1_results>descriptive>D_allfix_controls>hi |
| depth/E1_RESULTS.md:30 | 1,512 | MATCH | 1512 | e1_results>descriptive>D_allfix_controls>n_cases |
| depth/E1_RESULTS.md:30 | 261 | MATCH | 261 | e1_results>descriptive>D_allfix_controls>n_repos |
| depth/E1_RESULTS.md:30 | 0.0790 | MATCH | 0.079 | e1_results>descriptive>D_v1_rule>D |
| depth/E1_RESULTS.md:30 | 0.0372 | MATCH | 0.0372 | e1_results>descriptive>D_v1_rule>lo |
| depth/E1_RESULTS.md:30 | 0.1232 | MATCH | 0.1232 | e1_results>descriptive>D_v1_rule>hi |
| depth/E1_RESULTS.md:31 | 0.0858 | MATCH | 0.0858 | e1_results>descriptive>D_pathv2_no_inline>D |
| depth/E1_RESULTS.md:31 | 0.0420 | MATCH | 0.042 | e1_results>descriptive>D_pathv2_no_inline>lo |
| depth/E1_RESULTS.md:31 | 0.1307 | MATCH | 0.1307 | e1_results>descriptive>D_pathv2_no_inline>hi |
| depth/E1_RESULTS.md:31 | 0.0746 | MATCH | 0.0746 | e1_results>descriptive>D_nonmerge_cases>D |
| depth/E1_RESULTS.md:31 | 0.0305 | MATCH | 0.0305 | e1_results>descriptive>D_nonmerge_cases>lo |
| depth/E1_RESULTS.md:31 | 0.1186 | MATCH | 0.1186 | e1_results>descriptive>D_nonmerge_cases>hi |
| depth/E1_RESULTS.md:32 | 0.136 | MATCH | 0.136 | e1_results>descriptive>D_direct_score1337_cases>D |
| depth/E1_RESULTS.md:33 | 0.031 | MATCH | 0.0309 | e1_results>descriptive>D_prospector_score65to240_cases>D |
| depth/E1_RESULTS.md:33 | −0.015 | MATCH | -0.0152 | e1_results>descriptive>D_prospector_score65to240_cases>lo |
| depth/E1_RESULTS.md:33 | 0.082 | MATCH | 0.082 | e1_results>descriptive>D_prospector_score65to240_cases>hi |
| depth/E1_RESULTS.md:33 | 59 | MATCH | 59 | derived>e1>both_type_repos |
| depth/E1_RESULTS.md:33 | 0.087 | MATCH | 0.08744292237442923 | derived>e1>both_type_D_direct |
| depth/E1_RESULTS.md:33 | 0.037 | MATCH | 0.03665254237288137 | derived>e1>both_type_D_prospector |
| depth/E1_RESULTS.md:34 | 0.1360 | MATCH | 0.136 | e1_results>descriptive>D_direct_score1337_cases>D |
| depth/E1_RESULTS.md:34 | 0.0729 | MATCH | 0.0729 | e1_results>descriptive>D_direct_score1337_cases>lo |
| depth/E1_RESULTS.md:34 | 0.1942 | MATCH | 0.1942 | e1_results>descriptive>D_direct_score1337_cases>hi |
| depth/E1_RESULTS.md:34 | 474 | MATCH | 474 | e1_results>descriptive>D_direct_score1337_cases>n_cases |
| depth/E1_RESULTS.md:34 | 127 | MATCH | 127 | e1_results>descriptive>D_direct_score1337_cases>n_repos |
| depth/E1_RESULTS.md:35 | 0.0309 | MATCH | 0.0309 | e1_results>descriptive>D_prospector_score65to240_cases>D |
| depth/E1_RESULTS.md:35 | −0.0152 | MATCH | -0.0152 | e1_results>descriptive>D_prospector_score65to240_cases>lo |
| depth/E1_RESULTS.md:35 | 0.0820 | MATCH | 0.082 | e1_results>descriptive>D_prospector_score65to240_cases>hi |
| depth/E1_RESULTS.md:35 | 440 | MATCH | 440 | e1_results>descriptive>D_prospector_score65to240_cases>n_cases |
| depth/E1_RESULTS.md:35 | 117 | MATCH | 117 | e1_results>descriptive>D_prospector_score65to240_cases>n_repos |
| depth/E1_RESULTS.md:36 | 0.0803 | MATCH | 0.0803 | e1_results>descriptive>D_C_Cpp_repos>D |
| depth/E1_RESULTS.md:36 | 0.0214 | MATCH | 0.0214 | e1_results>descriptive>D_C_Cpp_repos>lo |
| depth/E1_RESULTS.md:36 | 0.1416 | MATCH | 0.1416 | e1_results>descriptive>D_C_Cpp_repos>hi |
| depth/E1_RESULTS.md:36 | 353 | MATCH | 353 | e1_results>descriptive>D_C_Cpp_repos>n_cases |
| depth/E1_RESULTS.md:36 | 64 | MATCH | 64 | e1_results>descriptive>D_C_Cpp_repos>n_repos |
| depth/E1_RESULTS.md:36 | 0.179 | MATCH | 0.1785 | e1_results>descriptive>D_C_Cpp_repos>p_sec |
| depth/E1_RESULTS.md:36 | 0.098 | MATCH | 0.0982 | e1_results>descriptive>D_C_Cpp_repos>p_ctl |
| depth/E1_RESULTS.md:36 | 0.0886 | MATCH | 0.0886 | e1_results>descriptive>D_non_C_Cpp_repos>D |
| depth/E1_RESULTS.md:36 | 0.0259 | MATCH | 0.0259 | e1_results>descriptive>D_non_C_Cpp_repos>lo |
| depth/E1_RESULTS.md:36 | 0.1489 | MATCH | 0.1489 | e1_results>descriptive>D_non_C_Cpp_repos>hi |
| depth/E1_RESULTS.md:36 | 561 | MATCH | 561 | e1_results>descriptive>D_non_C_Cpp_repos>n_cases |
| depth/E1_RESULTS.md:36 | 121 | MATCH | 121 | e1_results>descriptive>D_non_C_Cpp_repos>n_repos |
| depth/E1_RESULTS.md:36 | 0.349 | MATCH | 0.3494 | e1_results>descriptive>D_non_C_Cpp_repos>p_sec |
| depth/E1_RESULTS.md:36 | 0.261 | MATCH | 0.2608 | e1_results>descriptive>D_non_C_Cpp_repos>p_ctl |
| depth/E1_RESULTS.md:37 | 1 | NOT_A_RESULT |  | registered constant: "≥ 1 test path" |
| depth/E1_RESULTS.md:37 | 93 | MATCH | 93 | e1_report>E1b_headtree>C_Cpp>with_test_path |
| depth/E1_RESULTS.md:37 | 99 | MATCH | 99 | e1_report>E1b_headtree>C_Cpp>repos |
| depth/E1_RESULTS.md:37 | 0.94 | MATCH | 0.9394 | e1_report>E1b_headtree>C_Cpp>share |
| depth/E1_RESULTS.md:37 | 180 | MATCH | 180 | e1_report>E1b_headtree>other>with_test_path |
| depth/E1_RESULTS.md:37 | 201 | MATCH | 201 | e1_report>E1b_headtree>other>repos |
| depth/E1_RESULTS.md:37 | 0.90 | MATCH | 0.8955 | e1_report>E1b_headtree>other>share |
| depth/E1_RESULTS.md:37 | 0 | MATCH | 0 | e1_report>E1b_ls_tree_failures |
| depth/E1_RESULTS.md:39 | 1,512 | MATCH | 1512 | derived>e1>cases_total |
| depth/E1_RESULTS.md:39 | 598 | MATCH | 598 | derived>e1>cases_without_issue_control |
| depth/E1_RESULTS.md:39 | 5 | NOT_A_RESULT |  | registered constant: top-5 |
| depth/E1_RESULTS.md:43 | 303 | MATCH | 303 | derived>e1>clone_attempted |
| depth/E1_RESULTS.md:43 | 300 | MATCH | 300 | derived>e1>clone_ok |
| depth/E1_RESULTS.md:44 | 3.4 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:44 | 60 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:45 | 19 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:45 | 0.19 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:45 | 3.10 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 0.647 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 4.35 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 0.036 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:46 | 10.95 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 10 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 15 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 2 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 5 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 17 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 1 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 1 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E1_RESULTS.md:47 | 960 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:1 | 20 | NOT_A_RESULT |  | heading / label / date line |
| depth/E2_RESULTS.md:2 | 20 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:2 | 2026 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:2 | 2 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:2 | 0.035 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:3 | 10.9 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:3 | 19 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E2_RESULTS.md:7 | 0.005 | MATCH | 0.005 | e2_results>confirmatory_by_ecosystem>decision>Q_p |
| depth/E2_RESULTS.md:8 | 6 | MATCH | 6 | derived>e2>conf_cells |
| depth/E2_RESULTS.md:8 | 0 | NOT_A_RESULT |  | registered constant: D > 0 |
| depth/E2_RESULTS.md:8 | 5 | MATCH | 5 | derived>e2>conf_holm_sig |
| depth/E2_RESULTS.md:8 | 6 | MATCH | 6 | derived>e2>conf_cells |
| depth/E2_RESULTS.md:8 | 0.141 | MATCH | 0.141 | e2_results>confirmatory_by_ecosystem>pooled>D |
| depth/E2_RESULTS.md:8 | 0.1125 | MATCH | 0.1125 | e2_results>confirmatory_by_ecosystem>pooled>lo |
| depth/E2_RESULTS.md:8 | 0.1697 | MATCH | 0.1697 | e2_results>confirmatory_by_ecosystem>pooled>hi |
| depth/E2_RESULTS.md:8 | 3,031 | MATCH | 3031 | e2_results>confirmatory_by_ecosystem>pooled>n_cases |
| depth/E2_RESULTS.md:8 | 374 | MATCH | 374 | e2_results>confirmatory_by_ecosystem>pooled>n_repos |
| depth/E2_RESULTS.md:9 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E2_RESULTS.md:11 | 0.160 | MATCH | 0.1604 | e2_results>confirmatory_by_ecosystem>cells>Go>D |
| depth/E2_RESULTS.md:11 | 0.106 | MATCH | 0.1058 | e2_results>confirmatory_by_ecosystem>cells>Go>lo |
| depth/E2_RESULTS.md:11 | 0.213 | MATCH | 0.213 | e2_results>confirmatory_by_ecosystem>cells>Go>hi |
| depth/E2_RESULTS.md:11 | 474 | MATCH | 474 | e2_results>confirmatory_by_ecosystem>cells>Go>n_cases |
| depth/E2_RESULTS.md:11 | 67 | MATCH | 67 | e2_results>confirmatory_by_ecosystem>cells>Go>n_repos |
| depth/E2_RESULTS.md:11 | 0.0001 | MATCH | 0.0 | e2_results>confirmatory_by_ecosystem>decision>holm_p>Go |
| depth/E2_RESULTS.md:11 | 0.137 | MATCH | 0.1374 | e2_results>confirmatory_by_ecosystem>loo>Go>D |
| depth/E2_RESULTS.md:11 | 0.106 | MATCH | 0.1058 | e2_results>confirmatory_by_ecosystem>cells>Go>lo |
| depth/E2_RESULTS.md:11 | 0.168 | MATCH | 0.1683 | e2_results>confirmatory_by_ecosystem>loo>Go>hi |
| depth/E2_RESULTS.md:12 | 0.163 | MATCH | 0.1626 | e2_results>confirmatory_by_ecosystem>cells>Maven>D |
| depth/E2_RESULTS.md:12 | 0.056 | MATCH | 0.0561 | e2_results>confirmatory_by_ecosystem>cells>Maven>lo |
| depth/E2_RESULTS.md:12 | 0.251 | MATCH | 0.2505 | e2_results>confirmatory_by_ecosystem>cells>Maven>hi |
| depth/E2_RESULTS.md:12 | 376 | MATCH | 376 | e2_results>confirmatory_by_ecosystem>cells>Maven>n_cases |
| depth/E2_RESULTS.md:12 | 56 | MATCH | 56 | e2_results>confirmatory_by_ecosystem>cells>Maven>n_repos |
| depth/E2_RESULTS.md:12 | 0.0021 | MATCH | 0.0021 | e2_results>confirmatory_by_ecosystem>decision>holm_p>Maven |
| depth/E2_RESULTS.md:12 | 0.138 | MATCH | 0.138 | e2_results>confirmatory_by_ecosystem>loo>Maven>D |
| depth/E2_RESULTS.md:12 | 0.109 | MATCH | 0.1094 | e2_results>confirmatory_by_ecosystem>loo>Maven>lo |
| depth/E2_RESULTS.md:12 | 0.167 | MATCH | 0.167 | e2_results>confirmatory_by_ecosystem>loo>Maven>hi |
| depth/E2_RESULTS.md:13 | 0.041 | MATCH | 0.0407 | e2_results>confirmatory_by_ecosystem>cells>Packagist>D |
| depth/E2_RESULTS.md:13 | −0.007 | MATCH | -0.0074 | e2_results>confirmatory_by_ecosystem>cells>Packagist>lo |
| depth/E2_RESULTS.md:13 | 0.096 | MATCH | 0.0957 | e2_results>confirmatory_by_ecosystem>cells>Packagist>hi |
| depth/E2_RESULTS.md:13 | 571 | MATCH | 571 | e2_results>confirmatory_by_ecosystem>cells>Packagist>n_cases |
| depth/E2_RESULTS.md:13 | 55 | MATCH | 55 | e2_results>confirmatory_by_ecosystem>cells>Packagist>n_repos |
| depth/E2_RESULTS.md:13 | 0.122 | MATCH | 0.1218 | e2_results>confirmatory_by_ecosystem>decision>holm_p>Packagist |
| depth/E2_RESULTS.md:13 | 0.164 | MATCH | 0.1643 | e2_results>confirmatory_by_ecosystem>loo>Packagist>D |
| depth/E2_RESULTS.md:13 | 0.134 | MATCH | 0.1343 | e2_results>confirmatory_by_ecosystem>loo>Packagist>lo |
| depth/E2_RESULTS.md:13 | 0.195 | MATCH | 0.1954 | e2_results>confirmatory_by_ecosystem>loo>Packagist>hi |
| depth/E2_RESULTS.md:14 | 0.172 | MATCH | 0.1721 | e2_results>confirmatory_by_ecosystem>cells>PyPI>D |
| depth/E2_RESULTS.md:14 | 0.112 | MATCH | 0.1118 | e2_results>confirmatory_by_ecosystem>cells>PyPI>lo |
| depth/E2_RESULTS.md:14 | 0.238 | MATCH | 0.2382 | e2_results>confirmatory_by_ecosystem>cells>PyPI>hi |
| depth/E2_RESULTS.md:14 | 752 | MATCH | 752 | e2_results>confirmatory_by_ecosystem>cells>PyPI>n_cases |
| depth/E2_RESULTS.md:14 | 82 | MATCH | 82 | e2_results>confirmatory_by_ecosystem>cells>PyPI>n_repos |
| depth/E2_RESULTS.md:14 | 0.0001 | MATCH | 0.0 | e2_results>confirmatory_by_ecosystem>decision>holm_p>PyPI |
| depth/E2_RESULTS.md:14 | 0.131 | MATCH | 0.1307 | e2_results>confirmatory_by_ecosystem>loo>PyPI>D |
| depth/E2_RESULTS.md:14 | 0.100 | MATCH | 0.0999 | e2_results>confirmatory_by_ecosystem>loo>PyPI>lo |
| depth/E2_RESULTS.md:14 | 0.161 | MATCH | 0.1613 | e2_results>confirmatory_by_ecosystem>loo>PyPI>hi |
| depth/E2_RESULTS.md:15 | 0.156 | MATCH | 0.1562 | e2_results>confirmatory_by_ecosystem>cells>npm>D |
| depth/E2_RESULTS.md:15 | 0.100 | MATCH | 0.1003 | e2_results>confirmatory_by_ecosystem>cells>npm>lo |
| depth/E2_RESULTS.md:15 | 0.210 | MATCH | 0.2103 | e2_results>confirmatory_by_ecosystem>cells>npm>hi |
| depth/E2_RESULTS.md:15 | 649 | MATCH | 649 | e2_results>confirmatory_by_ecosystem>cells>npm>n_cases |
| depth/E2_RESULTS.md:15 | 79 | MATCH | 79 | e2_results>confirmatory_by_ecosystem>cells>npm>n_repos |
| depth/E2_RESULTS.md:15 | 0.0001 | MATCH | 0.0 | e2_results>confirmatory_by_ecosystem>decision>holm_p>npm |
| depth/E2_RESULTS.md:15 | 0.137 | MATCH | 0.1369 | e2_results>confirmatory_by_ecosystem>loo>npm>D |
| depth/E2_RESULTS.md:15 | 0.106 | MATCH | 0.1057 | e2_results>confirmatory_by_ecosystem>loo>npm>lo |
| depth/E2_RESULTS.md:15 | 0.170 | MATCH | 0.1703 | e2_results>confirmatory_by_ecosystem>loo>npm>hi |
| depth/E2_RESULTS.md:16 | 0.173 | MATCH | 0.1732 | e2_results>confirmatory_by_ecosystem>cells>Other>D |
| depth/E2_RESULTS.md:16 | 0.097 | MATCH | 0.0969 | e2_results>confirmatory_by_ecosystem>cells>Other>lo |
| depth/E2_RESULTS.md:16 | 0.261 | MATCH | 0.2609 | e2_results>confirmatory_by_ecosystem>cells>Other>hi |
| depth/E2_RESULTS.md:16 | 209 | MATCH | 209 | e2_results>confirmatory_by_ecosystem>cells>Other>n_cases |
| depth/E2_RESULTS.md:16 | 35 | MATCH | 35 | e2_results>confirmatory_by_ecosystem>cells>Other>n_repos |
| depth/E2_RESULTS.md:16 | 0.0001 | MATCH | 0.0001 | e2_results>confirmatory_by_ecosystem>decision>holm_p>Other |
| depth/E2_RESULTS.md:16 | 0.139 | MATCH | 0.1386 | e2_results>confirmatory_by_ecosystem>loo>Other>D |
| depth/E2_RESULTS.md:16 | 0.109 | MATCH | 0.1088 | e2_results>confirmatory_by_ecosystem>loo>Other>lo |
| depth/E2_RESULTS.md:16 | 0.168 | MATCH | 0.1677 | e2_results>confirmatory_by_ecosystem>loo>Other>hi |
| depth/E2_RESULTS.md:17 | 0.131 | MATCH | 0.1307 | derived>e2>conf_loo_min_D |
| depth/E2_RESULTS.md:17 | 0.100 | MATCH | 0.0999 | derived>e2>conf_loo_min_lo |
| depth/E2_RESULTS.md:18 | 150 | NOT_A_RESULT |  | registered constant: cell minimum cases |
| depth/E2_RESULTS.md:18 | 25 | NOT_A_RESULT |  | registered constant: cell minimum repos |
| depth/E2_RESULTS.md:19 | 16.75 | MATCH | 16.748 | e2_results>confirmatory_by_ecosystem>decision>Q |
| depth/E2_RESULTS.md:19 | 5 | MATCH | 5 | e2_results>confirmatory_by_ecosystem>decision>Q_dof |
| depth/E2_RESULTS.md:19 | 0.005 | MATCH | 0.005 | e2_results>confirmatory_by_ecosystem>decision>Q_p |
| depth/E2_RESULTS.md:20 | 0.041 | MATCH | 0.0407 | e2_results>confirmatory_by_ecosystem>cells>Packagist>D |
| depth/E2_RESULTS.md:20 | −0.007 | MATCH | -0.0074 | e2_results>confirmatory_by_ecosystem>cells>Packagist>lo |
| depth/E2_RESULTS.md:20 | 0.096 | MATCH | 0.0957 | e2_results>confirmatory_by_ecosystem>cells>Packagist>hi |
| depth/E2_RESULTS.md:22 | 2 | MATCH | 2.0 | e2_results>E1_by_language_family>decision>reason><str> |
| depth/E2_RESULTS.md:22 | 4 | MATCH | 2.0 | e2_results>E1_by_language_family>decision>reason><str> |
| depth/E2_RESULTS.md:23 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E2_RESULTS.md:25 | 0.080 | MATCH | 0.0803 | e2_results>E1_by_language_family>cells>C/C++>D |
| depth/E2_RESULTS.md:25 | 0.021 | MATCH | 0.0214 | e2_results>E1_by_language_family>cells>C/C++>lo |
| depth/E2_RESULTS.md:25 | 0.142 | MATCH | 0.1416 | e2_results>E1_by_language_family>cells>C/C++>hi |
| depth/E2_RESULTS.md:25 | 353 | MATCH | 353 | e2_results>E1_by_language_family>cells>C/C++>n_cases |
| depth/E2_RESULTS.md:25 | 64 | MATCH | 64 | e2_results>E1_by_language_family>cells>C/C++>n_repos |
| depth/E2_RESULTS.md:25 | 0.009 | MATCH | 0.00882 | e2_results>E1_by_language_family>raw_p>C/C++ |
| depth/E2_RESULTS.md:26 | 0.105 | MATCH | 0.1047 | e2_results>E1_by_language_family>cells>Other>D |
| depth/E2_RESULTS.md:26 | −0.005 | MATCH | -0.0053 | e2_results>E1_by_language_family>cells>Other>lo |
| depth/E2_RESULTS.md:26 | 0.215 | MATCH | 0.2147 | e2_results>E1_by_language_family>cells>Other>hi |
| depth/E2_RESULTS.md:26 | 214 | MATCH | 214 | e2_results>E1_by_language_family>cells>Other>n_cases |
| depth/E2_RESULTS.md:26 | 38 | MATCH | 38 | e2_results>E1_by_language_family>cells>Other>n_repos |
| depth/E2_RESULTS.md:26 | 0.062 | MATCH | 0.0621 | e2_results>E1_by_language_family>raw_p>Other |
| depth/E2_RESULTS.md:27 | 0.197 | MATCH | 0.1965 | e2_results>E1_by_language_family>cells>Python>D |
| depth/E2_RESULTS.md:27 | −0.014 | MATCH | -0.0138 | e2_results>E1_by_language_family>cells>Python>lo |
| depth/E2_RESULTS.md:27 | 0.282 | MATCH | 0.2819 | e2_results>E1_by_language_family>cells>Python>hi |
| depth/E2_RESULTS.md:27 | 85 | MATCH | 85 | e2_results>E1_by_language_family>cells>Python>n_cases |
| depth/E2_RESULTS.md:27 | 15 | MATCH | 15 | e2_results>E1_by_language_family>cells>Python>n_repos |
| depth/E2_RESULTS.md:28 | 0.082 | MATCH | 0.0821 | e2_results>E1_by_language_family>cells>JS/TS>D |
| depth/E2_RESULTS.md:28 | −0.046 | MATCH | -0.046 | e2_results>E1_by_language_family>cells>JS/TS>lo |
| depth/E2_RESULTS.md:28 | 0.197 | MATCH | 0.1969 | e2_results>E1_by_language_family>cells>JS/TS>hi |
| depth/E2_RESULTS.md:28 | 96 | MATCH | 96 | e2_results>E1_by_language_family>cells>JS/TS>n_cases |
| depth/E2_RESULTS.md:28 | 24 | MATCH | 24 | e2_results>E1_by_language_family>cells>JS/TS>n_repos |
| depth/E2_RESULTS.md:29 | −0.014 | MATCH | -0.0135 | e2_results>E1_by_language_family>cells>PHP>D |
| depth/E2_RESULTS.md:29 | −0.035 | MATCH | -0.0349 | e2_results>E1_by_language_family>cells>PHP>lo |
| depth/E2_RESULTS.md:29 | 0.000 | MATCH | 0.0 | e2_results>E1_by_language_family>cells>PHP>hi |
| depth/E2_RESULTS.md:29 | 89 | MATCH | 89 | e2_results>E1_by_language_family>cells>PHP>n_cases |
| depth/E2_RESULTS.md:29 | 16 | MATCH | 16 | e2_results>E1_by_language_family>cells>PHP>n_repos |
| depth/E2_RESULTS.md:30 | 0.043 | MATCH | 0.0428 | e2_results>E1_by_language_family>cells>Java/Kotlin>D |
| depth/E2_RESULTS.md:30 | −0.114 | MATCH | -0.1135 | e2_results>E1_by_language_family>cells>Java/Kotlin>lo |
| depth/E2_RESULTS.md:30 | 0.195 | MATCH | 0.1951 | e2_results>E1_by_language_family>cells>Java/Kotlin>hi |
| depth/E2_RESULTS.md:30 | 51 | MATCH | 51 | e2_results>E1_by_language_family>cells>Java/Kotlin>n_cases |
| depth/E2_RESULTS.md:30 | 16 | MATCH | 16 | e2_results>E1_by_language_family>cells>Java/Kotlin>n_repos |
| depth/E2_RESULTS.md:31 | 0.067 | MATCH | 0.0673 | e2_results>E1_by_language_family>cells>Go>D |
| depth/E2_RESULTS.md:31 | −0.095 | MATCH | -0.0951 | e2_results>E1_by_language_family>cells>Go>lo |
| depth/E2_RESULTS.md:31 | 0.246 | MATCH | 0.246 | e2_results>E1_by_language_family>cells>Go>hi |
| depth/E2_RESULTS.md:31 | 26 | MATCH | 26 | e2_results>E1_by_language_family>cells>Go>n_cases |
| depth/E2_RESULTS.md:31 | 12 | MATCH | 12 | e2_results>E1_by_language_family>cells>Go>n_repos |
| depth/E2_RESULTS.md:32 | 0.089 | MATCH | 0.0886 | e2_results>E1_by_language_family>loo>C/C++>D |
| depth/E2_RESULTS.md:32 | 0.026 | MATCH | 0.0259 | e2_results>E1_by_language_family>loo>C/C++>lo |
| depth/E2_RESULTS.md:32 | 0.149 | MATCH | 0.1489 | e2_results>E1_by_language_family>loo>C/C++>hi |
| depth/E2_RESULTS.md:32 | 0.080 | MATCH | 0.0795 | e2_results>E1_by_language_family>loo>Other>D |
| depth/E2_RESULTS.md:32 | 0.034 | MATCH | 0.0335 | e2_results>E1_by_language_family>loo>Other>lo |
| depth/E2_RESULTS.md:32 | 0.124 | MATCH | 0.1239 | e2_results>E1_by_language_family>loo>Other>hi |
| depth/E2_RESULTS.md:36 | 374 | MATCH | 374 | e2_results>confirmatory_by_ecosystem>pooled>n_repos |
| depth/E2_RESULTS.md:37 | 4 | MATCH | 0.0407 | derived>e2>conf_cell_min_D |
| depth/E2_RESULTS.md:37 | 17 | MATCH | 0.1732 | derived>e2>conf_cell_max_D |
| depth/E2_RESULTS.md:38 | 13 | MATCH | 0.1307 | derived>e2>conf_loo_min_D |
| depth/E2_RESULTS.md:38 | 16 | MATCH | 0.1643 | derived>e2>conf_loo_max_D |
| depth/E2_RESULTS.md:38 | 4 | MATCH | 0.0407 | e2_results>confirmatory_by_ecosystem>cells>Packagist>D |
| depth/E2_RESULTS.md:38 | −1 | MATCH | -0.0074 | e2_results>confirmatory_by_ecosystem>cells>Packagist>lo |
| depth/E2_RESULTS.md:38 | 10 | MATCH | 0.0957 | e2_results>confirmatory_by_ecosystem>cells>Packagist>hi |
| depth/E3_RESULTS.md:1 | 21 | NOT_A_RESULT |  | heading / label / date line |
| depth/E3_RESULTS.md:1 | 1 | NOT_A_RESULT |  | registered constant: fix numbers 1–3 |
| depth/E3_RESULTS.md:1 | 3 | NOT_A_RESULT |  | registered constant: fix numbers 1–3 |
| depth/E3_RESULTS.md:2 | 21 | NOT_A_RESULT |  | date / timestamp / version label |
| depth/E3_RESULTS.md:2 | 2026 | NOT_A_RESULT |  | date / timestamp / version label |
| depth/E3_RESULTS.md:2 | 108 | MATCH | 108 | derived>integrity>e3_sha256_entries |
| depth/E3_RESULTS.md:6 | 0.1696 | MATCH | 0.1696 | e3_results>decision>reason><str> |
| depth/E3_RESULTS.md:6 | 0.1433 | MATCH | 0.1433 | e3_results>decision>reason><str> |
| depth/E3_RESULTS.md:6 | 0 | NOT_A_RESULT |  | registered constant: CI-lo > 0 |
| depth/E3_RESULTS.md:9 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E3_RESULTS.md:9 | 1 | NOT_A_RESULT |  | registered constant: label value |
| depth/E3_RESULTS.md:9 | 0 | NOT_A_RESULT |  | registered constant: label value |
| depth/E3_RESULTS.md:9 | 0 | NOT_A_RESULT |  | registered constant: label value |
| depth/E3_RESULTS.md:9 | 1 | NOT_A_RESULT |  | registered constant: label value |
| depth/E3_RESULTS.md:11 | 50 | MATCH | 50 | e3_results>label_counts>sec>n |
| depth/E3_RESULTS.md:11 | 45 | MATCH | 45 | e3_results>label_counts>sec>correct |
| depth/E3_RESULTS.md:11 | 0.90 | MATCH | 0.9 | e3_results>label_gate>acc_sec |
| depth/E3_RESULTS.md:11 | 0.786 | MATCH | 0.7864 | e3_disclosures>wilson>sec>2>0 |
| depth/E3_RESULTS.md:11 | 0.957 | MATCH | 0.9565 | e3_disclosures>wilson>sec>2>1 |
| depth/E3_RESULTS.md:11 | 5 | MATCH | 5 | e3_results>label_counts>sec>fn |
| depth/E3_RESULTS.md:11 | 39 | MATCH | 39 | e3_results>label_counts>sec>pos |
| depth/E3_RESULTS.md:11 | 0.128 | MATCH | 0.1282051282051282 | derived>e3>fn_rate_sec |
| depth/E3_RESULTS.md:11 | 0 | MATCH | 0 | e3_results>label_counts>sec>fp |
| depth/E3_RESULTS.md:11 | 11 | MATCH | 11 | e3_results>label_counts>sec>neg |
| depth/E3_RESULTS.md:12 | 50 | MATCH | 50 | e3_results>label_counts>ctl>n |
| depth/E3_RESULTS.md:12 | 47 | MATCH | 47 | e3_results>label_counts>ctl>correct |
| depth/E3_RESULTS.md:12 | 0.94 | MATCH | 0.94 | e3_results>label_gate>acc_ctl |
| depth/E3_RESULTS.md:12 | 0.838 | MATCH | 0.8378 | e3_disclosures>wilson>ctl>2>0 |
| depth/E3_RESULTS.md:12 | 0.979 | MATCH | 0.9794 | e3_disclosures>wilson>ctl>2>1 |
| depth/E3_RESULTS.md:12 | 3 | MATCH | 3 | e3_results>label_counts>ctl>fn |
| depth/E3_RESULTS.md:12 | 31 | MATCH | 31 | e3_results>label_counts>ctl>pos |
| depth/E3_RESULTS.md:12 | 0.097 | MATCH | 0.0967741935483871 | derived>e3>fn_rate_ctl |
| depth/E3_RESULTS.md:12 | 0 | MATCH | 0 | e3_results>label_counts>ctl>fp |
| depth/E3_RESULTS.md:12 | 19 | MATCH | 19 | e3_results>label_counts>ctl>neg |
| depth/E3_RESULTS.md:13 | 0.031 | MATCH | 0.0314 | e3_results>label_gate>fn_gap |
| depth/E3_RESULTS.md:13 | 0.15 | NOT_A_RESULT |  | registered constant: gap limit |
| depth/E3_RESULTS.md:13 | 0.000 | MATCH | 0.0 | e3_results>label_gate>fp_gap |
| depth/E3_RESULTS.md:13 | 0.15 | NOT_A_RESULT |  | registered constant: gap limit |
| depth/E3_RESULTS.md:13 | 0.85 | NOT_A_RESULT |  | registered constant: accuracy minimum |
| depth/E3_RESULTS.md:13 | 45 | NOT_A_RESULT |  | registered constant: minimum labelled per arm |
| depth/E3_RESULTS.md:14 | 8 | MATCH | 8 | derived>e3>disagreements |
| depth/E3_RESULTS.md:14 | 0 | NOT_A_RESULT |  | registered constant: classifier value |
| depth/E3_RESULTS.md:14 | 1 | NOT_A_RESULT |  | registered constant: label value |
| depth/E3_RESULTS.md:19 | 3,031 | MATCH | 3031 | e3_results>descriptive>n_cases |
| depth/E3_RESULTS.md:19 | 374 | MATCH | 374 | e3_results>descriptive>n_repos |
| depth/E3_RESULTS.md:19 | 12,510 | MATCH | 12510 | derived>e3>controls_issue_total |
| depth/E3_RESULTS.md:19 | 2000 | NOT_A_RESULT |  | registered constant: bootstrap B |
| depth/E3_RESULTS.md:19 | 20261119 | NOT_A_RESULT |  | registered constant: seed |
| depth/E3_RESULTS.md:20 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E3_RESULTS.md:22 | 0.485 | MATCH | 0.4847 | e3_results>descriptive>P_newtest_sec |
| depth/E3_RESULTS.md:23 | 0.315 | MATCH | 0.3151 | e3_results>descriptive>P_newtest_ctl |
| depth/E3_RESULTS.md:24 | 0.170 | MATCH | 0.1696 | e3_results>joint>D_new>D |
| depth/E3_RESULTS.md:24 | 0.143 | MATCH | 0.1433 | e3_results>joint>D_new>lo |
| depth/E3_RESULTS.md:24 | 0.196 | MATCH | 0.1964 | e3_results>joint>D_new>hi |
| depth/E3_RESULTS.md:25 | −0.029 | MATCH | -0.0286 | e3_results>joint>D_other>D |
| depth/E3_RESULTS.md:25 | −0.050 | MATCH | -0.0495 | e3_results>joint>D_other>lo |
| depth/E3_RESULTS.md:25 | −0.008 | MATCH | -0.0083 | e3_results>joint>D_other>hi |
| depth/E3_RESULTS.md:26 | 0.141 | MATCH | 0.141 | e3_results>joint>D>D |
| depth/E3_RESULTS.md:26 | 0.113 | MATCH | 0.1125 | e3_results>joint>D>lo |
| depth/E3_RESULTS.md:26 | 0.170 | MATCH | 0.1697 | e3_results>joint>D>hi |
| depth/E3_RESULTS.md:27 | 0.142 | MATCH | 0.1422 | derived>e3>other_edit_rate_sec |
| depth/E3_RESULTS.md:27 | 0.171 | MATCH | 0.17070000000000002 | derived>e3>other_edit_rate_ctl |
| depth/E3_RESULTS.md:28 | 0.070 | MATCH | 0.0696 | e3_results>descriptive>D_new_via_a_only (new test files)>D |
| depth/E3_RESULTS.md:28 | 0.050 | MATCH | 0.0501 | e3_results>descriptive>D_new_via_a_only (new test files)>lo |
| depth/E3_RESULTS.md:28 | 0.090 | MATCH | 0.0899 | e3_results>descriptive>D_new_via_a_only (new test files)>hi |
| depth/E3_RESULTS.md:29 | 6,676 | MATCH | 6676 | derived>e3>classified |
| depth/E3_RESULTS.md:29 | 4,558 | MATCH | 4558 | derived>e3>newtest |
| depth/E3_RESULTS.md:29 | 1,312 | MATCH | 1312 | derived>e3>via_a |
| depth/E3_RESULTS.md:29 | 3,201 | MATCH | 3201 | derived>e3>via_b |
| depth/E3_RESULTS.md:29 | 45 | MATCH | 45 | derived>e3>via_c |
| depth/E3_RESULTS.md:29 | 2,118 | MATCH | 2118 | derived>e3>other_edits |
| depth/E3_RESULTS.md:32 | 0.140 | MATCH | 0.1403 | e3_results>fe_guard>D |
| depth/E3_RESULTS.md:32 | 0.114 | MATCH | 0.1139 | e3_results>fe_guard>lo |
| depth/E3_RESULTS.md:32 | 0.165 | MATCH | 0.1653 | e3_results>fe_guard>hi |
| depth/E3_RESULTS.md:32 | 15,541 | MATCH | 15541 | e3_results>fe_guard>n_rows |
| depth/E3_RESULTS.md:32 | 374 | MATCH | 374 | e3_results>fe_guard>n_repos |
| depth/E3_RESULTS.md:32 | 0.015 | NOT_A_RESULT |  | registered constant: guard minimum |
| depth/E3_RESULTS.md:32 | 0 | NOT_A_RESULT |  | registered constant: CI-lo > 0 |
| depth/E3_RESULTS.md:35 | 1.20 | MATCH | 1.2027 | e3_results>joint>share>D |
| depth/E3_RESULTS.md:35 | 1.05 | MATCH | 1.0516 | e3_results>joint>share>lo |
| depth/E3_RESULTS.md:35 | 1.40 | MATCH | 1.3997 | e3_results>joint>share>hi |
| depth/E3_RESULTS.md:35 | 1 | NOT_A_RESULT |  | registered constant: "above 1" |
| depth/E3_RESULTS.md:39 | 374 | MATCH | 374 | e3_results>descriptive>n_repos |
| depth/E3_RESULTS.md:40 | 17 | MATCH | 0.1696 | e3_results>joint>D_new>D |
| depth/E3_RESULTS.md:40 | 48 | MATCH | 0.4847 | e3_results>descriptive>P_newtest_sec |
| depth/E3_RESULTS.md:40 | 32 | MATCH | 0.3151 | e3_results>descriptive>P_newtest_ctl |
| depth/E3_RESULTS.md:40 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E3_RESULTS.md:41 | 14 | MATCH | 0.1433 | e3_results>joint>D_new>lo |
| depth/E3_RESULTS.md:41 | 20 | MATCH | 0.1964 | e3_results>joint>D_new>hi |
| depth/E3_RESULTS.md:41 | 14 | MATCH | 0.1433 | e3_results>joint>D_new>lo |
| depth/E3_RESULTS.md:42 | 3 | MATCH | -0.0286 | e3_results>joint>D_other>D |
| depth/E3_RESULTS.md:42 | 95 | NOT_A_RESULT |  | registered constant: confidence level |
| depth/E3_RESULTS.md:42 | 1 | MATCH | -0.0083 | e3_results>joint>D_other>hi |
| depth/E3_RESULTS.md:42 | 5 | MATCH | -0.0495 | e3_results>joint>D_other>lo |
| depth/E3_RESULTS.md:45 | 14 | UNSCRIPTED |  | count produced by no script: Critic's read of the 100 E3 gate packets for security words; the word list was never recorded (REVIEW_PLAN.md gives only 'cve, xss, injection…'), so any script would be a new definition, not a reproduction |
| depth/E3_RESULTS.md:45 | 100 | MATCH | 100 | derived>e3>labels_n |
| depth/E3_RESULTS.md:46 | 0.03 | MATCH | 0.0314 | e3_results>label_gate>fn_gap |
| depth/E3_RESULTS.md:47 | 0 | MATCH | 0 | derived>e3>rust_affected_packets |
| depth/E3_RESULTS.md:49 | 0 | MATCH | 0 | derived>e3>rust_affected_packets |
| depth/E3_RESULTS.md:49 | 8 | MATCH | 8 | derived>e3>disagreements |
| depth/E3_RESULTS.md:49 | 45 | MATCH | 45 | derived>e3>via_c |
| depth/E3_RESULTS.md:49 | 6,676 | MATCH | 6676 | derived>e3>classified |
| depth/E3_RESULTS.md:49 | 0.7 | MATCH | 0.6740563211503895 | derived>e3>via_c_pct |
| depth/E3_RESULTS.md:50 | 0 | MATCH | 0 | e3_disclosures>config_hits>commits_with_config_file_hit |
| depth/E3_RESULTS.md:50 | 0 | MATCH | 0 | e3_disclosures>config_hits>commits_with_config_file_hit |
| depth/E3_RESULTS.md:50 | 3,201 | MATCH | 3201 | e3_disclosures>config_hits>via_b_commits |
| depth/E3_RESULTS.md:53 | 44 | UNSCRIPTED |  | count produced by no script: exploratory looser config-name match from an ad hoc run; its pattern was never recorded (only the strict CONF regex is in e3_disclose.py), so it cannot be re-run as written |
| depth/E3_RESULTS.md:55 | 0.79 | MATCH | 0.7864 | e3_disclosures>wilson>sec>2>0 |
| depth/E3_RESULTS.md:55 | 0.84 | MATCH | 0.8378 | e3_disclosures>wilson>ctl>2>0 |
| depth/E3_RESULTS.md:55 | 0.85 | NOT_A_RESULT |  | registered constant: accuracy minimum |
| depth/E3_RESULTS.md:57 | 45 | MATCH | 45 | derived>e3>via_c |
| depth/E3_RESULTS.md:61 | 1 | NOT_A_RESULT |  | registered constant: label value |
| depth/E3_RESULTS.md:61 | 0 | MATCH | 0 | derived>e3>uncertain_agree |
| depth/E3_RESULTS.md:61 | 0 | MATCH | 0 | derived>e3>uncertain_agree |
| depth/E3_RESULTS.md:61 | 3 | MATCH | 3 | derived>e3>uncertain_n |
| depth/E3_RESULTS.md:61 | 3 | MATCH | 3 | derived>e3>uncertain_n |
| depth/E3_RESULTS.md:61 | 8 | MATCH | 8 | derived>e3>disagreements |
| depth/E3_RESULTS.md:62 | 45 | MATCH | 45 | derived>e3>acc_wo_uncertain_sec>0 |
| depth/E3_RESULTS.md:62 | 49 | MATCH | 49 | derived>e3>acc_wo_uncertain_sec>1 |
| depth/E3_RESULTS.md:62 | 47 | MATCH | 47 | derived>e3>acc_wo_uncertain_ctl>0 |
| depth/E3_RESULTS.md:62 | 48 | MATCH | 48 | derived>e3>acc_wo_uncertain_ctl>1 |
| depth/E3_RESULTS.md:62 | 100 | MATCH | 100 | derived>e3>labels_n |
| depth/E3_RESULTS.md:63 | 0 | NOT_A_RESULT |  | registered constant: label/classifier value |
| depth/E3_RESULTS.md:63 | 7 | MATCH | 7 | derived>e3>param_n |
| depth/E3_RESULTS.md:63 | 7 | MATCH | 7 | derived>e3>param_n |
| depth/E3_RESULTS.md:63 | 7 | MATCH | 7 | derived>e3>param_n |
| depth/E3_RESULTS.md:65 | 0 | NOT_A_RESULT |  | heading / label / date line |
| depth/E3_RESULTS.md:68 | 19 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:68 | 1 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:68 | 2 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:68 | 1.5 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 87 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 44 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 144 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:69 | 45 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 0.12 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 8.89 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 9.11 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:70 | 7.78 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:72 | 0827 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:72 | -0828 | NOT_REPRODUCED |  | run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun |
| depth/E3_RESULTS.md:75 | 0.87 | MATCH | 0.8717948717948718 | derived>e3>recall_sec |
| depth/E3_RESULTS.md:75 | 0.90 | MATCH | 0.9032258064516129 | derived>e3>recall_ctl |
| depth/E3_RESULTS.md:76 | 0 | NOT_A_RESULT |  | registered constant: by-design value |
| depth/E3_RESULTS.md:76 | 0.070 | MATCH | 0.0696 | e3_results>descriptive>D_new_via_a_only (new test files)>D |
| depth/E3_RESULTS.md:77 | 3,031 | MATCH | 3031 | e3_results>descriptive>n_cases |

## 5. Errata resolution (the 5 MISMATCH tokens)

Generated by `repro/errata_resolved.py`. The MISMATCH tokens stay MISMATCH in sections 1–2 because `RESULTS.md` and `depth/E1_RESULTS.md` are frozen, Critic-cleared records and are not silently edited; their errata are logged in `AMENDMENTS.md` and `paper/NUMBER_CHECK.md`. This table checks each erratum against the reproduced outputs and against `paper/PAPER.md`. **Resolved: 5 / 5.** None changes an estimate.

| frozen record | printed (erroneous) | quantity | reproduced | corrected | reproduced = corrected | PAPER.md prints corrected | resolved |
|---|---|---|---|---|---|---|---|
| RESULTS.md:39 | 0 | main-gate inline-only packets | 1 | 1 | True | True | True |
| RESULTS.md:57 | 0 | main-gate inline-only packets (repeat) | 1 | 1 | True | True | True |
| RESULTS.md:39 | 53 | production-template notes | 51 | 51 | True | True | True |
| RESULTS.md:48 | 0.908 | A5 all CP95 lower bound | 0.9074872385841217 | 0.907 | True | True | True |
| depth/E1_RESULTS.md:4 | 0.129 | E1 primary CI upper bound | 0.1303 | 0.13 | True | True | True |
