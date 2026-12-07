# NUMBER_CHECK — c_vfc_tests_confirm paper

Checked: 2026-11-20 03:26 PM ET (America/New_York).
Paper: `/workspace/lab/c_vfc_tests_confirm/paper/PAPER.md` (PDF built the same turn).
Rule: every scientific number is traced to a project JSON or Markdown source. Where an MD report and a JSON field disagree, the JSON is used and the conflict is logged.

**Summary: 244 MATCH / 0 MISMATCH / 0 unresolved extracted tokens / 6 logged source conflicts (none left unresolved).**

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

Claim-table counts: 244 MATCH, 0 MISMATCH, 0 other.

## Errata — RESULTS.md §3 (and §6 item 3) not silently edited

These corrections are also logged in `AMENDMENTS.md` (ERRATA, 2026-11-20 03:25 PM ET). `RESULTS.md` numbers and wording were left unchanged.

| RESULTS.md statement | Correction | source |
|---|---|---|
| §3: '0 of the 120 gate packets were inline-only'; §6 item 3: 'Main gate: 0 inline-only packets' | 1/120 was inline-only (L103, control arm; rule and label agree) | `labelling/packet/L103.txt` (paths: actix-files/CHANGES.md, actix-files/src/lib.rs, actix-files/src/named.rs; no test path); `out/label_key.SEALED.json` L103 arm=ctl, rule_y=1; `labelling/labeller_notes.md` L103 label 1 |
| §3: all 120 notes are two templates (67 and 53); none cites an inline test | 67 + 51 of those templates, and 2 other notes; L103 cites inline `#[actix_rt::test]` functions | `labelling/labeller_notes.md` |
| §4 A5 overall Clopper–Pearson interval [0.908, 1.000] | 0.907487… rounds half-up to 0.907 | `out/a5_results.json` all.cp95[0] |

## Coverage of every numeric token in PAPER.md

A scanner found 518 numeric tokens (integers, comma-grouped thousands, and decimals, including repeats such as every '374' and every '95' in '95% CI').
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

No other citations appear in PAPER.md. Search-only first-study screen items (ESEM SATD-tests, CVEfixes) were not opened and were not cited.

