# NUMBER_CHECK — c_vfc_tests_confirm paper (v2, DEPTH folded in)

Checked: 2026-11-23 09:20 AM ET (America/New_York).
Paper: `/workspace/lab/c_vfc_tests_confirm/paper/PAPER.md` (PDF built the same turn).
Rule: every scientific number is traced to a project JSON or Markdown source. Where an MD report and a JSON field disagree, the JSON is used and the conflict is logged.

**Summary: 594 MATCH / 0 MISMATCH / 0 unresolved extracted tokens / 14 logged source conflicts (none left unresolved).**

## Logged source conflicts

### C1. Main-gate labeller-note templates
- **RESULTS.md:** all 120 notes are one of two templates (67 'modifies test code', 53 'production/docs/build files only'); none cites an inline test
- **used:** labelling/labeller_notes.md: 67 + 51 of those templates, and 2 other notes (L060 CI workflow; L103 cites inline #[actix_rt::test] functions)
- **action:** PAPER.md follows the notes file, not the over-count in RESULTS.md

### C2. Primary CI and rates (rounding only)
- **RESULTS.md:** D = 0.141 [0.113, 0.170]; P 0.627 vs 0.486
- **JSON:** D=0.141, lo=0.1125, hi=0.1697, p_sec=0.6269, p_ctl=0.4858
- **action:** PAPER reports JSON exact values and the 3-decimal / percentage-point rounding (half-up). Not a numeric disagreement.

### C3. Repos with eligible_capped>0 vs scored cases (now explained in the paper)
- **repo_counts.json:** 436 repositories have eligible_capped > 0
- **matched.json:** 427 unique repos among 3,752 scored cases
- **run.py extract:** line 158: if not pi and not pa: continue  — a case with no issue/PR control and no all-fix control is counted in eligible_capped then omitted from matched.json. The nine repos whose every eligible case is in that state (no_issue_control = no_allfix_control = eligible_capped; 30 cases in total) are exactly the 436−427 gap.
- **action:** PAPER states this pipeline reason. Not an unexplained disagreement.

### C4. GATE0 A4 abort MemAvailable units
- **RESULTS.md / AMENDMENTS.md:** 2.59 GB
- **logs/MEM_ABORT_gate0_A4:** avail 2588999680 bytes (2.59e9 bytes; 2.411 GiB in logs/gate0_mem_A4.json)
- **action:** PAPER quotes the abort-log byte count 2,588,999,680. Same measurement, different unit scaling.

### C5. Operational RSS / mem roundings
- **RESULTS.md:** extract peak RSS 0.75 GB, min MemAvailable 7.86 GB; score 0.05 GB; GATE0 0.26 GB / 2.28 GB
- **JSON:** extract_mem peak_rss_gb=0.748, min_memavailable_gb=7.865; score_mem peak_rss_gb=0.053; gate0_mem peak_rss_gb=0.261, min_memavailable_gb=2.279
- **action:** PAPER uses the RESULTS.md rounded figures, which match the JSON at the reported precision.

### C6. A5 overall Clopper–Pearson lower bound rounding
- **RESULTS.md:** [0.908, 1.000] for 38/38
- **JSON:** out/a5_results.json all.cp95[0] = 0.9074872385841217, which rounds half-up to 0.907
- **action:** PAPER uses 0.907 from the JSON. RESULTS.md 0.908 is a rounding error.

### C7. E1 official CI versus a separate Critic bootstrap recompute (not a match)
- **JSON:** depth/out/e1_results.json primary 0.0854 [0.0416, 0.1303], which rounds half-up to 0.085 [0.042, 0.130]
- **REVIEW_RESULT_E1.md:** Critic reported 0.0854 [0.042, 0.129] from Critic's own bootstrap code, not from the official JSON interval. This is a separate recompute, not a match to e1_results.json.
- **action:** PAPER keeps the official JSON interval [0.0416, 0.1303] and labels 0.085 [0.042, 0.130] as half-up rounding of that official interval. Critic's [0.042, 0.129] is not cited in the paper as a match and is logged here only as a separate recompute.

### C8. e1_report.json safe line is pre-W1
- **e1_report.json:** omits 'that also had issue- or PR-referencing fix commits' and 'smaller than the original 14 points'; uses '4 to 13' rather than '4–13'
- **E1_RESULTS.md / REVIEW_RESULT_E1.md W1:** the W1 safe line used verbatim in PAPER.md
- **action:** e1_report.json is left frozen. PAPER states that the embedded safe line was superseded by Critic's W1 wording and that the W1 line is the one in force.

### C9. E3 share rule: DEPTH_PLAN versus E3_PLAN / e3_decide.py
- **DEPTH_PLAN.md:** GO requires D_new CI-lo > 0 and share point >= 0.5 (and the FE guard); decide_depth.e3_decide still encodes that share-point rule
- **E3_PLAN.md / e3_decide.py / e3_results.json:** E3_PLAN.md (amendment E3-a) supersedes the DEPTH_PLAN E3 section. The call rests on D_new alone; share is reported under a CI-based wording rule. Frozen reason is 'Dnew 0.1696 CI-lo 0.1433 > 0, FE guard passes'. Under the original DEPTH_PLAN rule the result is also GO (share 1.20).
- **action:** PAPER follows E3_PLAN.md / e3_decide.py. Not a numeric disagreement. Share 1.2027 in e3_results.json rounds to 1.20.

### C10. Projected SE(share) ≈ 0.15 versus realized SE from e3_results.json
- **E3_PLAN.md / power_depth.json:** SE(share) ≈ 0.15; out/power_depth.json E3.SE_share_proj = 0.146 (P(share point >= 0.5 | true 0.5) = 0.501, the 'coin flip')
- **e3_results.json:** no SE field; share 1.2027 [1.0516, 1.3997]; implied SE = (1.3997-1.0516)/3.92 = 0.0888, which rounds to 0.089
- **action:** PAPER uses SE ≈ 0.15 as the projected figure that justifies the wording rule, cites 0.146 from power_depth.json, and reports the realized implied SE 0.089 from the official share CI. It does not treat 0.15 as a field in e3_results.json.

### C11. E3 Wilson disclosure rounding
- **E3_RESULTS.md / Critic disclosure:** Wilson lower bounds 0.79 (security) and 0.84 (control)
- **JSON:** depth/out/e3_disclosures.json wilson.sec[2][0]=0.7864, wilson.ctl[2][0]=0.8378 (table intervals [0.786, 0.957] and [0.838, 0.979])
- **action:** PAPER uses the required disclosure figures 0.79 and 0.84 and also reports the exact rounded-to-3dp intervals from the JSON.

### C12. E3 other-edit rates and 14/100 blinding are not fields in e3_results.json
- **E3_RESULTS.md:** other-edit rates sec 0.142, ctl 0.171; blinding 14/100 packets; looser config-name match 44
- **JSON:** other-edit rates recomputed from out/matched.json + depth/out/e3_classified.json equal 0.142197 and 0.170780 (round to 0.142 and 0.171). 14/100 and the looser 44 are not in e3_disclosures.json (config_hits.commits_with_config_file_hit is 0; via_b_commits is 3201).
- **action:** PAPER uses the MD figures, which match the classified JSON join at the reported precision for the rates, and cites E3_RESULTS.md for 14/100 and 44.

### C13. Within-59-repo CIs are in the E1 review, not e1_results.json
- **E1_RESULTS.md W3:** 0.087 vs 0.037 (difference not tested), no CI
- **REVIEW_RESULT_E1.md:** direct 0.087 [0.010, 0.176] vs Prospector 0.037 [−0.031, 0.110]
- **action:** PAPER reports the W3 point figures from E1_RESULTS.md and the CIs from REVIEW_RESULT_E1.md, and states they are not a field in e1_results.json.

### C14. E4 same-commit check CI versus the official confirmatory interval
- **e4_results.json sensitivities.y:** 0.141015 [0.1119, 0.1691], which rounds to 0.141 [0.112, 0.169], seed 20261122
- **out/results.json official:** 0.141 [0.1125, 0.1697], rounded 0.141 [0.113, 0.170], seed 20261119
- **action:** PAPER uses the E4 JSON for the E4 same-commit check and states that it is a re-estimate under seed 20261122, not the official confirmatory interval.

## Claim table

| claim | number | source file | field/line | MATCH |
|---|---|---|---|---|
| Primary D | 0.141 | out/results.json | primary_D_issue_linked.D | MATCH |
| Primary CI lo (exact) | 0.1125 | out/results.json | primary_D_issue_linked.lo | MATCH |
| Primary CI hi (exact) | 0.1697 | out/results.json | primary_D_issue_linked.hi | MATCH |
| Primary CI lo rounded 3dp | 0.113 | out/results.json | round_half_up(lo=0.1125, 3)=0.113 | MATCH |
| Primary CI hi rounded 3dp | 0.170 | out/results.json | round_half_up(hi=0.1697, 3)=0.170 | MATCH |
| Primary p_sec exact | 0.6269 | out/results.json | primary_D_issue_linked.p_sec | MATCH |
| Primary p_ctl exact | 0.4858 | out/results.json | primary_D_issue_linked.p_ctl | MATCH |
| Primary p_sec rounded 3dp | 0.627 | out/results.json | round_half_up(p_sec=0.6269, 3)=0.627 | MATCH |
| Primary p_ctl rounded 3dp | 0.486 | out/results.json | round_half_up(p_ctl=0.4858, 3)=0.486 | MATCH |
| Primary n_cases | 3,031 | out/results.json | primary_D_issue_linked.n_cases | MATCH |
| Primary n_repos | 374 | out/results.json | primary_D_issue_linked.n_repos | MATCH |
| Safe-line points (14) | 14 | out/results.json | round(D=0.141 to pp) = 14 | MATCH |
| Safe-line P(sec) % (63) | 63 | out/results.json | round(p_sec=0.6269 to %) = 63 | MATCH |
| Safe-line P(ctl) % (49) | 49 | out/results.json | round(p_ctl=0.4858 to %) = 49 | MATCH |
| Safe-line CI lo pp (11) | 11 | out/results.json | round(lo=0.1125 to pp) = 11 | MATCH |
| Safe-line CI hi pp (17) | 17 | out/results.json | round(hi=0.1697 to pp) = 17 | MATCH |
| decide call D=0.1410 | 0.1410 | out/results.json | decision.reason | MATCH |
| decide CI-lo 0.1125 | 0.1125 | out/results.json | decision.reason | MATCH |
| Bootstrap B official | 2000 | PREREG.md | §2 B = 2000 (also GATE0.md) | MATCH |
| Bootstrap seed official | 20261119 | PREREG.md | §2 seed 20261119 | MATCH |
| Realized SE primary | 0.0146 | out/results.json | descriptive.realized_SE_primary | MATCH |
| Screen SE projection | 0.0169 | out/results.json | descriptive.screen_SE_projection; logs/power_confirm.json N450.SE | MATCH |
| S1 D rounded | 0.103 | out/results.json | S1.D=0.1031 -> 0.103 | MATCH |
| S1 lo rounded | 0.080 | out/results.json | S1.lo=0.0804 -> 0.080 | MATCH |
| S1 hi rounded | 0.126 | out/results.json | S1.hi=0.1257 -> 0.126 | MATCH |
| S1 p_sec rounded | 0.801 | out/results.json | S1.p_sec=0.8011 -> 0.801 | MATCH |
| S1 p_ctl | 0.698 | out/results.json | S1.p_ctl=0.698 | MATCH |
| S3 D rounded | 0.148 | out/results.json | S3.D=0.1475 -> 0.148 | MATCH |
| S3 lo rounded | 0.120 | out/results.json | S3.lo=0.1203 -> 0.120 | MATCH |
| S3 hi rounded | 0.175 | out/results.json | S3.hi=0.1745 -> 0.175 | MATCH |
| S3 n_cases | 2,893 | out/results.json | S3.n_cases | MATCH |
| S3 n_repos | 369 | out/results.json | S3.n_repos | MATCH |
| S3 p_sec rounded | 0.639 | out/results.json | S3.p_sec=0.6388 -> 0.639 | MATCH |
| S3 p_ctl rounded | 0.491 | out/results.json | S3.p_ctl=0.4913 -> 0.491 | MATCH |
| S4 D rounded | 0.152 | out/results.json | S4.D=0.1524 -> 0.152 | MATCH |
| S4 lo rounded | 0.119 | out/results.json | S4.lo=0.1193 -> 0.119 | MATCH |
| S4 hi rounded | 0.185 | out/results.json | S4.hi=0.1848 -> 0.185 | MATCH |
| S4 n_repos | 374 | out/results.json | S4.n_repos | MATCH |
| Guard point threshold | 0.015 | PREREG.md | §5 point ≥ 0.015 | MATCH |
| KILL CI-hi line | 0.05 | PREREG.md | §5 CI-hi < 0.05 | MATCH |
| S1 window days | 3 | PREREG.md | §5 S1 ±3 days | MATCH |
| All-fix D | 0.187 | out/results.json | D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl).D=0.187 | MATCH |
| All-fix lo rounded | 0.162 | out/results.json | D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl).lo=0.1615 -> 0.162 | MATCH |
| All-fix hi rounded | 0.213 | out/results.json | D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl).hi=0.2132 -> 0.213 | MATCH |
| All-fix n_cases / cases_total | 3,752 | out/results.json | descriptive.cases_total / all-fix n_cases | MATCH |
| All-fix n_repos | 427 | out/results.json | D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl).n_repos | MATCH |
| Repos with eligible_capped > 0 | 436 | out/repo_counts.json | count of repos with eligible_capped>0 | MATCH |
| Eligible but unscored repos | 9 | out/repo_counts.json vs out/matched.json | 436-427; all have no_issue_control=no_allfix_control=eligible_capped | MATCH |
| Eligible cases skipped (no control in either pool) in those 9 repos | 30 | out/repo_counts.json | sum of eligible_capped over the nine repos | MATCH |
| S2-construction D rounded | 0.142 | out/results.json | D_S2filter_v2rule (first-study S2 construction).D=0.1423 -> 0.142 | MATCH |
| S2-construction lo rounded | 0.112 | out/results.json | D_S2filter_v2rule (first-study S2 construction).lo=0.1117 -> 0.112 | MATCH |
| S2-construction hi rounded | 0.172 | out/results.json | D_S2filter_v2rule (first-study S2 construction).hi=0.1715 -> 0.172 | MATCH |
| S2-construction n_cases | 2,629 | out/results.json | D_S2filter_v2rule (first-study S2 construction).n_cases | MATCH |
| S2-construction n_repos | 356 | out/results.json | D_S2filter_v2rule (first-study S2 construction).n_repos | MATCH |
| v1-rule D rounded | 0.144 | out/results.json | D_issue_linked_v1rule (first-study path rule, no inline).D=0.1437 -> 0.144 | MATCH |
| v1-rule lo rounded | 0.115 | out/results.json | D_issue_linked_v1rule (first-study path rule, no inline).lo=0.1149 -> 0.115 | MATCH |
| v1-rule hi | 0.173 | out/results.json | D_issue_linked_v1rule (first-study path rule, no inline).hi=0.173 | MATCH |
| path-v2-no-inline D rounded | 0.141 | out/results.json | D_issue_linked_pathv2_no_inline.D=0.1409 -> 0.141 | MATCH |
| path-v2-no-inline lo | 0.112 | out/results.json | D_issue_linked_pathv2_no_inline.lo=0.112 | MATCH |
| path-v2-no-inline hi rounded | 0.170 | out/results.json | D_issue_linked_pathv2_no_inline.hi=0.1696 -> 0.170 | MATCH |
| OSV FIX D rounded | 0.151 | out/results.json | D_issue_linked_osv_FIX_type_cases.D=0.1508 -> 0.151 | MATCH |
| OSV FIX lo rounded | 0.093 | out/results.json | D_issue_linked_osv_FIX_type_cases.lo=0.0926 -> 0.093 | MATCH |
| OSV FIX hi rounded | 0.208 | out/results.json | D_issue_linked_osv_FIX_type_cases.hi=0.2077 -> 0.208 | MATCH |
| OSV FIX n_cases | 541 | out/results.json | D_issue_linked_osv_FIX_type_cases.n_cases | MATCH |
| OSV FIX n_repos | 111 | out/results.json | D_issue_linked_osv_FIX_type_cases.n_repos | MATCH |
| Non-merge D rounded | 0.138 | out/results.json | D_issue_linked_nonmerge_cases.D=0.1381 -> 0.138 | MATCH |
| Non-merge lo rounded | 0.110 | out/results.json | D_issue_linked_nonmerge_cases.lo=0.1095 -> 0.110 | MATCH |
| Non-merge hi rounded | 0.168 | out/results.json | D_issue_linked_nonmerge_cases.hi=0.1675 -> 0.168 | MATCH |
| Non-merge n_cases | 2,870 | out/results.json | D_issue_linked_nonmerge_cases.n_cases | MATCH |
| Non-merge n_repos | 364 | out/results.json | D_issue_linked_nonmerge_cases.n_repos | MATCH |
| Rogan–Gladen D rounded | 0.141 | out/results.json | D_corrected_rogan_gladen=0.1411 -> 0.141 | MATCH |
| Inline flips sec 0→1 | 17 | out/results.json | descriptive.inline_rule_flips_0_to_1.sec | MATCH |
| Inline flips ctl 0→1 | 41 | out/results.json | descriptive.inline_rule_flips_0_to_1.ctl_issue | MATCH |
| Cases without issue/PR control | 721 | out/results.json | descriptive.cases_without_issue_control | MATCH |
| Share without issue/PR control | 19.2% | out/results.json | 721/3752=0.1922 -> 19.2% | MATCH |
| Repos with cases only in dropped group | 53 | out/matched.json | unique case repos in dropped-only set (427-374) | MATCH |
| P(test\|sec) dropped cases | 0.638 | out/matched.json | mean(y) among 721 cases with n_ctrl_issue==0 = 0.6380027… | MATCH |
| P(test\|sec) kept cases | 0.627 | out/results.json | primary p_sec rounded; also mean(y) of 3,031 kept | MATCH |
| Issue/PR control slots | 12,510 | logs/extract.stdout | extract done: controls_issue 12510; also len(matched.controls_issue) | MATCH |
| Unique issue/PR control commits | 10,136 | out/matched.json | unique (repo,h) among controls_issue; also REVIEW_RESULT.md | MATCH |
| Control/case leakage | 0 | out/matched.json / REVIEW_RESULT.md | intersection of case and control (repo,h) keys | MATCH |
| Gate n per arm | 60 | out/results.json | label_counts.sec.n / ctl.n | MATCH |
| Gate correct per arm | 60 | out/results.json | label_counts.*.correct | MATCH |
| Gate accuracy | 1.000 | out/results.json | label_gate.acc_sec[0] / acc_ctl[0] | MATCH |
| Gate Wilson lo rounded | 0.940 | out/results.json | acc_sec[1]=0.9398281469657729 -> 0.940 | MATCH |
| Gate Wilson hi | 1.000 | out/results.json | label_gate.acc_*[2] | MATCH |
| Gate FN gap | 0.000 | out/results.json | label_gate.fn_gap | MATCH |
| Gate FP gap | 0.000 | out/results.json | label_gate.fp_gap | MATCH |
| Gate FN/FP limit | 0.10 | PREREG.md / LABELLING.md | \|FN gap\| and \|FP gap\| ≤ 0.10 | MATCH |
| Gate accuracy line | 0.90 | PREREG.md / LABELLING.md | accuracy ≥ 0.90 per arm | MATCH |
| Gate minimum labelled per arm | 54 | LABELLING.md | ≥ 54 per arm | MATCH |
| Sec label positives (FN denom) | 42 | out/results.json | label_counts.sec.pos | MATCH |
| Sec label negatives (FP denom) | 18 | out/results.json | label_counts.sec.neg | MATCH |
| Ctl label positives | 26 | out/results.json | label_counts.ctl.pos | MATCH |
| Ctl label negatives | 34 | out/results.json | label_counts.ctl.neg | MATCH |
| Sec FN count | 0/42 | out/results.json | label_counts.sec.fn / pos | MATCH |
| Sec FP count | 0/18 | out/results.json | label_counts.sec.fp / neg | MATCH |
| Ctl FN count | 0/26 | out/results.json | label_counts.ctl.fn / pos | MATCH |
| Ctl FP count | 0/34 | out/results.json | label_counts.ctl.fp / neg | MATCH |
| Sec FN Wilson hi rounded | 0.084 | RESULTS.md §3 | Wilson 0/42 hi 0.08380 -> 0.084 (not a JSON field; verified) | MATCH |
| Sec FP Wilson hi rounded | 0.176 | RESULTS.md §3 | Wilson 0/18 hi 0.17588 -> 0.176 | MATCH |
| Ctl FN Wilson hi rounded | 0.129 | RESULTS.md §3 | Wilson 0/26 hi 0.12873 -> 0.129 | MATCH |
| Ctl FP Wilson hi rounded | 0.102 | RESULTS.md §3 | Wilson 0/34 hi 0.10151 -> 0.102 | MATCH |
| Inline-only gate packets | 1 of the 120 | labelling/packet/L103.txt / out/label_key.SEALED.json / labeller_notes.md | L103 ctl, rule_y=1, label 1; diff has no test path (actix-files/CHANGES.md, src/lib.rs, src/named.rs) | MATCH |
| Path packets in the gate | 119 | derived: 120−1 inline-only | near-circular remark applies to the 119 path packets | MATCH |
| L103 rule_y | 1 | out/label_key.SEALED.json | L103.rule_y | MATCH |
| Notes template: modifies test code | 67 | labelling/labeller_notes.md | 67 notes contain 'modifies test code:' | MATCH |
| Notes template: production/docs/build only | 51 | labelling/labeller_notes.md | 51 notes contain 'production/docs/build files only' | MATCH |
| Notes with other wording | 2 | labelling/labeller_notes.md | L060 and L103 | MATCH |
| RESULTS.md over-count of second template (errata; not a paper claim) | 53 | RESULTS.md §3 vs labeller_notes.md | RESULTS said 53; notes file has 51; logged in errata, not used as a paper fact | MATCH |
| Packet cap, main gate | 800 | LABELLING.md | first 800 lines | MATCH |
| A5 rebuild cap | 5,000 | AMENDMENTS.md A5 | 5,000-line cap | MATCH |
| Truncated packets still cut | 3 | logs/a5_build.json | still_truncated_at_5000 | MATCH |
| Path-negative commits scanned | 13,384 | logs/a5_build.json | pool_yp0_commits_scanned | MATCH |
| Inline-only candidates | 82 | logs/a5_build.json | inline_only_candidates_total | MATCH |
| Inline-only selected | 30 | logs/a5_build.json / out/a5_results.json | inline_only_selected / inline_only.n | MATCH |
| Truncated packets | 8 | logs/a5_build.json / out/a5_results.json | truncated_main_packets / truncated.n | MATCH |
| A5 packets total | 38 | logs/a5_build.json / out/a5_results.json | packets / all.n | MATCH |
| A5 overlap | 0 | logs/a5_build.json | truncated_overlapping_inline | MATCH |
| A5 seed | 20261120 | AMENDMENTS.md A5 | random.Random(20261120) | MATCH |
| A5 inline agreement | 30/30 = 1.00 | out/a5_results.json | inline_only.agree/n/agreement | MATCH |
| A5 inline CP lo rounded | 0.884 | out/a5_results.json | inline_only.cp95[0]=0.8842966917779722 -> 0.884 | MATCH |
| A5 truncated agreement | 8/8 = 1.00 | out/a5_results.json | truncated.agree/n | MATCH |
| A5 truncated CP lo rounded | 0.631 | out/a5_results.json | truncated.cp95[0]=0.6305833524471807 -> 0.631 | MATCH |
| A5 all agreement | 38/38 = 1.00 | out/a5_results.json | all.agree/n | MATCH |
| A5 all CP lo rounded | 0.907 | out/a5_results.json | all.cp95[0]=0.9074872385841217 -> 0.907 | MATCH |
| A5 CP hi | 1.000 | out/a5_results.json | cp95[1] = 1.0 | MATCH |
| A5 rule1/label0 all | 0 | out/a5_results.json | all.rule1_label0 | MATCH |
| A5 rule0/label1 all | 0 | out/a5_results.json | all.rule0_label1 | MATCH |
| A5 labels all 1, security packets | 8 | out/a5_results.json | all.by_arm.sec.n | MATCH |
| A5 labels all 1, control packets | 30 | out/a5_results.json | all.by_arm.ctl.n | MATCH |
| GATE0 Leg B D rounded | 0.112 | out/gate0_results.json | fe_lpm.D=0.1122 -> 0.112 | MATCH |
| GATE0 Leg B lo rounded | 0.086 | out/gate0_results.json | fe_lpm.lo=0.0855 -> 0.086 | MATCH |
| GATE0 Leg B hi | 0.140 | out/gate0_results.json | fe_lpm.hi=0.14 displayed to 3dp | MATCH |
| GATE0 Leg B D exact | 0.1122 | out/gate0_results.json | fe_lpm.D | MATCH |
| GATE0 Leg B lo exact | 0.0855 | out/gate0_results.json | fe_lpm.lo | MATCH |
| GATE0 Leg B hi exact | 0.140 | out/gate0_results.json | fe_lpm.hi=0.14 | MATCH |
| GATE0 Leg B rows | 15,541 | out/gate0_results.json | fe_lpm.n_rows | MATCH |
| GATE0 Leg B repos | 374 | out/gate0_results.json | fe_lpm.n_repos | MATCH |
| GATE0 Leg B / primary | 0.80 | out/gate0_results.json | 0.1122/0.141=0.7957 -> 0.80 | MATCH |
| GATE0 Leg A D rounded | 0.102 | out/gate0_results.json | size_matched.D=0.1021 -> 0.102 | MATCH |
| GATE0 Leg A lo rounded | 0.069 | out/gate0_results.json | size_matched.lo=0.0686 -> 0.069 | MATCH |
| GATE0 Leg A hi rounded | 0.135 | out/gate0_results.json | size_matched.hi=0.1348 -> 0.135 | MATCH |
| GATE0 Leg A D exact | 0.1021 | out/gate0_results.json | size_matched.D | MATCH |
| GATE0 Leg A lo exact | 0.0686 | out/gate0_results.json | size_matched.lo | MATCH |
| GATE0 Leg A hi exact | 0.1348 | out/gate0_results.json | size_matched.hi | MATCH |
| GATE0 Leg A n_cases | 1,674 | out/gate0_results.json | size_matched.n_cases | MATCH |
| GATE0 Leg A n_repos | 319 | out/gate0_results.json | size_matched.n_repos | MATCH |
| GATE0 Leg A / primary | 0.72 | out/gate0_results.json | 0.1021/0.141=0.7241 -> 0.72 | MATCH |
| GATE0 Leg A share of primary cases | 55% | out/gate0_results.json | 1674/3031=0.5523 -> 55% | MATCH |
| GATE0 threshold 0.5×primary | 0.0705 | out/gate0_results.json / RESULTS.md | 0.5*0.141=0.0705 | MATCH |
| GATE0 adjacent D rounded | 0.116 | out/gate0_results.json | adjacent.D=0.1157 -> 0.116 | MATCH |
| GATE0 adjacent lo | 0.088 | out/gate0_results.json | adjacent.lo=0.088 | MATCH |
| GATE0 adjacent hi rounded | 0.143 | out/gate0_results.json | adjacent.hi=0.1433 -> 0.143 | MATCH |
| GATE0 adjacent n_cases | 2,606 | out/gate0_results.json | adjacent.n_cases | MATCH |
| GATE0 adjacent n_repos | 354 | out/gate0_results.json | adjacent.n_repos | MATCH |
| GATE0 repo-equal size-matched rounded | 0.109 | out/gate0_results.json | size_matched_repo_equal_avg=0.1089 -> 0.109 | MATCH |
| GATE0 line-size share of gap, lo | 20% | RESULTS.md §5 / out/gate0_results.json | 1-0.80 (Leg B point ratio), exploratory | MATCH |
| GATE0 line-size share of gap, hi | 28% | RESULTS.md §5 / out/gate0_results.json | 1-0.72 (Leg A point ratio), exploratory | MATCH |
| GATE0 L-bin edges listed | 0, 1–2, 3–5, 6–10, 11–20, 21–50, 51–100, 101–300, 301+ | GATE0.md | Frozen L bins | MATCH |
| Critic independent B | 1000 | REVIEW_RESULT.md | B = 1000, my seed | MATCH |
| Critic independent CI | [0.113, 0.169] | REVIEW_RESULT.md | bootstrap [0.113, 0.169] | MATCH |
| Critic independent SE | 0.0141 | REVIEW_RESULT.md | SE 0.0141 | MATCH |
| Study 1 primary G | −0.139 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | G −0.139 | MATCH |
| Study 1 G lo | −0.182 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | CI [−0.182, −0.098] | MATCH |
| Study 1 G hi | −0.098 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | CI [−0.182, −0.098] | MATCH |
| Study 1 P(sec) | 0.555 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | P 0.555 vs 0.416 | MATCH |
| Study 1 P(ctl) | 0.416 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | P 0.555 vs 0.416 | MATCH |
| Study 1 n_cases | 1,505 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | 1,505 cases | MATCH |
| Study 1 n_repos | 190 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | 190 repos | MATCH |
| Study 1 S1 G | −0.060 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | S1 −0.060 [−0.101, −0.019] | MATCH |
| Study 1 S1 lo | −0.101 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | S1 CI | MATCH |
| Study 1 S1 hi | −0.019 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | S1 CI | MATCH |
| Study 1 S2 G | −0.077 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | S2 −0.077 [−0.128, −0.029] | MATCH |
| Study 1 S2 lo | −0.128 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | S2 CI | MATCH |
| Study 1 S2 hi | −0.029 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | S2 CI | MATCH |
| Study 1 flipped all-fix | +0.139 | derived from study 1 G | −(−0.139) | MATCH |
| Study 1 flipped S2 | +0.077 | derived from study 1 S2 G | −(−0.077) | MATCH |
| Study 1 S2 flipped CI lo | 0.029 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | sign flip of G hi −0.029 | MATCH |
| Study 1 S2 flipped CI hi | 0.128 | c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md | sign flip of G lo −0.128 | MATCH |
| Study 1 flipped S1 | +0.060 | derived from study 1 S1 G | −(−0.060) | MATCH |
| Study 1 FN gap | 0.115 | c_vfc_tests/REVIEW_RESULT.md / confirm PREREG.md §9 | 3/26 vs 0/16, gap 0.115 | MATCH |
| Study 1 FN counts | 3/26 vs 0/16 | c_vfc_tests/REVIEW_RESULT.md | security 3/26, control 0/16 | MATCH |
| Study 1 miss classes | 2 Rust inline + 1 *.unit.ts | c_vfc_tests/REVIEW_RESULT.md | Rust inline mod tests ×2 and *.unit.ts ×1 | MATCH |
| Study 1 original H1 line | 10 percentage points | c_vfc_tests/PREREG.md §1 | by at least 10 percentage points | MATCH |
| Study 1 planned repos | 200 | c_vfc_tests/PREREG.md §3 | first 200 that clone | MATCH |
| Study 1 hold-out positions | 0–299 / 300 | PREREG.md §3 / data/sample_order_confirm.json | first_study_positions_excluded=300 | MATCH |
| Hold-out clone-failure bound | 100 | PREREG.md §3 | superset unless f > 100 | MATCH |
| Surviving first-study clone logs | 46 | PREREG.md §9 | 46 attempts whose log survives | MATCH |
| Threat rate for hold-out | 33% | REVIEW_PLAN.md / RESULTS.md §6 | ~33% would threaten f≤100 | MATCH |
| Frame repos ≥5 OSV fixes | 900 | c_vfc_tests/logs_structure.json / PREREG.md | repos_ge5=900 | MATCH |
| OSV export date | 18 November 2026 | PREREG.md / SCREEN.md / RESULTS.md §8 | OSV export of 2026-11-18 | MATCH |
| Ecosystems in frame | eight | PREREG.md / first-study PREREG.md | PyPI, npm, Go, Maven, crates.io, Packagist, RubyGems, NuGet | MATCH |
| HEAD-equal to excluded (dropped) | 2 | PREREG.md §3 / data/sample_order_confirm.json | answerdev/answer, vendure-ecommerce/vendure | MATCH |
| HEAD-duplicates dropped | 6 | PREREG.md §3 / data/sample_order_confirm.json | 6 remaining-repo duplicates; dropped dict has 8 keys = 2+6 | MATCH |
| Candidates after drops | 592 | PREREG.md §3 / data/sample_order_confirm.json | len(order)=592 | MATCH |
| Sample seed / shuffle | 20261119 | data/sample_order_confirm.json | seed=20261119 | MATCH |
| Target cloned repos N_REPOS | 450 | PREREG.md §3 / SCREEN.md | first 450 that clone | MATCH |
| Clone attempts | 451 | logs/repo_timing_clone.csv / logs/clone.stdout | 451 rows; 'cloned 450 of attempted 451' | MATCH |
| Clone successes | 450 | logs/clone.stdout / repo_timing_clone.csv | status ok=450 | MATCH |
| Clone failures | 1 | logs/repo_timing_clone.csv | apache/tomcat55 status=failed | MATCH |
| Clone timeouts | 0 | logs/repo_timing_clone.csv / RESULTS.md §6 | 0 timeouts | MATCH |
| Clone too-big | 0 | logs/repo_timing_clone.csv / RESULTS.md §6 | 0 too_big | MATCH |
| Clone failure rate | 0.2% | RESULTS.md §6 | 1/451=0.2217% -> 0.2% | MATCH |
| Clone size cap | 4 GB | PREREG.md §3 | > 4 GB | MATCH |
| Clone timeout | 20-minute | PREREG.md §3 | 20-min timeout | MATCH |
| Shallow since | 2016-01-01 | PREREG.md §3 | --shallow-since=2016-01-01 | MATCH |
| Case author-time floor | 2016-07-01 | PREREG.md §3 | author time ≥ 2016-07-01 | MATCH |
| Per-repo case cap | 30 | PREREG.md §2–3 | ≤ 30 cases per repo | MATCH |
| Controls per case (cap) | 5 | PREREG.md §2 | 5 per case | MATCH |
| Matching window days | 180 | PREREG.md §2 | ±180 days | MATCH |
| Commit-level hold-out drops | 0 | out/repo_counts.json (sum) | first_study_commit_matches_dropped=0 and cross_repo_duplicate_cases_dropped=0 | MATCH |
| Inline files checked cap | 20 | PREREG.md §2 | up to 20 changed production .rs files | MATCH |
| Screen planning true D | 0.04 | SCREEN.md §4 / logs/power_confirm.json | true D ≈ 0.04 planning case | MATCH |
| Screen P(GO) at 0.04 | 0.47 | logs/power_confirm.json | OC 0.04 GO=0.472 -> 0.47 | MATCH |
| A5.sha256 prefix length | 7,159 | RESULTS.md §7 / A5.sha256 / AMENDMENTS.md | first 7,159 bytes; file is 8,633 bytes | MATCH |
| AMENDMENTS.md total bytes (in conflict note only if used) | 8,633 | AMENDMENTS.md / REVIEW_RESULT.md | 8,633 bytes after later appends; not a paper claim unless stated | MATCH |
| Extract wall s | 974 | logs/extract_mem.json / RESULTS.md §7 | wall_s=974 | MATCH |
| Extract CPU s | 689 | logs/extract_mem.json / RESULTS.md §7 | cpu_s=689 | MATCH |
| Extract peak RSS rounded | 0.75 GB | logs/extract_mem.json | peak_rss_gb=0.748 -> 0.75 | MATCH |
| Score wall s | 2 | logs/score_mem.json / RESULTS.md | wall_s=2 | MATCH |
| Score peak RSS rounded | 0.05 GB | logs/score_mem.json | peak_rss_gb=0.053 -> 0.05 | MATCH |
| Score clock | 7:46 AM ET | RESULTS.md / logs/score.stdout (UTC 12:46) | 20 November 2026 | MATCH |
| GATE0 A4 abort clock | 8:05 AM ET | AMENDMENTS.md A6 / logs/MEM_ABORT_gate0_A4 | Fri Nov 20 13:05:07 2026 UTC | MATCH |
| GATE0 abort MemAvailable bytes | 2,588,999,680 | logs/MEM_ABORT_gate0_A4 | avail 2588999680 | MATCH |
| Watchdog MemAvailable line | 3 GB | AMENDMENTS.md A3/A4 | MemAvailable ≥ 3 GB (A4); abort below 3 GB | MATCH |
| GATE0 A6 window | 8:20–9:41 AM ET | RESULTS.md §5 / AMENDMENTS.md A6 / logs/gate0.stdout | 13:20–14:41 UTC | MATCH |
| GATE0 A6 wall s | 4,875 | logs/gate0.stdout / RESULTS.md §5 | gate0 wall 4875s | MATCH |
| GATE0 A6 peak RSS rounded | 0.26 GB | logs/gate0_mem.json | peak_rss_gb=0.261 -> 0.26 | MATCH |
| GATE0 A6 exit | 0 | AMENDMENTS.md A6 / RESULTS.md §5 / logs/gate0.stdout | exit 0 | MATCH |
| nice level | 19 | AMENDMENTS.md / PREREG.md | nice -n 19 | MATCH |
| Box restore time | 6:16 PM ET | c_vfc_tests/RESULTS_RECONSTRUCTED.md / PREREG.md §9 | 18 November 2026 ~6:16 PM ET | MATCH |
| Plan-review date | 18 November 2026 | REVIEW_PLAN.md | ~10:35 PM ET | MATCH |
| Result-review / paper date | 20 November 2026 | REVIEW_RESULT.md / paper date line | America/New_York | MATCH |
| Li & Paxson year | 2017 | references.bib / https://doi.org/10.1145/3133956.3134072 | CCS '17 | MATCH |
| Almeida & Andrade year | 2025 | references.bib / https://doi.org/10.5753/jbcs.2025.4675 | JBCS 2025 | MATCH |
| Almeida volume/issue/pages | 31(1):294–309 | https://journals-sol.sbc.org.br/index.php/jbcs/article/view/4675 | vol. 31 no. 1 pp. 294–309 | MATCH |
| Hanna et al. / Zhang et al. year | 2026 | https://arxiv.org/abs/2604.26892 and https://arxiv.org/abs/2609.07224 | arXiv dates 2026 | MATCH |
| Zhang ASE year in venue | 41st / ASE '26 | https://arxiv.org/abs/2609.07224 | ASE '26 Munich | MATCH |
| PREREG.md#body hash prefix | 27abe3ec…0425 | PREREG.md / PREREG.sha256 | full 27abe3ecddbfa3e60c00f93969c6ff57a23a011e940a4f89ecdb0eb14ae30425 | MATCH |
| PREREG.md#body hash full (reproducibility) | 27abe3ecddbfa3e60c00f93969c6ff57a23a011e940a4f89ecdb0eb14ae30425 | PREREG.sha256 | PREREG.md#body | MATCH |
| labels.csv hash prefix | 3d3fd8c7…4cc0 | AMENDMENTS.md LABELS | 3d3fd8c70255744cb8f491d864f0e8bb6440bca9b1b30330f7d094cc48884cc0 | MATCH |
| a5_labels.csv hash prefix | 559f8f23…801e | AMENDMENTS.md LABELS-A5 | 559f8f2306866ae092d5c88fd39ff35d87e4398f090e2e1a707da44f858a801e | MATCH |
| A5 prefix hash | 772cc1d2…916a | A5.sha256 / head -c 7159 AMENDMENTS.md | 772cc1d205968a22ae47d79dadda120eccc42d58ec070e8fc19cab07d826916a | MATCH |
| E1 primary D exact | 0.0854 | depth/out/e1_results.json | primary_D_issue_linked.D | MATCH |
| E1 primary CI lo exact | 0.0416 | depth/out/e1_results.json | primary_D_issue_linked.lo | MATCH |
| E1 primary CI hi exact | 0.1303 | depth/out/e1_results.json | primary_D_issue_linked.hi | MATCH |
| E1 primary D rounded 3dp | 0.085 | depth/out/e1_results.json | round_half_up(D=0.0854, 3)=0.085 | MATCH |
| E1 primary CI lo rounded 3dp | 0.042 | depth/out/e1_results.json | round_half_up(lo=0.0416, 3)=0.042 | MATCH |
| E1 primary CI hi rounded 3dp | 0.130 | depth/out/e1_results.json | round_half_up(hi=0.1303, 3)=0.130 | MATCH |
| E1 p_sec exact | 0.2834 | depth/out/e1_results.json | primary_D_issue_linked.p_sec | MATCH |
| E1 p_ctl exact | 0.198 | depth/out/e1_results.json | primary_D_issue_linked.p_ctl | MATCH |
| E1 p_sec rounded 3dp | 0.283 | depth/out/e1_results.json | round_half_up(p_sec=0.2834, 3)=0.283 | MATCH |
| E1 n_cases | 914 | depth/out/e1_results.json | primary_D_issue_linked.n_cases | MATCH |
| E1 n_repos | 185 | depth/out/e1_results.json | primary_D_issue_linked.n_repos | MATCH |
| E1 safe-line points (9) | 9 | depth/out/e1_results.json | round(D=0.0854 to pp) = 9 | MATCH |
| E1 safe-line P(sec) % (28) | 28 | depth/out/e1_results.json | round(p_sec=0.2834 to %) = 28 | MATCH |
| E1 safe-line P(ctl) % (20) | 20 | depth/out/e1_results.json | round(p_ctl=0.198 to %) = 20 | MATCH |
| E1 safe-line CI lo pp (4) | 4 | depth/out/e1_results.json | round(lo=0.0416 to pp) = 4 | MATCH |
| E1 safe-line CI hi pp (13) | 13 | depth/out/e1_results.json | round(hi=0.1303 to pp) = 13 | MATCH |
| E1 eligible cases | 1,512 | depth/out/e1_results.json | descriptive.cases_total | MATCH |
| E1 cases without issue control | 598 | depth/out/e1_results.json | descriptive.cases_without_issue_control | MATCH |
| E1 coverage share of cases | 60% | depth/out/e1_results.json | 914/1512=0.604497 -> 60% | MATCH |
| E1 cloned repos with a control | 185 of 300 | depth/out/e1_results.json / E1_RESULTS.md / e1_clone_status.json | n_repos=185; 300 ok clones | MATCH |
| E1 clone attempts / OK / alias / failed | 303 / 300 / 2 / 1 | depth/logs/e1_clone_status.json | n=303; ok=300; alias=2; failed=1 | MATCH |
| Half-size line L | 0.0705 | depth/DEPTH_PLAN.md / out/results.json | 0.5 * 0.141 = 0.0705 | MATCH |
| E1 point clears L by | 0.015 | depth/out/e1_results.json / E1_RESULTS.md | 0.0854-0.0705=0.0149 -> 0.015 | MATCH |
| E1 realized SE | 0.0226 | depth/out/e1_results.json | descriptive.realized_SE | MATCH |
| E1 screen SE at keep 0.40 | 0.0207 | depth/DEPTH_PLAN.md / E1_RESULTS.md | power at keep 0.40 | MATCH |
| E1 S1 D/CI/n/rates | 0.052 [0.010, 0.094]; 914/185; 0.452 vs 0.400 | depth/out/e1_results.json | S1 D=0.0523 lo=0.0103 hi=0.0943 p=0.4519/0.3996 | MATCH |
| E1 S3 D/CI/n/rates | 0.072 [0.035, 0.107]; 771/180; 0.250 vs 0.179 | depth/out/e1_results.json | S3 D=0.0717 lo=0.0351 hi=0.107 n=771/180 | MATCH |
| E1 S4 D/CI | 0.081 [0.038, 0.126]; 185 repos | depth/out/e1_results.json | S4 D=0.0813 lo=0.0382 hi=0.126 | MATCH |
| E1 S5 D/CI/n/rates | 0.136 [0.073, 0.194]; 474/127; 0.378 vs 0.242 | depth/out/e1_results.json | S5 D=0.136 lo=0.0729 hi=0.1942 | MATCH |
| E1 S5 exact interval | 0.1360 [0.0729, 0.1942] | depth/out/e1_results.json | guards.S5 / descriptive.D_direct_score1337_cases | MATCH |
| E1 S5 SE and share | 0.0309; 51.9% | depth/out/e1_report.json | E1c_S5.SE=0.0309; share=0.5186 | MATCH |
| E1 all-fix D | 0.0663 [0.0378, 0.0963]; 1,512/261 | depth/out/e1_results.json | descriptive.D_allfix_controls | MATCH |
| E1 v1 rule D | 0.0790 [0.0372, 0.1232] | depth/out/e1_results.json | descriptive.D_v1_rule | MATCH |
| E1 path v2 no inline D | 0.0858 [0.0420, 0.1307] | depth/out/e1_results.json | descriptive.D_pathv2_no_inline | MATCH |
| E1 non-merge D | 0.0746 [0.0305, 0.1186]; 848/179 | depth/out/e1_results.json | descriptive.D_nonmerge_cases | MATCH |
| E1 C/C++ D | 0.0803 [0.0214, 0.1416]; 353/64; 0.179 vs 0.098 | depth/out/e1_results.json | descriptive.D_C_Cpp_repos | MATCH |
| E1 non-C/C++ D | 0.0886 [0.0259, 0.1489]; 561/121; 0.349 vs 0.261 | depth/out/e1_results.json | descriptive.D_non_C_Cpp_repos | MATCH |
| E1 Prospector D | 0.0309 [−0.0152, 0.0820]; 440/117; 0.031, CI −0.015 to 0.082 | depth/out/e1_results.json | descriptive.D_prospector_score65to240_cases | MATCH |
| E1-b C/C++ HEAD-tree | 93/99 (0.94) | depth/out/e1_report.json | C_Cpp {'repos': 99, 'with_test_path': 93, 'share': 0.9394} | MATCH |
| E1-b other HEAD-tree | 180/201 (0.90) | depth/out/e1_report.json | other {'repos': 201, 'with_test_path': 180, 'share': 0.8955} | MATCH |
| E1-b ls-tree failures | 0 | depth/out/e1_report.json | E1b_ls_tree_failures | MATCH |
| E1 within-59-repo points (W3) | 0.087 vs 0.037; 59 repos | depth/E1_RESULTS.md W3 / REVIEW_RESULT_E1.md | exploratory; difference not tested | MATCH |
| E1 within-59-repo CIs (Critic) | 0.087 [0.010, 0.176] vs 0.037 [−0.031, 0.110] | depth/REVIEW_RESULT_E1.md | not a field in e1_results.json | MATCH |
| Official E1 CI (kept) | [0.0416, 0.1303] | depth/out/e1_results.json | primary_D_issue_linked lo/hi; paper no longer cites Critic's separate [0.042, 0.129] recompute as a match | MATCH |
| E1 score threshold / direct score | 65; 1337; 1–240 | depth/prior_art/morefixes_env.sample / morefixes_DataDictionary.md / DEPTH_PLAN.md | MIN_COMMIT_SCORE=65; score 1337 direct, 1-240 Prospector | MATCH |
| MoreFixes frame overlap | 831 of 900; 2,275 of 3,752; 83 prefix drops | depth/out/e1_overlap.json / DEPTH_PLAN.md | frame900=831; cases_in_reliable=2275; conf_cases=3752 | MATCH |
| E1 eligible-repo pre-clone frame | 2,022 repos / 22,401 commits; 15 mega-repos; 2,007 shuffled; seed 20261120 | depth/DEPTH_PLAN.md | outcome-blind frame, already built | MATCH |
| Mega-repo commit cutoff | 150,000 | depth/DEPTH_PLAN.md | > 150,000 commits excluded | MATCH |
| E1 chain wall / clone / extract / score | 960 s; 10 min 15 s; 5 min 17 s; 1 s; HEAD-tree 2 s | depth/E1_RESULTS.md | chain total 960 s | MATCH |
| E1 mem peaks | 0.19 GB / 3.10 GB; 0.647 GB / 4.35 GB; 0.036 GB / 10.95 GB | depth/E1_RESULTS.md | watchdog peaks clone/extract/score | MATCH |
| Repos lacking issue control among 300 clones | 115 | depth/out/e1_results.json | 300-185=115 | MATCH |
| E2 confirmatory call cells | 6 of 6; Holm-significant in 5 of 6 | depth/out/e2_results.json | evaluable=['Go', 'Maven', 'Other', 'Packagist', 'PyPI', 'npm']; reason=all 6 cells D > 0; Holm-significant in ['Go', 'Maven', 'Other', 'PyPI', 'npm'] | MATCH |
| E2 Q / df / p | 16.75; 5; 0.005 | depth/out/e2_results.json | Q=16.748, dof=5, Q_p=0.005 | MATCH |
| E2 LOO minimum D | 0.131 | depth/out/e2_results.json | min LOO D = 0.1307 (PyPI 0.1307) | MATCH |
| E2 LOO minimum CI-lo | 0.100 | depth/out/e2_results.json | min LOO lo = 0.0999 (PyPI 0.0999) | MATCH |
| E2 Packagist | 0.041 [−0.007, 0.096]; 571/55; Holm p 0.122 | depth/out/e2_results.json | D=0.0407 lo=-0.0074 hi=0.0957; holm=0.1218 | MATCH |
| E2 Go cell | 0.160 [0.106, 0.213]; 474/67; LOO 0.137 [0.106, 0.168] | depth/out/e2_results.json | cells.Go / loo.Go | MATCH |
| E2 Maven cell | 0.163 [0.056, 0.251]; 376/56; LOO 0.138 [0.109, 0.167]; Holm 0.0021 | depth/out/e2_results.json | cells.Maven | MATCH |
| E2 PyPI cell | 0.172 [0.112, 0.238]; 752/82; LOO 0.131 [0.100, 0.161] | depth/out/e2_results.json | cells.PyPI | MATCH |
| E2 npm cell | 0.156 [0.100, 0.210]; 649/79; LOO 0.137 [0.106, 0.170] | depth/out/e2_results.json | cells.npm | MATCH |
| E2 Other cell | 0.173 [0.097, 0.261]; 209/35; LOO 0.139 [0.109, 0.168]; Holm 0.0001 | depth/out/e2_results.json | cells.Other | MATCH |
| E2 Other members (outcome-blind) | NuGet 52/6 + RubyGems 60/16 + crates.io 97/13 = 209/35 | depth/DEPTH_PLAN.md / out/e2_cells.json | registered cell construction | MATCH |
| E2 repos spanning >1 ecosystem | 18 | depth/DEPTH_PLAN.md | outcome-blind | MATCH |
| E2 safe-line ranges | 4 to 17 points; 13–16 points; 4 points, CI −1 to 10 | depth/E2_RESULTS.md safe line / e2_results.json | pp rounding of cell D's and Packagist CI | MATCH |
| E2 Holm tiny p displayed | < 0.0001 | depth/E2_RESULTS.md / e2_results.json holm_p=0.0 for Go, npm, PyPI | reported as in E2_RESULTS.md | MATCH |
| E2 E1-data call | NOT_EVALUABLE; 2 evaluable cells | depth/out/e2_results.json | 2 evaluable cells < 4 | MATCH |
| E2 E1 C/C++ cell | 0.080 [0.021, 0.142]; 353/64; raw p 0.009 | depth/out/e2_results.json | D=0.0803; raw_p=0.00882 | MATCH |
| E2 E1 Other cell | 0.105 [−0.005, 0.215]; 214/38; raw p 0.062 | depth/out/e2_results.json | D=0.1047; raw_p=0.0621 | MATCH |
| E2 E1 Python / JS/TS / PHP / Java/Kotlin / Go | 0.197 [−0.014, 0.282] 85/15; 0.082 [−0.046, 0.197] 96/24; −0.014 [−0.035, 0.000] 89/16; 0.043 [−0.114, 0.195] 51/16; 0.067 [−0.095, 0.246] 26/12 | depth/out/e2_results.json | E1_by_language_family.cells (below minimums) | MATCH |
| E2 E1 LOO | without C/C++ 0.089 [0.026, 0.149]; without Other 0.080 [0.034, 0.124] | depth/out/e2_results.json | E1_by_language_family.loo | MATCH |
| E2 wall / mem | ≈ 2 s; 0.035 GB; 10.9 GB | depth/E2_RESULTS.md | run facts | MATCH |
| E2 cell minimums | 150 cases; 25 repos; 4 evaluable cells | depth/DEPTH_PLAN.md | registered minimums | MATCH |
| E3 D_new exact | 0.1696 [0.1433, 0.1964] | depth/out/e3_results.json | joint.D_new | MATCH |
| E3 D_new rounded | 0.170 [0.143, 0.196] | depth/out/e3_results.json | r3=0.170 [0.143, 0.196] | MATCH |
| E3 P_newtest rates exact | 0.4847 vs 0.3151 | depth/out/e3_results.json | descriptive.P_newtest_sec / P_newtest_ctl | MATCH |
| E3 P_newtest rounded | 0.485 vs 0.315; 48% vs 32% | depth/out/e3_results.json | r3=0.485 vs 0.315 | MATCH |
| E3 D_other exact | −0.0286 [−0.0495, −0.0083] | depth/out/e3_results.json | joint.D_other | MATCH |
| E3 D_other rounded | −0.029 [−0.050, −0.008] | depth/out/e3_results.json | r3=-0.029 [-0.050, -0.008] | MATCH |
| E3 share exact | 1.2027 [1.0516, 1.3997] | depth/out/e3_results.json | joint.share | MATCH |
| E3 share rounded / wording | 1.20 [1.05, 1.40]; mainly new tests | depth/out/e3_results.json | share_wording=mainly new tests (share 1.20, 95% CI 1.05-1.40) | MATCH |
| E3 FE guard exact | 0.1403 [0.1139, 0.1653]; 15,541 / 374 | depth/out/e3_results.json | fe_guard | MATCH |
| E3 FE guard rounded | 0.140 [0.114, 0.165] | depth/out/e3_results.json | r3=0.140 [0.114, 0.165] | MATCH |
| E3 D check matches confirmatory | 0.141 [0.113, 0.170] | depth/out/e3_results.json joint.D / out/results.json | D=0.141 lo=0.1125 hi=0.1697 | MATCH |
| E3 D_new via a only | 0.070 [0.050, 0.090] (JSON 0.0696 [0.0501, 0.0899]) | depth/out/e3_results.json | descriptive.D_new_via_a_only (new test files) | MATCH |
| E3 other-edit rates | 0.142 vs 0.171 | E3_RESULTS.md; verified from matched.json + e3_classified.json | Pother sec 0.142197, ctl mean 0.170780 | MATCH |
| E3 classifier counts | 6,676 unique; NEWTEST 4,558 (a 1,312; b 3,201; c 45); other 2,118 | depth/out/e3_classified.json / E3_RESULTS.md / e3_disclosures.json | n_classified=6676; via_b=3201 | MATCH |
| E3 inline-Rust share | 45/6,676 (0.7%) | depth/E3_RESULTS.md / e3_classified.json | rule (c) 45 of 6676 | MATCH |
| E3 gate n / correct / acc | 50+50; 45 and 47; 0.90 and 0.94 | depth/out/e3_results.json | acc_sec=0.9; acc_ctl=0.94 | MATCH |
| E3 Wilson exact | [0.7864, 0.9565] and [0.8378, 0.9794] | depth/out/e3_disclosures.json | wilson.sec / wilson.ctl | MATCH |
| E3 Wilson rounded 3dp | [0.786, 0.957] and [0.838, 0.979] | depth/out/e3_disclosures.json | half-up 3 dp | MATCH |
| E3 Wilson disclosure lo | 0.79 and 0.84 | depth/E3_RESULTS.md / REVIEW_RESULT_E3.md | required disclosure; 0.7864 and 0.8378 rounded to 2 dp | MATCH |
| E3 FN/FP counts and rates | 5/39=0.128; 3/31=0.097; FN gap 0.031; FP 0/11 and 0/19; FP gap 0.000 | depth/out/e3_results.json | fn_gap=0.0314; fp_gap=0.0; counts={'sec': {'correct': 45, 'n': 50, 'fn': 5, 'pos': 39, 'fp': 0, 'neg': 11}, 'ctl': {'correct': 47, 'n': 50, 'fn': 3, 'pos': 31, 'fp': 0, 'neg': 19}} | MATCH |
| E3 disagreements | 8; P007 P020 P031 P057 P064 sec; P033 P048 P056 ctl | depth/out/e3_disclosures.json / E3_RESULTS.md | n_disagree=8 | MATCH |
| E3 gate recall (descriptive) | about 0.87 sec / 0.90 ctl | depth/E3_RESULTS.md | (39-5)/39=0.8718; (31-3)/31=0.9032 | MATCH |
| E3 gate accuracy floor / n floor / gap limit | 0.85; 45; 0.15 | depth/DEPTH_PLAN.md / E3_RESULTS.md | registered gate | MATCH |
| E3 inline-Rust gate packets | 0 of 8; 0 packets | depth/out/e3_disclosures.json rust / E3_RESULTS.md | packets_with_inline_note=0; disagreements_explained=[] | MATCH |
| E3 config-file hits | 0 / 3,201; looser name match 44 | depth/out/e3_disclosures.json; looser 44 from E3_RESULTS.md only | hits=0; via_b=3201 | MATCH |
| E3 blinding | 14/100; 0.03 FN gap | depth/E3_RESULTS.md / depth/REVIEW_PLAN.md | not a JSON field | MATCH |
| E3 labels delivered | 100 rows; 70 ones, 30 zeros | depth/AMENDMENTS.md LABELS-E3 / REVIEW_RESULT_E3.md | labels.csv 100/100 | MATCH |
| E3 UNCERTAIN / param-row descriptive | 3 UNCERTAIN (0/3 agree); without them 45/49 and 47/48; 7 param-row zeros (7/7 agree) | depth/E3_RESULTS.md / e3_disclosures.json | uncertain=['P007', 'P048', 'P056']; param_row=['P001', 'P018', 'P028', 'P030', 'P042', 'P060', 'P062'] | MATCH |
| E3 packet seed | 20261121 | depth/DEPTH_PLAN.md / E3_RESULTS.md / AMENDMENTS A4 | P001–P100 | MATCH |
| E3 issue-linked control slots | 12,510 | depth/E3_RESULTS.md / out/results.json (same confirmatory sample) | already in confirmatory results | MATCH |
| E3 safe-line points | 17; 14–20; 3; 1–5 | depth/out/e3_results.json / E3_RESULTS.md safe line | pp rounding of D_new and D_other | MATCH |
| E3 run facts | 144 s; classify 87 s; score 44 s; peak RSS 0.12 GB; min MemAvailable 8.89 GB | depth/E3_RESULTS.md | chain wall and watchdog lower bounds | MATCH |
| E3 share line (reporting) | 0.5 | depth/e3_decide.py share_wording / DEPTH_PLAN.md | mainly new tests iff share CI-lo >= 0.5 | MATCH |
| Targeted searches N | 8 | depth/PRIOR_ART.md | not found in 8 targeted searches (Nov 20, 2026) | MATCH |
| Li & Paxson median LOC | 7 vs 16 | depth/prior_art/lipaxson_login.txt / PRIOR_ART.md | median security 7 LOC vs 16 LOC general bug fixes | MATCH |
| Li & Paxson incomplete / regressive | about 7%; about 5% | depth/prior_art/lipaxson_login.txt | extrapolated estimates, lines 330–331 and 393–394 | MATCH |
| Reis & Abreu test-file share | 19.99% of 33,866 files in 8,057 security commits; 110k non-security | depth/prior_art/secbench_reis.txt Table 3 / arXiv:2110.09635 | 19.99% are test files | MATCH |
| CleanVul non-vuln shares | 41.2% test-related; 38.2% bug fixes | depth/prior_art/cleanvul.txt / arXiv:2411.17274 | manually reviewed VFCs | MATCH |
| Fixseeker VFC count | 11,900 VFCs; six languages | depth/prior_art/fixseeker.txt / arXiv:2503.20265 | empirical study size | MATCH |
| PatchEval CVE count | 1,000 CVEs | depth/prior_art/patcheval.txt / arXiv:2511.11019 | Go/JS/Python benchmark | MATCH |
| Vul4J counts | 1,803 fix commits; 912 vulnerabilities; 79 reproducible | depth/prior_art/vul4j.txt / MSR 2022 PDF | selection, not a co-change rate | MATCH |
| MoreFixes Zenodo record / DOI suffix | 20776007; 10.5281; 10.1145/3663533.3664036 | https://doi.org/10.1145/3663533.3664036 (researchr); DEPTH_PLAN.md; E1_RESULTS.md | v4 record 20776007, PROMISE 2024 DOI | MATCH |
| MoreFixes / PROMISE year and date | 2024; 16 Jul 2024; June 20, 2026 v4; 2026-06-02 | researchr PROMISE 2024 page; DEPTH_PLAN.md | paper 2024, dump CVEs to 2026-06-02 | MATCH |
| v2 paper date | 21 November 2026 | paper YAML date; E3 review 21 November 2026 | America/New_York | MATCH |
| PRIOR_ART search date | 20 November 2026 / Nov 20, 2026 | depth/PRIOR_ART.md | all 8 searches on Nov 20, 2026 | MATCH |
| E2 Packagist LOO | 0.164 [0.134, 0.195] | depth/out/e2_results.json | loo.Packagist D=0.1643 lo=0.1343 hi=0.1954 | MATCH |
| E1 screen keep rate | 0.40 | depth/DEPTH_PLAN.md / E1_RESULTS.md | screen SE 0.0207 at keep 0.40 | MATCH |
| Official E1 3dp rounding (not a separate recompute) | 0.085 [0.042, 0.130] | depth/out/e1_results.json | half-up of 0.0854 [0.0416, 0.1303] | MATCH |
| E3_PLAN.md sha | 0e1a170a…29e8 | depth/E3.sha256 / sha256sum depth/E3_PLAN.md | 0e1a170aa29cc3478e5ca7d2e022e9f68c9d1f9a86e25a355bcf5ffa2b2529e8; sha256sum -c OK | MATCH |
| e3_decide.py sha | c2847751…bd921 | depth/E3.sha256 / sha256sum depth/e3_decide.py | c2847751e9a77db4c82fe202cdbd678d0036a46aa45b23cc0a273cdbb9bbd921; sha256sum -c OK | MATCH |
| E3.sha256 write time | 13:19 UTC / 8:19 AM ET, 21 November 2026 | stat depth/E3.sha256; depth/AMENDMENTS.md E3 HASH | mtime 2026-11-21 13:19:21.225798935 +0000 = 8:19:21 AM ET; paper uses 13:19 UTC / 8:19 AM ET | MATCH |
| e3_results.json write time | 13:28 UTC / 8:28 AM ET, 21 November 2026 | stat depth/out/e3_results.json; depth/logs/e3_chain.log | mtime 2026-11-21 13:28:37.483058567 +0000 = 8:28:37 AM ET; score end 08:28:37 ET; paper uses 13:28 UTC / 8:28 AM ET | MATCH |
| Projected SE(share) | 0.15; 0.146 | depth/E3_PLAN.md; depth/out/power_depth.json | SE_share_proj=0.146 | MATCH |
| Bootstrap SE divisor (CI width / 3.92) | 3.92 | depth/DEPTH_PLAN.md E2; E1-c SE = CI width / 3.92 | percentile bootstrap SE convention used for realized share SE | MATCH |
| Realized share implied SE | 0.089 | depth/out/e3_results.json joint.share | width/3.92=0.0888 | MATCH |
| E3-a / original plan still GO at share 1.20 | 1.20; 0.5 | depth/out/e3_results.json / E3_PLAN.md / DEPTH_PLAN.md | share 1.2027 >= 0.5 | MATCH |
| e1_report.json left frozen (W1 in force) | W1 | PAPER.md E1 results; depth/out/e1_report.json left unchanged | embedded safe line superseded; not a number | MATCH |
| Repro command wall (about 4 min) | 4 | repro/out/run_all_20261122.log; repro/out/timings.jsonl; repro/REPRO.md | TOTAL wall 247 s under nice 19, one core; about four minutes | MATCH |
| Repro measured cached-path wall s (22 Nov 2026) | 247 | repro/out/run_all_20261122.log last line; timings.jsonl stage sum 245.16 s | TOTAL wall 247 s includes check_match / errata_resolved / test_check_match after the last jsonl stage; nice 19, OMP_NUM_THREADS=1, one core | MATCH |
| Repro clock window (22 Nov 2026) | 11:06–11:10 AM ET | repro/out/run_all_20261122.log; repro/out/timings.jsonl | main_score started 11:06:07 ET; provenance finished 11:10:13 ET; TOTAL wall 247 s | MATCH |
| MATCH result tokens | 545 MATCH / 623 | repro/MATCH.md summary; repro/REPRO.md §3 | 545 MATCH / 623 result tokens (5 MISMATCH, 71 NOT_REPRODUCED, 2 UNSCRIPTED) | MATCH |
| MATCH MISMATCH / NOT_REPRODUCED / UNSCRIPTED | 5; 71; 2 | repro/MATCH.md / REPRO.md §3 | 5 text errata in RESULTS files; 2 unscripted E3 counts | MATCH |
| Nine reproduced result JSONs | 9 / 9 | repro/MATCH.md §1; repro/REPRO.md §3 | results, a5_results, gate0_results, e1_results, e1_report, e1_headtree, e2_results, e3_results, e3_disclosures; whole-JSON equal | MATCH |
| A5 candidates scripted 82 | 82 of 13,384; 0 failed git diffs | repro/stages/a5_candidates.py / repro/out/a5_candidates.json / REPRO.md §3 | inline_only_candidates_total=82; 30 selected match sealed key | MATCH |
| E3 14/100 unscripted | 14/100 | repro/MATCH.md UNSCRIPTED; repro/REPRO.md §3; depth/E3_RESULTS.md / REVIEW_PLAN.md | manual, no recorded definition | MATCH |
| E3 looser config 44 unscripted | 44 | repro/MATCH.md UNSCRIPTED; repro/REPRO.md §3; depth/E3_RESULTS.md | manual ad hoc pattern never saved | MATCH |
| RustSec GHSA-imported records / cases | 27 records; 1 of 37 cases | repro/DATA_LICENSES.md §1 | 1,487 CC0-1.0 and 27 CC-BY-4.0 RUSTSEC records in the zips; 36 of 37 cases from CC0, 1 from CC-BY-4.0 | MATCH |
| OSV snapshot window | 18 November 2026; about 2:45 PM ET to about 6:16 PM ET | repro/REPRO.md §6; repro/DATA_LICENSES.md | newest zip record ~2:45 PM ET (npm); mtimes 6:16–6:19 PM ET are the box restore, not the download; no exact download log | MATCH |
| Restore mtimes vs download | 6:16–6:19 PM ET | repro/REPRO.md §6 | file mtimes reflect the box restore | MATCH |
| Errata appendix items | 5 text errata | repro/MATCH.md §2 MISMATCH; repro/REPRO.md §3; paper/NUMBER_CHECK.md C1, C6, C7 and errata | inline-only 0→1 at §3 and §6.3; 53→51+2; 0.908→0.907; E1 0.129→0.130 | MATCH |
| A5 CP lo exact (errata 4) | 0.907487 | out/a5_results.json all.cp95[0] | 0.9074872385841217, printed 0.907487… in the appendix | MATCH |
| RESULTS.md A5 printed erratum | 0.908 | RESULTS.md §4 / NUMBER_CHECK C6 / MATCH.md | erratum only; PAPER body uses 0.907 | MATCH |
| Registered E1 CI hi rounded (errata 5) | 0.130 | depth/out/e1_results.json hi=0.1303 | already in official E1 CI hi rounded 3dp | MATCH |
| E4 call GO, not attenuated | GO; attenuated false | depth/E4_followup_window/out/e4_results.json | decision.call=GO; attenuated=False; reason=D_E4 0.1168 CI-lo 0.0923 > 0, all guards pass | MATCH |
| E4 decide reason | D_E4 0.1168 CI-lo 0.0923 > 0, all guards pass | depth/E4_followup_window/out/e4_results.json | decision.reason | MATCH |
| E4 raw w7 exact 4dp | 0.1168 [0.0923, 0.1409] | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7 D=0.11682063125481139 lo=0.09229067799567311 hi=0.14086833221112482 | MATCH |
| E4 raw w7 rounded 3dp | 0.117 [0.092, 0.141] | depth/E4_followup_window/out/e4_results.json | r3=0.117 [0.092, 0.141] | MATCH |
| E4 w7 rates | 0.802 versus 0.685 | depth/E4_followup_window/out/e4_results.json | p_sec=0.8020455295282085->0.802; p_ctl=0.685224898273397->0.685 | MATCH |
| E4 w7 n | 3,031 / 374 | depth/E4_followup_window/out/e4_results.json | n_cases=3031; n_repos=374 | MATCH |
| E4 D_BG exact 4dp | 0.1343 [0.1010, 0.1679] | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG D=0.13434510062685584 lo=0.10103340688925692 hi=0.1679381127602607 | MATCH |
| E4 D_BG rounded 3dp | 0.134 [0.101, 0.168] | depth/E4_followup_window/out/e4_results.json | r3=0.134 [0.101, 0.168] | MATCH |
| E4 D_BG rates | 0.676 versus 0.541 | depth/E4_followup_window/out/e4_results.json | p_sec=0.6756845925437149->0.676; p_ctl=0.5413394919168592->0.541 | MATCH |
| E4 D_BG n | 3,031 / 374 | depth/E4_followup_window/out/e4_results.json | n_cases=3031; n_repos=374 | MATCH |
| E4 attenuated threshold comparison | 0.1343 ≥ 0.0705 | depth/E4_followup_window/out/e4_results.json | D_BG=0.13434510062685584; flag attenuated=False | MATCH |
| E4 bracket w7,linked | [0.117, 0.134] | depth/E4_followup_window/out/e4_results.json | bracket_w7_linked=[0.11682063125481139, 0.13448806774441877] | MATCH |
| E4 dilution expected | 0.0829 (JSON 0.08290859) | depth/E4_followup_window/out/e4_results.json | dilution_expected.value=0.08290859088528024; D=0.141; c=0.41199580932425356 | MATCH |
| E4 dilution c | 0.412 | depth/E4_followup_window/out/e4_results.json | dilution_expected.c=0.41199580932425356 (same as gate0.capture_real) | MATCH |
| E4 dilution D input | 0.141 | depth/E4_followup_window/out/e4_results.json | dilution_expected.D=0.141 | MATCH |
| E4 per-arm y0 sec n/cap/placebo/excess | 1,131; 0.469; 0.339; 0.131 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.sec n=1131 cap=0.46949602122015915 placebo=0.33863837312113176 excess=0.1308576480990274 | MATCH |
| E4 per-arm y0 ctl n/cap/placebo/excess | 6,505; 0.402; 0.302; 0.100 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.ctl n=6505 cap=0.4019984627209839 placebo=0.30207532667179093 excess=0.09992313604919295 | MATCH |
| E4 S1 rounded | 0.100 [0.077, 0.123]; 3,031 / 374 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before D=0.10011547344110854 lo=0.07705667371557408 hi=0.12268824308956204 n=3031/374 | MATCH |
| E4 S1 rates exact (JSON, not printed in the table) | 0.8274496865720884; 0.7273342131309799 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before p_sec / p_ctl | MATCH |
| E4 S3 frozen rounded | 0.116 [0.094, 0.141]; 2,881 / 369 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos D=0.11640055536272129 lo=0.09353044503403446 hi=0.14077657339610888 n=2881/369 | MATCH |
| E4 S3 frozen rates exact (JSON) | 0.7976397084345713; 0.68123915307185 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos p_sec / p_ctl | MATCH |
| E4 S4 rounded | 0.118 [0.087, 0.149]; 374 repos | depth/E4_followup_window/out/e4_results.json | guards.S4_repo_equal_weight D=0.11756010708769181 lo=0.08727220228163113 hi=0.14852333541369678 n_repos=374 | MATCH |
| E4 BG guard (same as magnitude) | 0.134 [0.101, 0.168] | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted D=0.13434510062685584 | MATCH |
| E4 top5 frozen list | airflow, jackson-databind, gogs, snipe-it, keycloak | depth/E4_followup_window/out/e4_results.json | top5=['apache/airflow', 'fasterxml/jackson-databind', 'gogs/gogs', 'grokability/snipe-it', 'keycloak/keycloak'] | MATCH |
| E4 same-commit check y exact | 0.14101506653469703 | depth/E4_followup_window/out/e4_results.json | sensitivities.y | MATCH |
| E4 same-commit check y rounded / CI | 0.141 [0.112, 0.169]; n=3031/374; p=0.627 vs 0.486 | depth/E4_followup_window/out/e4_results.json | sensitivities.y D,lo,hi,n,p | MATCH |
| E4 w3 exact | 0.12343560980974376 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3 | MATCH |
| E4 w3 rounded / CI | 0.123 [0.098, 0.147]; n=3031/374; p=0.757 vs 0.634 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3 D,lo,hi,n,p | MATCH |
| E4 w14 exact | 0.11227867590454194 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14 | MATCH |
| E4 w14 rounded / CI | 0.112 [0.090, 0.135]; n=3031/374; p=0.846 vs 0.733 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14 D,lo,hi,n,p | MATCH |
| E4 any-author w7 exact | 0.02362256680963378 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author | MATCH |
| E4 any-author w7 rounded / CI | 0.024 [0.010, 0.037]; n=3031/374; p=0.897 vs 0.874 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author D,lo,hi,n,p | MATCH |
| E4 next5 exact | 0.0960244143846915 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5 | MATCH |
| E4 next5 rounded / CI | 0.096 [0.074, 0.119]; n=3031/374; p=0.805 vs 0.709 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5 D,lo,hi,n,p | MATCH |
| E4 w7_linked exact | 0.13448806774441877 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked | MATCH |
| E4 w7_linked rounded / CI | 0.134 [0.107, 0.162]; n=3031/374; p=0.651 vs 0.516 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked D,lo,hi,n,p | MATCH |
| E4 placebo exact | 0.08220609259870229 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo | MATCH |
| E4 placebo rounded / CI | 0.082 [0.055, 0.111]; n=3031/374; p=0.406 vs 0.324 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo D,lo,hi,n,p | MATCH |
| E4 ybg_multi exact | 0.13408116133289344 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi | MATCH |
| E4 ybg_multi rounded / CI | 0.134 [0.104, 0.164]; n=3031/374; p=0.684 vs 0.550 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi D,lo,hi,n,p | MATCH |
| E4 flip D(w7-y) exact | -0.024194435279885625 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y | MATCH |
| E4 flip D(w7-y) rounded / CI | -0.024 [-0.047, -0.001]; n=3031/374; p=0.802 vs 0.685 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y D,lo,hi,n,p | MATCH |
| E4 any-author displayed | 0.024 [0.010, 0.037] (JSON 0.0236 [0.0104, 0.0371]; rates 0.897 versus 0.874) | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author; 3dp of 0.0236225668 [0.0104237976, 0.0370786707]; no conflict with E4_RESULTS.md | MATCH |
| E4 any-author saturation rates in §8 (a) | 0.897 vs 0.874; difference 0.024 [0.010, 0.037] | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author p_sec=0.8973936->0.897, p_ctl=0.8737710->0.874, D=0.02362256->0.024 [0.010, 0.037]; saturation is the rates, not the difference | MATCH |
| E4 flip displayed | −0.024 [−0.047, −0.001] (JSON −0.0242 [−0.0474, −0.0010]) | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y | MATCH |
| E4 adjusted catch-up ≈ −0.007 | −0.007 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.D − sensitivities.y.D = -0.006669965907841191 | MATCH |
| E4 same-commit check exact | 0.141015 [0.1119, 0.1691] | depth/E4_followup_window/out/e4_results.json | sensitivities.y D=0.14101506653469703 lo=0.11190277013034541 hi=0.1690917976060698 | MATCH |
| E4 same-commit check rounded (not official confirmatory CI) | 0.141 [0.112, 0.169] | depth/E4_followup_window/out/e4_results.json | sensitivities.y under seed 20261122; official confirmatory is [0.1125, 0.1697] (logged conflict) | MATCH |
| E4 w7_linked rounded | 0.134 [0.107, 0.162] | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked r3=0.134 [0.107, 0.162] | MATCH |
| E4 gate0 n_anchors / n_y0 / n_repos | 15,541; 7,636; 353 | depth/E4_followup_window/out/e4_results.json | gate0 n_anchors=15541 n_y0=7636 n_repos=353 | MATCH |
| E4 gate0 coverage | 1.000 | depth/E4_followup_window/out/e4_results.json | gate0.coverage=1.0 | MATCH |
| E4 gate0 capture_real / placebo | 0.412; 0.307 | depth/E4_followup_window/out/e4_results.json | capture_real=0.41199580932425356; capture_placebo=0.3074908328968046 | MATCH |
| E4 gate0 excess exact | 0.1045 [0.0853, 0.1273] | depth/E4_followup_window/out/e4_results.json | excess=0.10450497642744892 lo=0.08534897914722608 hi=0.12734570580775192 | MATCH |
| E4 gate0 false_capture_share | 0.746 | depth/E4_followup_window/out/e4_results.json | false_capture_share=0.7463445645263826 | MATCH |
| E4 gate0 linked_share_of_captures | 0.1418; 14% | depth/E4_followup_window/out/e4_results.json | linked_share_of_captures=0.1417673235855054 | MATCH |
| E4 gate0 events | 3,146 real captures; 2,348 placebo | depth/E4_followup_window/out/e4_results.json | events_real_captures=3146; events_placebo=2348 | MATCH |
| E4 gate0 B / seed | 2000; 20261122 | depth/E4_followup_window/out/e4_results.json | B=2000; seed=20261122 | MATCH |
| E4 gate0 pass / reason | PASS; coverage 1.0000, excess CI-lo 0.0853 > 0 | depth/E4_followup_window/out/e4_results.json | gate0.gate={'pass': True, 'reason': 'coverage 1.0000, excess CI-lo 0.0853 > 0'} | MATCH |
| E4 gate0 missing_anchors | 0 | depth/E4_followup_window/out/e4_results.json | missing_anchors=0 | MATCH |
| E4 gate0 wall_s | 762 | depth/E4_followup_window/out/e4_results.json | wall_s=762 | MATCH |
| E4 gate0 mem | 0.775 GB peak RSS; 7.443 GB min MemAvailable | depth/E4_followup_window/out/e4_results.json | mem={'peak_rss_gb': 0.775, 'min_avail_gb': 7.443} | MATCH |
| E4 seed / B (primary) | 20261122; 2000 | depth/E4_followup_window/out/e4_results.json | gate0.seed / gate0.B; also PREREG | MATCH |
| E4 safe-line 12 points / 80% vs 69% / CI 9–14 / 13 points | 12; 80; 69; 9–14; 13 | depth/E4_followup_window/out/e4_results.json / REVIEW_RESULT.md safe line | pp rounding of w7 0.1168 and rates 0.802/0.685 and CI 0.0923–0.1409; 13 is D_BG 0.1343 | MATCH |
| E4 run clock (RESULTS, not a JSON field) | 11:25:08–11:37:52 AM ET | depth/E4_followup_window/E4_RESULTS.md | run 22 November 2026; logged as non-JSON | MATCH |
| E4 post-hoc S3 exact | 0.1203 [0.0970, 0.1454]; 2,893 / 369 | depth/E4_followup_window/out/posthoc_s3_conf_top5.json | est D=0.12031916119368591 lo=0.09699869048427073 hi=0.14543143585004414 n=2893/369 | MATCH |
| E4 post-hoc S3 rounded | 0.120 [0.097, 0.145]; 2,893 / 369 | depth/E4_followup_window/out/posthoc_s3_conf_top5.json | r3=0.120 [0.097, 0.145] | MATCH |
| E4 post-hoc S3 rates exact (JSON) | 0.8040096785343933; 0.6836905173407074 | depth/E4_followup_window/out/posthoc_s3_conf_top5.json | est.p_sec / p_ctl | MATCH |
| E4 post-hoc guard_pass | true | depth/E4_followup_window/out/posthoc_s3_conf_top5.json | guard_pass=True | MATCH |
| E4 post-hoc wall / mem | 483 s; 0.767 GB | depth/E4_followup_window/out/posthoc_s3_conf_top5.json | wall_s / mem (not printed in the paper body except by omission) | MATCH |
| Independent-check R6 bare-value share (logged; medium-confidence qualifier on 1,170/1,170) | 54% | paper/bundle/independent_check/INDEP_NUMBER_CHECK.md | 627/1,170 MATCH tokens are R6 bare-value matches (279 exact integer + 240 scalar + 108 percent/points); 627/1170 = 53.6%, reported as 54%. From the 23 Nov 2026, 9:19 AM ET re-run on PAPER.md sha 12ece74f… | MATCH |
| Independent-check mutation catch rate (logged; medium-confidence qualifier on 1,170/1,170) | 80% | paper/bundle/independent_check/MUTATION_TEST.md | Flagged 194/242 (80%): 94 MISMATCH + 100 UNMAPPABLE; 48 missed. MUTATION_TEST.md, 22 Nov 2026. | MATCH |
| E4 JSON field primary_D_E4_w7.D | 0.11682063125481139 | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7.D | MATCH |
| E4 JSON field primary_D_E4_w7.lo | 0.09229067799567311 | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7.lo | MATCH |
| E4 JSON field primary_D_E4_w7.hi | 0.14086833221112482 | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7.hi | MATCH |
| E4 JSON field primary_D_E4_w7.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7.n_cases | MATCH |
| E4 JSON field primary_D_E4_w7.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7.n_repos | MATCH |
| E4 JSON field primary_D_E4_w7.p_sec | 0.8020455295282085 | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7.p_sec | MATCH |
| E4 JSON field primary_D_E4_w7.p_ctl | 0.685224898273397 | depth/E4_followup_window/out/e4_results.json | primary_D_E4_w7.p_ctl | MATCH |
| E4 JSON field magnitude_D_BG.D | 0.13434510062685584 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.D | MATCH |
| E4 JSON field magnitude_D_BG.lo | 0.10103340688925692 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.lo | MATCH |
| E4 JSON field magnitude_D_BG.hi | 0.1679381127602607 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.hi | MATCH |
| E4 JSON field magnitude_D_BG.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.n_cases | MATCH |
| E4 JSON field magnitude_D_BG.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.n_repos | MATCH |
| E4 JSON field magnitude_D_BG.p_sec | 0.6756845925437149 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.p_sec | MATCH |
| E4 JSON field magnitude_D_BG.p_ctl | 0.5413394919168592 | depth/E4_followup_window/out/e4_results.json | magnitude_D_BG.p_ctl | MATCH |
| E4 JSON field bracket_w7_linked[0] | 0.11682063125481139 | depth/E4_followup_window/out/e4_results.json | bracket_w7_linked[0] | MATCH |
| E4 JSON field bracket_w7_linked[1] | 0.13448806774441877 | depth/E4_followup_window/out/e4_results.json | bracket_w7_linked[1] | MATCH |
| E4 JSON field dilution_expected.value | 0.08290859088528024 | depth/E4_followup_window/out/e4_results.json | dilution_expected.value | MATCH |
| E4 JSON field dilution_expected.D | 0.141 | depth/E4_followup_window/out/e4_results.json | dilution_expected.D | MATCH |
| E4 JSON field dilution_expected.c | 0.41199580932425356 | depth/E4_followup_window/out/e4_results.json | dilution_expected.c | MATCH |
| E4 JSON field per_arm_y0.sec.n_y0 | 1131 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.sec.n_y0 | MATCH |
| E4 JSON field per_arm_y0.sec.cap_real | 0.46949602122015915 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.sec.cap_real | MATCH |
| E4 JSON field per_arm_y0.sec.placebo | 0.33863837312113176 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.sec.placebo | MATCH |
| E4 JSON field per_arm_y0.sec.excess | 0.1308576480990274 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.sec.excess | MATCH |
| E4 JSON field per_arm_y0.ctl.n_y0 | 6505 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.ctl.n_y0 | MATCH |
| E4 JSON field per_arm_y0.ctl.cap_real | 0.4019984627209839 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.ctl.cap_real | MATCH |
| E4 JSON field per_arm_y0.ctl.placebo | 0.30207532667179093 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.ctl.placebo | MATCH |
| E4 JSON field per_arm_y0.ctl.excess | 0.09992313604919295 | depth/E4_followup_window/out/e4_results.json | per_arm_y0.ctl.excess | MATCH |
| E4 JSON field guards.S1_union_3day_before.D | 0.10011547344110854 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before.D | MATCH |
| E4 JSON field guards.S1_union_3day_before.lo | 0.07705667371557408 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before.lo | MATCH |
| E4 JSON field guards.S1_union_3day_before.hi | 0.12268824308956204 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before.hi | MATCH |
| E4 JSON field guards.S1_union_3day_before.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before.n_cases | MATCH |
| E4 JSON field guards.S1_union_3day_before.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before.n_repos | MATCH |
| E4 JSON field guards.S1_union_3day_before.p_sec | 0.8274496865720884 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before.p_sec | MATCH |
| E4 JSON field guards.S1_union_3day_before.p_ctl | 0.7273342131309799 | depth/E4_followup_window/out/e4_results.json | guards.S1_union_3day_before.p_ctl | MATCH |
| E4 JSON field guards.S3_leave_top5_repos.D | 0.11640055536272129 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos.D | MATCH |
| E4 JSON field guards.S3_leave_top5_repos.lo | 0.09353044503403446 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos.lo | MATCH |
| E4 JSON field guards.S3_leave_top5_repos.hi | 0.14077657339610888 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos.hi | MATCH |
| E4 JSON field guards.S3_leave_top5_repos.n_cases | 2881 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos.n_cases | MATCH |
| E4 JSON field guards.S3_leave_top5_repos.n_repos | 369 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos.n_repos | MATCH |
| E4 JSON field guards.S3_leave_top5_repos.p_sec | 0.7976397084345713 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos.p_sec | MATCH |
| E4 JSON field guards.S3_leave_top5_repos.p_ctl | 0.68123915307185 | depth/E4_followup_window/out/e4_results.json | guards.S3_leave_top5_repos.p_ctl | MATCH |
| E4 JSON field guards.S4_repo_equal_weight.D | 0.11756010708769181 | depth/E4_followup_window/out/e4_results.json | guards.S4_repo_equal_weight.D | MATCH |
| E4 JSON field guards.S4_repo_equal_weight.lo | 0.08727220228163113 | depth/E4_followup_window/out/e4_results.json | guards.S4_repo_equal_weight.lo | MATCH |
| E4 JSON field guards.S4_repo_equal_weight.hi | 0.14852333541369678 | depth/E4_followup_window/out/e4_results.json | guards.S4_repo_equal_weight.hi | MATCH |
| E4 JSON field guards.S4_repo_equal_weight.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | guards.S4_repo_equal_weight.n_repos | MATCH |
| E4 JSON field guards.BG_author_background_adjusted.D | 0.13434510062685584 | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted.D | MATCH |
| E4 JSON field guards.BG_author_background_adjusted.lo | 0.10103340688925692 | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted.lo | MATCH |
| E4 JSON field guards.BG_author_background_adjusted.hi | 0.1679381127602607 | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted.hi | MATCH |
| E4 JSON field guards.BG_author_background_adjusted.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted.n_cases | MATCH |
| E4 JSON field guards.BG_author_background_adjusted.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted.n_repos | MATCH |
| E4 JSON field guards.BG_author_background_adjusted.p_sec | 0.6756845925437149 | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted.p_sec | MATCH |
| E4 JSON field guards.BG_author_background_adjusted.p_ctl | 0.5413394919168592 | depth/E4_followup_window/out/e4_results.json | guards.BG_author_background_adjusted.p_ctl | MATCH |
| E4 JSON field sensitivities.y.D | 0.14101506653469703 | depth/E4_followup_window/out/e4_results.json | sensitivities.y.D | MATCH |
| E4 JSON field sensitivities.y.lo | 0.11190277013034541 | depth/E4_followup_window/out/e4_results.json | sensitivities.y.lo | MATCH |
| E4 JSON field sensitivities.y.hi | 0.1690917976060698 | depth/E4_followup_window/out/e4_results.json | sensitivities.y.hi | MATCH |
| E4 JSON field sensitivities.y.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.y.n_cases | MATCH |
| E4 JSON field sensitivities.y.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.y.n_repos | MATCH |
| E4 JSON field sensitivities.y.p_sec | 0.626855823160673 | depth/E4_followup_window/out/e4_results.json | sensitivities.y.p_sec | MATCH |
| E4 JSON field sensitivities.y.p_ctl | 0.4858407566259761 | depth/E4_followup_window/out/e4_results.json | sensitivities.y.p_ctl | MATCH |
| E4 JSON field sensitivities.w3.D | 0.12343560980974376 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3.D | MATCH |
| E4 JSON field sensitivities.w3.lo | 0.0984189531481642 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3.lo | MATCH |
| E4 JSON field sensitivities.w3.hi | 0.14691826688882062 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3.hi | MATCH |
| E4 JSON field sensitivities.w3.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3.n_cases | MATCH |
| E4 JSON field sensitivities.w3.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3.n_repos | MATCH |
| E4 JSON field sensitivities.w3.p_sec | 0.7571758495546025 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3.p_sec | MATCH |
| E4 JSON field sensitivities.w3.p_ctl | 0.6337402397448586 | depth/E4_followup_window/out/e4_results.json | sensitivities.w3.p_ctl | MATCH |
| E4 JSON field sensitivities.w14.D | 0.11227867590454194 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14.D | MATCH |
| E4 JSON field sensitivities.w14.lo | 0.08983242964714203 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14.lo | MATCH |
| E4 JSON field sensitivities.w14.hi | 0.13514242469799997 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14.hi | MATCH |
| E4 JSON field sensitivities.w14.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14.n_cases | MATCH |
| E4 JSON field sensitivities.w14.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14.n_repos | MATCH |
| E4 JSON field sensitivities.w14.p_sec | 0.8455955130320026 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14.p_sec | MATCH |
| E4 JSON field sensitivities.w14.p_ctl | 0.7333168371274607 | depth/E4_followup_window/out/e4_results.json | sensitivities.w14.p_ctl | MATCH |
| E4 JSON field sensitivities.w7_any_author.D | 0.02362256680963378 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author.D | MATCH |
| E4 JSON field sensitivities.w7_any_author.lo | 0.01042379760213681 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author.lo | MATCH |
| E4 JSON field sensitivities.w7_any_author.hi | 0.037078670700432546 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author.hi | MATCH |
| E4 JSON field sensitivities.w7_any_author.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author.n_cases | MATCH |
| E4 JSON field sensitivities.w7_any_author.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author.n_repos | MATCH |
| E4 JSON field sensitivities.w7_any_author.p_sec | 0.8973935994721214 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author.p_sec | MATCH |
| E4 JSON field sensitivities.w7_any_author.p_ctl | 0.8737710326624875 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_any_author.p_ctl | MATCH |
| E4 JSON field sensitivities.next5.D | 0.0960244143846915 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5.D | MATCH |
| E4 JSON field sensitivities.next5.lo | 0.07355221959865553 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5.lo | MATCH |
| E4 JSON field sensitivities.next5.hi | 0.11900560234663216 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5.hi | MATCH |
| E4 JSON field sensitivities.next5.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5.n_cases | MATCH |
| E4 JSON field sensitivities.next5.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5.n_repos | MATCH |
| E4 JSON field sensitivities.next5.p_sec | 0.8046849224678324 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5.p_sec | MATCH |
| E4 JSON field sensitivities.next5.p_ctl | 0.7086605080831408 | depth/E4_followup_window/out/e4_results.json | sensitivities.next5.p_ctl | MATCH |
| E4 JSON field sensitivities.w7_linked.D | 0.13448806774441877 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked.D | MATCH |
| E4 JSON field sensitivities.w7_linked.lo | 0.10668372962757182 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked.lo | MATCH |
| E4 JSON field sensitivities.w7_linked.hi | 0.16165126470419774 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked.hi | MATCH |
| E4 JSON field sensitivities.w7_linked.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked.n_cases | MATCH |
| E4 JSON field sensitivities.w7_linked.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked.n_repos | MATCH |
| E4 JSON field sensitivities.w7_linked.p_sec | 0.650940283734741 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked.p_sec | MATCH |
| E4 JSON field sensitivities.w7_linked.p_ctl | 0.5164522159903222 | depth/E4_followup_window/out/e4_results.json | sensitivities.w7_linked.p_ctl | MATCH |
| E4 JSON field sensitivities.placebo.D | 0.08220609259870229 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo.D | MATCH |
| E4 JSON field sensitivities.placebo.lo | 0.05453109710247932 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo.lo | MATCH |
| E4 JSON field sensitivities.placebo.hi | 0.11095899646935059 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo.hi | MATCH |
| E4 JSON field sensitivities.placebo.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo.n_cases | MATCH |
| E4 JSON field sensitivities.placebo.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo.n_repos | MATCH |
| E4 JSON field sensitivities.placebo.p_sec | 0.40580666446717256 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo.p_sec | MATCH |
| E4 JSON field sensitivities.placebo.p_ctl | 0.32360057186847024 | depth/E4_followup_window/out/e4_results.json | sensitivities.placebo.p_ctl | MATCH |
| E4 JSON field sensitivities.ybg_multi.D | 0.13408116133289344 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi.D | MATCH |
| E4 JSON field sensitivities.ybg_multi.lo | 0.10440454115645663 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi.lo | MATCH |
| E4 JSON field sensitivities.ybg_multi.hi | 0.16366756413618228 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi.hi | MATCH |
| E4 JSON field sensitivities.ybg_multi.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi.n_cases | MATCH |
| E4 JSON field sensitivities.ybg_multi.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi.n_repos | MATCH |
| E4 JSON field sensitivities.ybg_multi.p_sec | 0.6843725943033103 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi.p_sec | MATCH |
| E4 JSON field sensitivities.ybg_multi.p_ctl | 0.5502914329704168 | depth/E4_followup_window/out/e4_results.json | sensitivities.ybg_multi.p_ctl | MATCH |
| E4 JSON field sensitivities.flip_component_w7_minus_y.D | -0.024194435279885625 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y.D | MATCH |
| E4 JSON field sensitivities.flip_component_w7_minus_y.lo | -0.04738605108813089 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y.lo | MATCH |
| E4 JSON field sensitivities.flip_component_w7_minus_y.hi | -0.0009847378370105777 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y.hi | MATCH |
| E4 JSON field sensitivities.flip_component_w7_minus_y.n_cases | 3031 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y.n_cases | MATCH |
| E4 JSON field sensitivities.flip_component_w7_minus_y.n_repos | 374 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y.n_repos | MATCH |
| E4 JSON field sensitivities.flip_component_w7_minus_y.p_sec | 0.8020455295282085 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y.p_sec | MATCH |
| E4 JSON field sensitivities.flip_component_w7_minus_y.p_ctl | 0.685224898273397 | depth/E4_followup_window/out/e4_results.json | sensitivities.flip_component_w7_minus_y.p_ctl | MATCH |
| E4 JSON field gate0.n_anchors | 15541 | depth/E4_followup_window/out/e4_results.json | gate0.n_anchors | MATCH |
| E4 JSON field gate0.coverage | 1.0 | depth/E4_followup_window/out/e4_results.json | gate0.coverage | MATCH |
| E4 JSON field gate0.n_y0_anchors | 7636 | depth/E4_followup_window/out/e4_results.json | gate0.n_y0_anchors | MATCH |
| E4 JSON field gate0.n_repos | 353 | depth/E4_followup_window/out/e4_results.json | gate0.n_repos | MATCH |
| E4 JSON field gate0.capture_real | 0.41199580932425356 | depth/E4_followup_window/out/e4_results.json | gate0.capture_real | MATCH |
| E4 JSON field gate0.capture_placebo | 0.3074908328968046 | depth/E4_followup_window/out/e4_results.json | gate0.capture_placebo | MATCH |
| E4 JSON field gate0.excess | 0.10450497642744892 | depth/E4_followup_window/out/e4_results.json | gate0.excess | MATCH |
| E4 JSON field gate0.excess_lo | 0.08534897914722608 | depth/E4_followup_window/out/e4_results.json | gate0.excess_lo | MATCH |
| E4 JSON field gate0.excess_hi | 0.12734570580775192 | depth/E4_followup_window/out/e4_results.json | gate0.excess_hi | MATCH |
| E4 JSON field gate0.false_capture_share | 0.7463445645263826 | depth/E4_followup_window/out/e4_results.json | gate0.false_capture_share | MATCH |
| E4 JSON field gate0.linked_share_of_captures | 0.1417673235855054 | depth/E4_followup_window/out/e4_results.json | gate0.linked_share_of_captures | MATCH |
| E4 JSON field gate0.events_real_captures | 3146 | depth/E4_followup_window/out/e4_results.json | gate0.events_real_captures | MATCH |
| E4 JSON field gate0.events_placebo | 2348 | depth/E4_followup_window/out/e4_results.json | gate0.events_placebo | MATCH |
| E4 JSON field gate0.B | 2000 | depth/E4_followup_window/out/e4_results.json | gate0.B | MATCH |
| E4 JSON field gate0.seed | 20261122 | depth/E4_followup_window/out/e4_results.json | gate0.seed | MATCH |
| E4 JSON field gate0.missing_anchors | 0 | depth/E4_followup_window/out/e4_results.json | gate0.missing_anchors | MATCH |
| E4 JSON field gate0.wall_s | 762 | depth/E4_followup_window/out/e4_results.json | gate0.wall_s | MATCH |
| E4 JSON field gate0.mem.peak_rss_gb | 0.775 | depth/E4_followup_window/out/e4_results.json | gate0.mem.peak_rss_gb | MATCH |
| E4 JSON field gate0.mem.min_avail_gb | 7.443 | depth/E4_followup_window/out/e4_results.json | gate0.mem.min_avail_gb | MATCH |

Claim-table counts: 594 MATCH, 0 MISMATCH, 0 other.

## Errata — RESULTS.md and E1_RESULTS.md text errors, not silently edited

These corrections are also logged in `AMENDMENTS.md` (ERRATA, 2026-11-20 03:25 PM ET). `RESULTS.md` numbers and wording were left unchanged.

| RESULTS.md statement | Correction | source |
|---|---|---|
| RESULTS.md §3: '0 of the 120 gate packets were inline-only' | 1/120 was inline-only (L103, control arm; rule and label agree). Listed as MISMATCH in repro/MATCH.md and treated as resolved there (already an erratum). PAPER uses 1/120. | `labelling/packet/L103.txt`; `out/label_key.SEALED.json` L103 arm=ctl, rule_y=1; `labelling/labeller_notes.md` L103 label 1; `repro/MATCH.md` RESULTS.md:39 |
| RESULTS.md §6 item 3: 'Main gate: 0 inline-only packets' | Same fact as the §3 over-statement: 1 packet (L103). Listed as a separate MISMATCH token in repro/MATCH.md (RESULTS.md:57) and treated as resolved there. PAPER uses 1/120. | `repro/MATCH.md` RESULTS.md:57; same sources as the §3 row |
| RESULTS.md §3: all 120 notes are two templates (67 and 53); none cites an inline test | 67 + 51 of those templates, and 2 other notes; L103 cites inline `#[actix_rt::test]` functions. Logged as C1. Listed as MISMATCH in repro/MATCH.md and treated as resolved there. PAPER uses 67 + 51 + 2. | `labelling/labeller_notes.md`; `repro/MATCH.md` RESULTS.md:39 |
| RESULTS.md §4 A5 overall Clopper–Pearson interval [0.908, 1.000] | 0.907487… rounds half-up to 0.907. Logged as C6. Listed as MISMATCH in repro/MATCH.md and treated as resolved there. PAPER uses 0.907. | `out/a5_results.json` all.cp95[0]; `repro/MATCH.md` RESULTS.md:48 |
| depth/E1_RESULTS.md header CI hi 0.129 | Registered e1_results.json hi is 0.1303, which rounds to 0.130. Critic's [0.042, 0.129] is a separate recompute, not a match (C7). Listed as MISMATCH in repro/MATCH.md and treated as resolved there. PAPER uses the official JSON interval [0.0416, 0.1303]. | `depth/out/e1_results.json`; `repro/MATCH.md` depth/E1_RESULTS.md:4; C7 |

## Coverage of every numeric token in PAPER.md

A scanner found 1654 numeric tokens (integers, comma-grouped thousands, and decimals, including repeats such as every '374' and every '95' in '95% CI').
Each token is either a value in the claim table above, a typographic/structural number (section, table, date, '95% CI', `nice -n 19`, citation year/pages), or a piece of a compound already tabulated (for example the '60' in '60/60').

**Unresolved tokens: 0.** Every extracted token is accounted for.

## Citation verification (opened this turn)

| key | citation | opened | result |
|---|---|---|---|
| li2017patches | Li & Paxson, CCS 2017, DOI 10.1145/3133956.3134072 | https://www.icir.org/vern/papers/patch-study.ccs17.pdf and author page | Verified: title, authors, CCS '17 Dallas 30 Oct–3 Nov 2017, ISBN 978-1-4503-4946-8, DOI. Page numbers not used (not taken from a bib record). |
| hanna2026hotfix | Hanna, Even-Mendoza, Langdon, Zamorano López, Petke, Sarro, arXiv:2604.26892 | https://arxiv.org/abs/2604.26892 | Verified: title 'Hot Fixing in the Wild', author list, submitted 2026-04-29, cs.SE. No DOI field used (unverified 10.48550 form omitted). |
| zhang2026onesinotenough | Zhang et al., ASE '26, DOI 10.1145/3832783.3837455, arXiv:2609.07224 | https://arxiv.org/abs/2609.07224 | Verified: title, author list, ASE '26 12–16 Oct 2026 Munich, DOI, arXiv id. 'Test Commit' subcategory mentioned in the paper body. |
| almeida2025vfc | Almeida & Andrade, JBCS 31(1):294–309, 2025, DOI 10.5753/jbcs.2025.4675 | https://doi.org/10.5753/jbcs.2025.4675 and the journal page | Verified: title, authors, volume/issue/pages, published 15 May 2025. |
| osvdata | OSV.dev data sources page | https://google.github.io/osv.dev/data/ | Verified: GHSA, PyPI and Go listed as CC-BY 4.0; Rust Advisory Database as CC0 1.0. |

| akhoundali2024morefixes | Akhoundali, Rahim Nouri, Rietveld, Gadyatskaya, PROMISE 2024, DOI 10.1145/3663533.3664036 | https://doi.org/10.1145/3663533.3664036 linked from the opened PROMISE 2024 researchr page; ACM full page was Cloudflare-blocked | Verified authors and title on https://conf.researchr.org/details/promise-2024/promise-2024-papers/1/MoreFixes-A-Large-Scale-Dataset-of-CVE-Fix-Commits-Mined-through-Enhanced-Repository (Porto de Galinhas, 16 Jul 2024). DOI present on that page. |
| morefixesv4 | MoreFixes v4, Zenodo 10.5281/zenodo.20776007, CC BY 4.0, CVEs to 2026-06-02 | Opened 21 November 2026: curl -sIL https://doi.org/10.5281/zenodo.20776007 → 302 to zenodo.org/records/20776007, then HTTP 200. Title confirmed via GET https://zenodo.org/api/records/20776007: 'MoreFixes: Largest CVE dataset with fixes'. Licence CC BY 4.0 (Link header + API license.id cc-by-4.0; also in DEPTH_PLAN.md / E1_RESULTS.md). | Verified this turn. |
| morefixesdict | MoreFixes data dictionary and env.sample | laboratory copies of https://github.com/JafarAkhondali/Morefixes Doc/DataDictionary.md and env.sample | Verified: score 1337 direct, 1–240 Prospector; MIN_COMMIT_SCORE=65. |
| reis2021patches | Reis & Abreu, arXiv:2110.09635 | https://arxiv.org/abs/2110.09635 and depth/prior_art/secbench_reis.txt | Verified: title, authors, 8057 security commits, 19.99% of 33,866 files are test files (Table 3), 110k non-security commits, no test-share comparison. |
| li2025cleanvul | Li et al., CleanVul, arXiv:2411.17274v7 | https://arxiv.org/pdf/2411.17274 and depth/prior_art/cleanvul.txt | Verified: title, author list, 41.2% test-related and 38.2% bug fixes among non-vulnerability changes; test edits filtered out of VFCs. |
| cheng2025fixseeker | Cheng et al., Fixseeker, arXiv:2503.20265 | https://arxiv.org/pdf/2503.20265 and depth/prior_art/fixseeker.txt | Verified: title, authors, 11,900 VFCs across six languages; test-file modifications noted and excluded; no rate, no comparison. |
| wei2025patcheval | Wei et al., PatchEval, arXiv:2511.11019 | https://arxiv.org/pdf/2511.11019 and depth/prior_art/patcheval.txt | Verified: title, authors, 1,000 CVEs (Go/JS/Python); cites prior work that vulnerability-exposing tests often appear in the same or a nearby Git commit; no rate vs non-security fixes. |
| bui2022vul4j | Bui, Scandariato, Díaz Ferreyra, MSR 2022 | https://cuong.buiquang.com/papers/msr22.pdf and depth/prior_art/vul4j.txt | Verified: title, authors, 1,803 fix commits of 912 Java vulns, 79 reproducible with a PoV test (some written by the authors). |
| bhandari2021cvefixes | Bhandari, Naseer, Moonen, arXiv:2107.08760 (PROMISE 2021) | https://arxiv.org/pdf/2107.08760 and depth/prior_art/cvefixes.txt | Verified: title, authors; dataset/schema paper, no test analysis in the opened text. |

Citations used in v1 were re-used and were previously opened. New citations are only from PRIOR_ART.md (or the MoreFixes dataset/paper required to describe E1). Vul4Py and other search-hit papers marked 'NOT opened' in PRIOR_ART.md were not cited.

