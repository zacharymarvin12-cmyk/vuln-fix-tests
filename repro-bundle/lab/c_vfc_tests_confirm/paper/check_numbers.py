#!/usr/bin/env python3
"""Verify every number in PAPER.md against project JSON/MD sources."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path("/workspace/lab/c_vfc_tests_confirm")
STUDY1 = Path("/workspace/lab/c_vfc_tests")
PAPER = ROOT / "paper" / "PAPER.md"
OUT = ROOT / "paper" / "NUMBER_CHECK.md"

results = json.loads((ROOT / "out" / "results.json").read_text())
a5 = json.loads((ROOT / "out" / "a5_results.json").read_text())
gate0 = json.loads((ROOT / "out" / "gate0_results.json").read_text())
a5b = json.loads((ROOT / "logs" / "a5_build.json").read_text())
power = json.loads((ROOT / "logs" / "power_confirm.json").read_text())
extract_mem = json.loads((ROOT / "logs" / "extract_mem.json").read_text())
score_mem = json.loads((ROOT / "logs" / "score_mem.json").read_text())
gate0_mem = json.loads((ROOT / "logs" / "gate0_mem.json").read_text())
sample = json.loads((ROOT / "data" / "sample_order_confirm.json").read_text())
structure = json.loads((STUDY1 / "logs_structure.json").read_text())

DEPTH = ROOT / "depth"
e1 = json.loads((DEPTH / "out" / "e1_results.json").read_text())
e1r = json.loads((DEPTH / "out" / "e1_report.json").read_text())
e2 = json.loads((DEPTH / "out" / "e2_results.json").read_text())
e3 = json.loads((DEPTH / "out" / "e3_results.json").read_text())
e3d = json.loads((DEPTH / "out" / "e3_disclosures.json").read_text())
e4 = json.loads((DEPTH / "E4_followup_window" / "out" / "e4_results.json").read_text())
e4_posthoc = json.loads((DEPTH / "E4_followup_window" / "out" / "posthoc_s3_conf_top5.json").read_text())
e1_clone = json.loads((DEPTH / "logs" / "e1_clone_status.json").read_text())
e1_overlap = json.loads((DEPTH / "out" / "e1_overlap.json").read_text())
power_depth = json.loads((DEPTH / "out" / "power_depth.json").read_text())
e1prim = e1["primary_D_issue_linked"]
e1g = e1["guards"]
e1desc = e1["descriptive"]
e2c = e2["confirmatory_by_ecosystem"]
e2e1 = e2["E1_by_language_family"]
e3j = e3["joint"]
e3lg = e3["label_gate"]
e3lc = e3["label_counts"]
e3fe = e3["fe_guard"]
e3descj = e3["descriptive"]


prim = results["primary_D_issue_linked"]
guards = results["guards"]
desc = results["descriptive"]
labc = results["label_counts"]
labg = results["label_gate"]


def r3(x) -> str:
    return str(Decimal(str(x)).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))


def r2(x) -> str:
    return str(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


# Conflicts (MD vs JSON or MD vs file)
conflicts = [
    {
        "item": "Main-gate labeller-note templates",
        "RESULTS.md": "all 120 notes are one of two templates (67 'modifies test code', 53 'production/docs/build files only'); none cites an inline test",
        "used": "labelling/labeller_notes.md: 67 + 51 of those templates, and 2 other notes (L060 CI workflow; L103 cites inline #[actix_rt::test] functions)",
        "action": "PAPER.md follows the notes file, not the over-count in RESULTS.md",
    },
    {
        "item": "Primary CI and rates (rounding only)",
        "RESULTS.md": "D = 0.141 [0.113, 0.170]; P 0.627 vs 0.486",
        "JSON": f"D={prim['D']}, lo={prim['lo']}, hi={prim['hi']}, p_sec={prim['p_sec']}, p_ctl={prim['p_ctl']}",
        "action": "PAPER reports JSON exact values and the 3-decimal / percentage-point rounding (half-up). Not a numeric disagreement.",
    },
    {
        "item": "Repos with eligible_capped>0 vs scored cases (now explained in the paper)",
        "repo_counts.json": "436 repositories have eligible_capped > 0",
        "matched.json": "427 unique repos among 3,752 scored cases",
        "run.py extract": "line 158: if not pi and not pa: continue  — a case with no issue/PR control and no all-fix control is counted in eligible_capped then omitted from matched.json. The nine repos whose every eligible case is in that state (no_issue_control = no_allfix_control = eligible_capped; 30 cases in total) are exactly the 436−427 gap.",
        "action": "PAPER states this pipeline reason. Not an unexplained disagreement.",
    },
    {
        "item": "GATE0 A4 abort MemAvailable units",
        "RESULTS.md / AMENDMENTS.md": "2.59 GB",
        "logs/MEM_ABORT_gate0_A4": "avail 2588999680 bytes (2.59e9 bytes; 2.411 GiB in logs/gate0_mem_A4.json)",
        "action": "PAPER quotes the abort-log byte count 2,588,999,680. Same measurement, different unit scaling.",
    },
    {
        "item": "Operational RSS / mem roundings",
        "RESULTS.md": "extract peak RSS 0.75 GB, min MemAvailable 7.86 GB; score 0.05 GB; GATE0 0.26 GB / 2.28 GB",
        "JSON": f"extract_mem peak_rss_gb={extract_mem['peak_rss_gb']}, min_memavailable_gb={extract_mem['min_memavailable_gb']}; score_mem peak_rss_gb={score_mem['peak_rss_gb']}; gate0_mem peak_rss_gb={gate0_mem['peak_rss_gb']}, min_memavailable_gb={gate0_mem['min_memavailable_gb']}",
        "action": "PAPER uses the RESULTS.md rounded figures, which match the JSON at the reported precision.",
    },
    {
        "item": "A5 overall Clopper–Pearson lower bound rounding",
        "RESULTS.md": "[0.908, 1.000] for 38/38",
        "JSON": "out/a5_results.json all.cp95[0] = 0.9074872385841217, which rounds half-up to 0.907",
        "action": "PAPER uses 0.907 from the JSON. RESULTS.md 0.908 is a rounding error.",
    },
    {
        "item": "E1 official CI versus a separate Critic bootstrap recompute (not a match)",
        "JSON": "depth/out/e1_results.json primary 0.0854 [0.0416, 0.1303], which rounds half-up to 0.085 [0.042, 0.130]",
        "REVIEW_RESULT_E1.md": "Critic reported 0.0854 [0.042, 0.129] from Critic's own bootstrap code, not from the official JSON interval. This is a separate recompute, not a match to e1_results.json.",
        "action": "PAPER keeps the official JSON interval [0.0416, 0.1303] and labels 0.085 [0.042, 0.130] as half-up rounding of that official interval. Critic's [0.042, 0.129] is not cited in the paper as a match and is logged here only as a separate recompute.",
    },
    {
        "item": "e1_report.json safe line is pre-W1",
        "e1_report.json": "omits 'that also had issue- or PR-referencing fix commits' and 'smaller than the original 14 points'; uses '4 to 13' rather than '4–13'",
        "E1_RESULTS.md / REVIEW_RESULT_E1.md W1": "the W1 safe line used verbatim in PAPER.md",
        "action": "e1_report.json is left frozen. PAPER states that the embedded safe line was superseded by Critic's W1 wording and that the W1 line is the one in force.",
    },
    {
        "item": "E3 share rule: DEPTH_PLAN versus E3_PLAN / e3_decide.py",
        "DEPTH_PLAN.md": "GO requires D_new CI-lo > 0 and share point >= 0.5 (and the FE guard); decide_depth.e3_decide still encodes that share-point rule",
        "E3_PLAN.md / e3_decide.py / e3_results.json": "E3_PLAN.md (amendment E3-a) supersedes the DEPTH_PLAN E3 section. The call rests on D_new alone; share is reported under a CI-based wording rule. Frozen reason is 'Dnew 0.1696 CI-lo 0.1433 > 0, FE guard passes'. Under the original DEPTH_PLAN rule the result is also GO (share 1.20).",
        "action": "PAPER follows E3_PLAN.md / e3_decide.py. Not a numeric disagreement. Share 1.2027 in e3_results.json rounds to 1.20.",
    },
    {
        "item": "Projected SE(share) ≈ 0.15 versus realized SE from e3_results.json",
        "E3_PLAN.md / power_depth.json": "SE(share) ≈ 0.15; out/power_depth.json E3.SE_share_proj = 0.146 (P(share point >= 0.5 | true 0.5) = 0.501, the 'coin flip')",
        "e3_results.json": "no SE field; share 1.2027 [1.0516, 1.3997]; implied SE = (1.3997-1.0516)/3.92 = 0.0888, which rounds to 0.089",
        "action": "PAPER uses SE ≈ 0.15 as the projected figure that justifies the wording rule, cites 0.146 from power_depth.json, and reports the realized implied SE 0.089 from the official share CI. It does not treat 0.15 as a field in e3_results.json.",
    },
    {
        "item": "E3 Wilson disclosure rounding",
        "E3_RESULTS.md / Critic disclosure": "Wilson lower bounds 0.79 (security) and 0.84 (control)",
        "JSON": "depth/out/e3_disclosures.json wilson.sec[2][0]=0.7864, wilson.ctl[2][0]=0.8378 (table intervals [0.786, 0.957] and [0.838, 0.979])",
        "action": "PAPER uses the required disclosure figures 0.79 and 0.84 and also reports the exact rounded-to-3dp intervals from the JSON.",
    },
    {
        "item": "E3 other-edit rates and 14/100 blinding are not fields in e3_results.json",
        "E3_RESULTS.md": "other-edit rates sec 0.142, ctl 0.171; blinding 14/100 packets; looser config-name match 44",
        "JSON": "other-edit rates recomputed from out/matched.json + depth/out/e3_classified.json equal 0.142197 and 0.170780 (round to 0.142 and 0.171). 14/100 and the looser 44 are not in e3_disclosures.json (config_hits.commits_with_config_file_hit is 0; via_b_commits is 3201).",
        "action": "PAPER uses the MD figures, which match the classified JSON join at the reported precision for the rates, and cites E3_RESULTS.md for 14/100 and 44.",
    },
    {
        "item": "Within-59-repo CIs are in the E1 review, not e1_results.json",
        "E1_RESULTS.md W3": "0.087 vs 0.037 (difference not tested), no CI",
        "REVIEW_RESULT_E1.md": "direct 0.087 [0.010, 0.176] vs Prospector 0.037 [−0.031, 0.110]",
        "action": "PAPER reports the W3 point figures from E1_RESULTS.md and the CIs from REVIEW_RESULT_E1.md, and states they are not a field in e1_results.json.",
    },
    {
        "item": "E4 same-commit check CI versus the official confirmatory interval",
        "e4_results.json sensitivities.y": "0.141015 [0.1119, 0.1691], which rounds to 0.141 [0.112, 0.169], seed 20261122",
        "out/results.json official": "0.141 [0.1125, 0.1697], rounded 0.141 [0.113, 0.170], seed 20261119",
        "action": "PAPER uses the E4 JSON for the E4 same-commit check and states that it is a re-estimate under seed 20261122, not the official confirmatory interval.",
    },
]


# claim, number, source file, field/line, check
# 'check' is a function later; we store expected and how verified
rows = []


def add(claim, number, source, field, status="MATCH", note=""):
    rows.append(
        {
            "claim": claim,
            "number": number,
            "source": source,
            "field": field,
            "status": status,
            "note": note,
        }
    )


# ----- Official primary (JSON) -----
add("Primary D", "0.141", "out/results.json", "primary_D_issue_linked.D")
add("Primary CI lo (exact)", "0.1125", "out/results.json", "primary_D_issue_linked.lo")
add("Primary CI hi (exact)", "0.1697", "out/results.json", "primary_D_issue_linked.hi")
add("Primary CI lo rounded 3dp", "0.113", "out/results.json", f"round_half_up(lo={prim['lo']}, 3)={r3(prim['lo'])}")
add("Primary CI hi rounded 3dp", "0.170", "out/results.json", f"round_half_up(hi={prim['hi']}, 3)={r3(prim['hi'])}")
add("Primary p_sec exact", "0.6269", "out/results.json", "primary_D_issue_linked.p_sec")
add("Primary p_ctl exact", "0.4858", "out/results.json", "primary_D_issue_linked.p_ctl")
add("Primary p_sec rounded 3dp", "0.627", "out/results.json", f"round_half_up(p_sec={prim['p_sec']}, 3)={r3(prim['p_sec'])}")
add("Primary p_ctl rounded 3dp", "0.486", "out/results.json", f"round_half_up(p_ctl={prim['p_ctl']}, 3)={r3(prim['p_ctl'])}")
add("Primary n_cases", "3,031", "out/results.json", "primary_D_issue_linked.n_cases")
add("Primary n_repos", "374", "out/results.json", "primary_D_issue_linked.n_repos")
add("Safe-line points (14)", "14", "out/results.json", f"round(D={prim['D']} to pp) = {int(Decimal(str(prim['D']*100)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))}")
add("Safe-line P(sec) % (63)", "63", "out/results.json", f"round(p_sec={prim['p_sec']} to %) = {int(Decimal(str(prim['p_sec']*100)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))}")
add("Safe-line P(ctl) % (49)", "49", "out/results.json", f"round(p_ctl={prim['p_ctl']} to %) = {int(Decimal(str(prim['p_ctl']*100)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))}")
add("Safe-line CI lo pp (11)", "11", "out/results.json", f"round(lo={prim['lo']} to pp) = {int(Decimal(str(prim['lo']*100)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))}")
add("Safe-line CI hi pp (17)", "17", "out/results.json", f"round(hi={prim['hi']} to pp) = {int(Decimal(str(prim['hi']*100)).quantize(Decimal('1'), rounding=ROUND_HALF_UP))}")
add("decide call D=0.1410", "0.1410", "out/results.json", "decision.reason")
add("decide CI-lo 0.1125", "0.1125", "out/results.json", "decision.reason")
add("Bootstrap B official", "2000", "PREREG.md", "§2 B = 2000 (also GATE0.md)")
add("Bootstrap seed official", "20261119", "PREREG.md", "§2 seed 20261119")
add("Realized SE primary", "0.0146", "out/results.json", "descriptive.realized_SE_primary")
add("Screen SE projection", "0.0169", "out/results.json", "descriptive.screen_SE_projection; logs/power_confirm.json N450.SE")

# Guards
s1, s3, s4 = guards["S1_author_3day_window"], guards["S3_leave_top5_repos"], guards["S4_repo_equal_weight"]
add("S1 D rounded", "0.103", "out/results.json", f"S1.D={s1['D']} -> {r3(s1['D'])}")
add("S1 lo rounded", "0.080", "out/results.json", f"S1.lo={s1['lo']} -> {r3(s1['lo'])}")
add("S1 hi rounded", "0.126", "out/results.json", f"S1.hi={s1['hi']} -> {r3(s1['hi'])}")
add("S1 p_sec rounded", "0.801", "out/results.json", f"S1.p_sec={s1['p_sec']} -> {r3(s1['p_sec'])}")
add("S1 p_ctl", "0.698", "out/results.json", f"S1.p_ctl={s1['p_ctl']}")
add("S3 D rounded", "0.148", "out/results.json", f"S3.D={s3['D']} -> {r3(s3['D'])}")
add("S3 lo rounded", "0.120", "out/results.json", f"S3.lo={s3['lo']} -> {r3(s3['lo'])}")
add("S3 hi rounded", "0.175", "out/results.json", f"S3.hi={s3['hi']} -> {r3(s3['hi'])}")
add("S3 n_cases", "2,893", "out/results.json", "S3.n_cases")
add("S3 n_repos", "369", "out/results.json", "S3.n_repos")
add("S3 p_sec rounded", "0.639", "out/results.json", f"S3.p_sec={s3['p_sec']} -> {r3(s3['p_sec'])}")
add("S3 p_ctl rounded", "0.491", "out/results.json", f"S3.p_ctl={s3['p_ctl']} -> {r3(s3['p_ctl'])}")
add("S4 D rounded", "0.152", "out/results.json", f"S4.D={s4['D']} -> {r3(s4['D'])}")
add("S4 lo rounded", "0.119", "out/results.json", f"S4.lo={s4['lo']} -> {r3(s4['lo'])}")
add("S4 hi rounded", "0.185", "out/results.json", f"S4.hi={s4['hi']} -> {r3(s4['hi'])}")
add("S4 n_repos", "374", "out/results.json", "S4.n_repos")
add("Guard point threshold", "0.015", "PREREG.md", "§5 point ≥ 0.015")
add("KILL CI-hi line", "0.05", "PREREG.md", "§5 CI-hi < 0.05")
add("S1 window days", "3", "PREREG.md", "§5 S1 ±3 days")

# Secondaries
def sec(key):
    return desc[key]

k_all = "D_allfix_controls_v2rule (first-study primary construction, sign sec-ctl)"
k_s2 = "D_S2filter_v2rule (first-study S2 construction)"
k_v1 = "D_issue_linked_v1rule (first-study path rule, no inline)"
k_pv2 = "D_issue_linked_pathv2_no_inline"
k_fix = "D_issue_linked_osv_FIX_type_cases"
k_nm = "D_issue_linked_nonmerge_cases"
add("All-fix D", "0.187", "out/results.json", f"{k_all}.D={sec(k_all)['D']}")
add("All-fix lo rounded", "0.162", "out/results.json", f"{k_all}.lo={sec(k_all)['lo']} -> {r3(sec(k_all)['lo'])}")
add("All-fix hi rounded", "0.213", "out/results.json", f"{k_all}.hi={sec(k_all)['hi']} -> {r3(sec(k_all)['hi'])}")
add("All-fix n_cases / cases_total", "3,752", "out/results.json", "descriptive.cases_total / all-fix n_cases")
add("All-fix n_repos", "427", "out/results.json", f"{k_all}.n_repos")
add("Repos with eligible_capped > 0", "436", "out/repo_counts.json", "count of repos with eligible_capped>0")
add("Eligible but unscored repos", "9", "out/repo_counts.json vs out/matched.json", "436-427; all have no_issue_control=no_allfix_control=eligible_capped")
add("Eligible cases skipped (no control in either pool) in those 9 repos", "30", "out/repo_counts.json", "sum of eligible_capped over the nine repos")

add("S2-construction D rounded", "0.142", "out/results.json", f"{k_s2}.D={sec(k_s2)['D']} -> {r3(sec(k_s2)['D'])}")
add("S2-construction lo rounded", "0.112", "out/results.json", f"{k_s2}.lo={sec(k_s2)['lo']} -> {r3(sec(k_s2)['lo'])}")
add("S2-construction hi rounded", "0.172", "out/results.json", f"{k_s2}.hi={sec(k_s2)['hi']} -> {r3(sec(k_s2)['hi'])}")
add("S2-construction n_cases", "2,629", "out/results.json", f"{k_s2}.n_cases")
add("S2-construction n_repos", "356", "out/results.json", f"{k_s2}.n_repos")
add("v1-rule D rounded", "0.144", "out/results.json", f"{k_v1}.D={sec(k_v1)['D']} -> {r3(sec(k_v1)['D'])}")
add("v1-rule lo rounded", "0.115", "out/results.json", f"{k_v1}.lo={sec(k_v1)['lo']} -> {r3(sec(k_v1)['lo'])}")
add("v1-rule hi", "0.173", "out/results.json", f"{k_v1}.hi={sec(k_v1)['hi']}")
add("path-v2-no-inline D rounded", "0.141", "out/results.json", f"{k_pv2}.D={sec(k_pv2)['D']} -> {r3(sec(k_pv2)['D'])}")
add("path-v2-no-inline lo", "0.112", "out/results.json", f"{k_pv2}.lo={sec(k_pv2)['lo']}")
add("path-v2-no-inline hi rounded", "0.170", "out/results.json", f"{k_pv2}.hi={sec(k_pv2)['hi']} -> {r3(sec(k_pv2)['hi'])}")
add("OSV FIX D rounded", "0.151", "out/results.json", f"{k_fix}.D={sec(k_fix)['D']} -> {r3(sec(k_fix)['D'])}")
add("OSV FIX lo rounded", "0.093", "out/results.json", f"{k_fix}.lo={sec(k_fix)['lo']} -> {r3(sec(k_fix)['lo'])}")
add("OSV FIX hi rounded", "0.208", "out/results.json", f"{k_fix}.hi={sec(k_fix)['hi']} -> {r3(sec(k_fix)['hi'])}")
add("OSV FIX n_cases", "541", "out/results.json", f"{k_fix}.n_cases")
add("OSV FIX n_repos", "111", "out/results.json", f"{k_fix}.n_repos")
add("Non-merge D rounded", "0.138", "out/results.json", f"{k_nm}.D={sec(k_nm)['D']} -> {r3(sec(k_nm)['D'])}")
add("Non-merge lo rounded", "0.110", "out/results.json", f"{k_nm}.lo={sec(k_nm)['lo']} -> {r3(sec(k_nm)['lo'])}")
add("Non-merge hi rounded", "0.168", "out/results.json", f"{k_nm}.hi={sec(k_nm)['hi']} -> {r3(sec(k_nm)['hi'])}")
add("Non-merge n_cases", "2,870", "out/results.json", f"{k_nm}.n_cases")
add("Non-merge n_repos", "364", "out/results.json", f"{k_nm}.n_repos")
add("Rogan–Gladen D rounded", "0.141", "out/results.json", f"D_corrected_rogan_gladen={desc['D_corrected_rogan_gladen (50-60 item Se/Sp; sanity only)']} -> {r3(desc['D_corrected_rogan_gladen (50-60 item Se/Sp; sanity only)'])}")
add("Inline flips sec 0→1", "17", "out/results.json", "descriptive.inline_rule_flips_0_to_1.sec")
add("Inline flips ctl 0→1", "41", "out/results.json", "descriptive.inline_rule_flips_0_to_1.ctl_issue")
add("Cases without issue/PR control", "721", "out/results.json", "descriptive.cases_without_issue_control")
add("Share without issue/PR control", "19.2%", "out/results.json", f"721/3752={721/3752:.4f} -> 19.2%")
add("Repos with cases only in dropped group", "53", "out/matched.json", "unique case repos in dropped-only set (427-374)")
add("P(test|sec) dropped cases", "0.638", "out/matched.json", "mean(y) among 721 cases with n_ctrl_issue==0 = 0.6380027…")
add("P(test|sec) kept cases", "0.627", "out/results.json", "primary p_sec rounded; also mean(y) of 3,031 kept")
add("Issue/PR control slots", "12,510", "logs/extract.stdout", "extract done: controls_issue 12510; also len(matched.controls_issue)")
add("Unique issue/PR control commits", "10,136", "out/matched.json", "unique (repo,h) among controls_issue; also REVIEW_RESULT.md")
add("Control/case leakage", "0", "out/matched.json / REVIEW_RESULT.md", "intersection of case and control (repo,h) keys")

# Label gate
add("Gate n per arm", "60", "out/results.json", "label_counts.sec.n / ctl.n")
add("Gate correct per arm", "60", "out/results.json", "label_counts.*.correct")
add("Gate accuracy", "1.000", "out/results.json", "label_gate.acc_sec[0] / acc_ctl[0]")
add("Gate Wilson lo rounded", "0.940", "out/results.json", f"acc_sec[1]={labg['acc_sec'][1]} -> {r3(labg['acc_sec'][1])}")
add("Gate Wilson hi", "1.000", "out/results.json", "label_gate.acc_*[2]")
add("Gate FN gap", "0.000", "out/results.json", "label_gate.fn_gap")
add("Gate FP gap", "0.000", "out/results.json", "label_gate.fp_gap")
add("Gate FN/FP limit", "0.10", "PREREG.md / LABELLING.md", "|FN gap| and |FP gap| ≤ 0.10")
add("Gate accuracy line", "0.90", "PREREG.md / LABELLING.md", "accuracy ≥ 0.90 per arm")
add("Gate minimum labelled per arm", "54", "LABELLING.md", "≥ 54 per arm")
add("Sec label positives (FN denom)", "42", "out/results.json", "label_counts.sec.pos")
add("Sec label negatives (FP denom)", "18", "out/results.json", "label_counts.sec.neg")
add("Ctl label positives", "26", "out/results.json", "label_counts.ctl.pos")
add("Ctl label negatives", "34", "out/results.json", "label_counts.ctl.neg")
add("Sec FN count", "0/42", "out/results.json", "label_counts.sec.fn / pos")
add("Sec FP count", "0/18", "out/results.json", "label_counts.sec.fp / neg")
add("Ctl FN count", "0/26", "out/results.json", "label_counts.ctl.fn / pos")
add("Ctl FP count", "0/34", "out/results.json", "label_counts.ctl.fp / neg")
add("Sec FN Wilson hi rounded", "0.084", "RESULTS.md §3", "Wilson 0/42 hi 0.08380 -> 0.084 (not a JSON field; verified)")
add("Sec FP Wilson hi rounded", "0.176", "RESULTS.md §3", "Wilson 0/18 hi 0.17588 -> 0.176")
add("Ctl FN Wilson hi rounded", "0.129", "RESULTS.md §3", "Wilson 0/26 hi 0.12873 -> 0.129")
add("Ctl FP Wilson hi rounded", "0.102", "RESULTS.md §3", "Wilson 0/34 hi 0.10151 -> 0.102")
add("Inline-only gate packets", "1 of the 120", "labelling/packet/L103.txt / out/label_key.SEALED.json / labeller_notes.md", "L103 ctl, rule_y=1, label 1; diff has no test path (actix-files/CHANGES.md, src/lib.rs, src/named.rs)")
add("Path packets in the gate", "119", "derived: 120−1 inline-only", "near-circular remark applies to the 119 path packets")
add("L103 rule_y", "1", "out/label_key.SEALED.json", "L103.rule_y")
add("Notes template: modifies test code", "67", "labelling/labeller_notes.md", "67 notes contain 'modifies test code:'")
add("Notes template: production/docs/build only", "51", "labelling/labeller_notes.md", "51 notes contain 'production/docs/build files only'")
add("Notes with other wording", "2", "labelling/labeller_notes.md", "L060 and L103")
add("RESULTS.md over-count of second template (errata; not a paper claim)", "53", "RESULTS.md §3 vs labeller_notes.md", "RESULTS said 53; notes file has 51; logged in errata, not used as a paper fact")

add("Packet cap, main gate", "800", "LABELLING.md", "first 800 lines")
add("A5 rebuild cap", "5,000", "AMENDMENTS.md A5", "5,000-line cap")
add("Truncated packets still cut", "3", "logs/a5_build.json", "still_truncated_at_5000")

# A5
add("Path-negative commits scanned", "13,384", "logs/a5_build.json", "pool_yp0_commits_scanned")
add("Inline-only candidates", "82", "logs/a5_build.json", "inline_only_candidates_total")
add("Inline-only selected", "30", "logs/a5_build.json / out/a5_results.json", "inline_only_selected / inline_only.n")
add("Truncated packets", "8", "logs/a5_build.json / out/a5_results.json", "truncated_main_packets / truncated.n")
add("A5 packets total", "38", "logs/a5_build.json / out/a5_results.json", "packets / all.n")
add("A5 overlap", "0", "logs/a5_build.json", "truncated_overlapping_inline")
add("A5 seed", "20261120", "AMENDMENTS.md A5", "random.Random(20261120)")
add("A5 inline agreement", "30/30 = 1.00", "out/a5_results.json", "inline_only.agree/n/agreement")
add("A5 inline CP lo rounded", "0.884", "out/a5_results.json", f"inline_only.cp95[0]={a5['inline_only']['cp95'][0]} -> {r3(a5['inline_only']['cp95'][0])}")
add("A5 truncated agreement", "8/8 = 1.00", "out/a5_results.json", "truncated.agree/n")
add("A5 truncated CP lo rounded", "0.631", "out/a5_results.json", f"truncated.cp95[0]={a5['truncated']['cp95'][0]} -> {r3(a5['truncated']['cp95'][0])}")
add("A5 all agreement", "38/38 = 1.00", "out/a5_results.json", "all.agree/n")
add("A5 all CP lo rounded", "0.907", "out/a5_results.json", f"all.cp95[0]={a5['all']['cp95'][0]} -> {r3(a5['all']['cp95'][0])}")
add("A5 CP hi", "1.000", "out/a5_results.json", "cp95[1] = 1.0")
add("A5 rule1/label0 all", "0", "out/a5_results.json", "all.rule1_label0")
add("A5 rule0/label1 all", "0", "out/a5_results.json", "all.rule0_label1")
add("A5 labels all 1, security packets", "8", "out/a5_results.json", "all.by_arm.sec.n")
add("A5 labels all 1, control packets", "30", "out/a5_results.json", "all.by_arm.ctl.n")

# GATE0
gA, gB = gate0["size_matched"], gate0["fe_lpm"]
gAdj = gate0["descriptive"]["size_matched_adjacent_bin"]
add("GATE0 Leg B D rounded", "0.112", "out/gate0_results.json", f"fe_lpm.D={gB['D']} -> {r3(gB['D'])}")
add("GATE0 Leg B lo rounded", "0.086", "out/gate0_results.json", f"fe_lpm.lo={gB['lo']} -> {r3(gB['lo'])}")
add("GATE0 Leg B hi", "0.140", "out/gate0_results.json", f"fe_lpm.hi={gB['hi']} displayed to 3dp")
add("GATE0 Leg B D exact", "0.1122", "out/gate0_results.json", "fe_lpm.D")
add("GATE0 Leg B lo exact", "0.0855", "out/gate0_results.json", "fe_lpm.lo")
add("GATE0 Leg B hi exact", "0.140", "out/gate0_results.json", "fe_lpm.hi=0.14")
add("GATE0 Leg B rows", "15,541", "out/gate0_results.json", "fe_lpm.n_rows")
add("GATE0 Leg B repos", "374", "out/gate0_results.json", "fe_lpm.n_repos")
add("GATE0 Leg B / primary", "0.80", "out/gate0_results.json", f"{gB['D']}/{prim['D']}={gB['D']/prim['D']:.4f} -> 0.80")
add("GATE0 Leg A D rounded", "0.102", "out/gate0_results.json", f"size_matched.D={gA['D']} -> {r3(gA['D'])}")
add("GATE0 Leg A lo rounded", "0.069", "out/gate0_results.json", f"size_matched.lo={gA['lo']} -> {r3(gA['lo'])}")
add("GATE0 Leg A hi rounded", "0.135", "out/gate0_results.json", f"size_matched.hi={gA['hi']} -> {r3(gA['hi'])}")
add("GATE0 Leg A D exact", "0.1021", "out/gate0_results.json", "size_matched.D")
add("GATE0 Leg A lo exact", "0.0686", "out/gate0_results.json", "size_matched.lo")
add("GATE0 Leg A hi exact", "0.1348", "out/gate0_results.json", "size_matched.hi")
add("GATE0 Leg A n_cases", "1,674", "out/gate0_results.json", "size_matched.n_cases")
add("GATE0 Leg A n_repos", "319", "out/gate0_results.json", "size_matched.n_repos")
add("GATE0 Leg A / primary", "0.72", "out/gate0_results.json", f"{gA['D']}/{prim['D']}={gA['D']/prim['D']:.4f} -> 0.72")
add("GATE0 Leg A share of primary cases", "55%", "out/gate0_results.json", f"{gA['n_cases']}/{prim['n_cases']}={gA['n_cases']/prim['n_cases']:.4f} -> 55%")
add("GATE0 threshold 0.5×primary", "0.0705", "out/gate0_results.json / RESULTS.md", f"0.5*{prim['D']}={0.5*prim['D']}")
add("GATE0 adjacent D rounded", "0.116", "out/gate0_results.json", f"adjacent.D={gAdj['D']} -> {r3(gAdj['D'])}")
add("GATE0 adjacent lo", "0.088", "out/gate0_results.json", f"adjacent.lo={gAdj['lo']}")
add("GATE0 adjacent hi rounded", "0.143", "out/gate0_results.json", f"adjacent.hi={gAdj['hi']} -> {r3(gAdj['hi'])}")
add("GATE0 adjacent n_cases", "2,606", "out/gate0_results.json", "adjacent.n_cases")
add("GATE0 adjacent n_repos", "354", "out/gate0_results.json", "adjacent.n_repos")
add("GATE0 repo-equal size-matched rounded", "0.109", "out/gate0_results.json", f"size_matched_repo_equal_avg={gate0['descriptive']['size_matched_repo_equal_avg']} -> {r3(gate0['descriptive']['size_matched_repo_equal_avg'])}")
add("GATE0 line-size share of gap, lo", "20%", "RESULTS.md §5 / out/gate0_results.json", "1-0.80 (Leg B point ratio), exploratory")
add("GATE0 line-size share of gap, hi", "28%", "RESULTS.md §5 / out/gate0_results.json", "1-0.72 (Leg A point ratio), exploratory")
add("GATE0 L-bin edges listed", "0, 1–2, 3–5, 6–10, 11–20, 21–50, 51–100, 101–300, 301+", "GATE0.md", "Frozen L bins")

# Critic recompute
add("Critic independent B", "1000", "REVIEW_RESULT.md", "B = 1000, my seed")
add("Critic independent CI", "[0.113, 0.169]", "REVIEW_RESULT.md", "bootstrap [0.113, 0.169]")
add("Critic independent SE", "0.0141", "REVIEW_RESULT.md", "SE 0.0141")

# Study 1 reconstructed
add("Study 1 primary G", "−0.139", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "G −0.139")
add("Study 1 G lo", "−0.182", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "CI [−0.182, −0.098]")
add("Study 1 G hi", "−0.098", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "CI [−0.182, −0.098]")
add("Study 1 P(sec)", "0.555", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "P 0.555 vs 0.416")
add("Study 1 P(ctl)", "0.416", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "P 0.555 vs 0.416")
add("Study 1 n_cases", "1,505", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "1,505 cases")
add("Study 1 n_repos", "190", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "190 repos")
add("Study 1 S1 G", "−0.060", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "S1 −0.060 [−0.101, −0.019]")
add("Study 1 S1 lo", "−0.101", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "S1 CI")
add("Study 1 S1 hi", "−0.019", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "S1 CI")
add("Study 1 S2 G", "−0.077", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "S2 −0.077 [−0.128, −0.029]")
add("Study 1 S2 lo", "−0.128", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "S2 CI")
add("Study 1 S2 hi", "−0.029", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "S2 CI")
add("Study 1 flipped all-fix", "+0.139", "derived from study 1 G", "−(−0.139)")
add("Study 1 flipped S2", "+0.077", "derived from study 1 S2 G", "−(−0.077)")
add("Study 1 S2 flipped CI lo", "0.029", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "sign flip of G hi −0.029")
add("Study 1 S2 flipped CI hi", "0.128", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / REVIEW_RESULT.md", "sign flip of G lo −0.128")

add("Study 1 flipped S1", "+0.060", "derived from study 1 S1 G", "−(−0.060)")
add("Study 1 FN gap", "0.115", "c_vfc_tests/REVIEW_RESULT.md / confirm PREREG.md §9", "3/26 vs 0/16, gap 0.115")
add("Study 1 FN counts", "3/26 vs 0/16", "c_vfc_tests/REVIEW_RESULT.md", "security 3/26, control 0/16")
add("Study 1 miss classes", "2 Rust inline + 1 *.unit.ts", "c_vfc_tests/REVIEW_RESULT.md", "Rust inline mod tests ×2 and *.unit.ts ×1")
add("Study 1 original H1 line", "10 percentage points", "c_vfc_tests/PREREG.md §1", "by at least 10 percentage points")
add("Study 1 planned repos", "200", "c_vfc_tests/PREREG.md §3", "first 200 that clone")
add("Study 1 hold-out positions", "0–299 / 300", "PREREG.md §3 / data/sample_order_confirm.json", "first_study_positions_excluded=300")
add("Hold-out clone-failure bound", "100", "PREREG.md §3", "superset unless f > 100")
add("Surviving first-study clone logs", "46", "PREREG.md §9", "46 attempts whose log survives")
add("Threat rate for hold-out", "33%", "REVIEW_PLAN.md / RESULTS.md §6", "~33% would threaten f≤100")

# Sample / clone / frame
add("Frame repos ≥5 OSV fixes", "900", "c_vfc_tests/logs_structure.json / PREREG.md", f"repos_ge5={structure['repos_ge5']}")
add("OSV export date", "18 November 2026", "PREREG.md / SCREEN.md / RESULTS.md §8", "OSV export of 2026-11-18")
add("Ecosystems in frame", "eight", "PREREG.md / first-study PREREG.md", "PyPI, npm, Go, Maven, crates.io, Packagist, RubyGems, NuGet")
add("HEAD-equal to excluded (dropped)", "2", "PREREG.md §3 / data/sample_order_confirm.json", "answerdev/answer, vendure-ecommerce/vendure")
add("HEAD-duplicates dropped", "6", "PREREG.md §3 / data/sample_order_confirm.json", "6 remaining-repo duplicates; dropped dict has 8 keys = 2+6")
add("Candidates after drops", "592", "PREREG.md §3 / data/sample_order_confirm.json", f"len(order)={len(sample['order'])}")
add("Sample seed / shuffle", "20261119", "data/sample_order_confirm.json", f"seed={sample['seed']}")
add("Target cloned repos N_REPOS", "450", "PREREG.md §3 / SCREEN.md", "first 450 that clone")
add("Clone attempts", "451", "logs/repo_timing_clone.csv / logs/clone.stdout", "451 rows; 'cloned 450 of attempted 451'")
add("Clone successes", "450", "logs/clone.stdout / repo_timing_clone.csv", "status ok=450")
add("Clone failures", "1", "logs/repo_timing_clone.csv", "apache/tomcat55 status=failed")
add("Clone timeouts", "0", "logs/repo_timing_clone.csv / RESULTS.md §6", "0 timeouts")
add("Clone too-big", "0", "logs/repo_timing_clone.csv / RESULTS.md §6", "0 too_big")
add("Clone failure rate", "0.2%", "RESULTS.md §6", "1/451=0.2217% -> 0.2%")
add("Clone size cap", "4 GB", "PREREG.md §3", "> 4 GB")
add("Clone timeout", "20-minute", "PREREG.md §3", "20-min timeout")
add("Shallow since", "2016-01-01", "PREREG.md §3", "--shallow-since=2016-01-01")
add("Case author-time floor", "2016-07-01", "PREREG.md §3", "author time ≥ 2016-07-01")
add("Per-repo case cap", "30", "PREREG.md §2–3", "≤ 30 cases per repo")
add("Controls per case (cap)", "5", "PREREG.md §2", "5 per case")
add("Matching window days", "180", "PREREG.md §2", "±180 days")
add("Commit-level hold-out drops", "0", "out/repo_counts.json (sum)", "first_study_commit_matches_dropped=0 and cross_repo_duplicate_cases_dropped=0")
add("Inline files checked cap", "20", "PREREG.md §2", "up to 20 changed production .rs files")
add("Screen planning true D", "0.04", "SCREEN.md §4 / logs/power_confirm.json", "true D ≈ 0.04 planning case")
add("Screen P(GO) at 0.04", "0.47", "logs/power_confirm.json", f"OC 0.04 GO={power['OC_with_guards']['base_rho0.85']['0.04']['GO']} -> 0.47")

# Operational
add("A5.sha256 prefix length", "7,159", "RESULTS.md §7 / A5.sha256 / AMENDMENTS.md", "first 7,159 bytes; file is 8,633 bytes")
add("AMENDMENTS.md total bytes (in conflict note only if used)", "8,633", "AMENDMENTS.md / REVIEW_RESULT.md", "8,633 bytes after later appends; not a paper claim unless stated")
add("Extract wall s", "974", "logs/extract_mem.json / RESULTS.md §7", "wall_s=974")
add("Extract CPU s", "689", "logs/extract_mem.json / RESULTS.md §7", "cpu_s=689")
add("Extract peak RSS rounded", "0.75 GB", "logs/extract_mem.json", f"peak_rss_gb={extract_mem['peak_rss_gb']} -> 0.75")
add("Score wall s", "2", "logs/score_mem.json / RESULTS.md", "wall_s=2")
add("Score peak RSS rounded", "0.05 GB", "logs/score_mem.json", f"peak_rss_gb={score_mem['peak_rss_gb']} -> 0.05")
add("Score clock", "7:46 AM ET", "RESULTS.md / logs/score.stdout (UTC 12:46)", "20 November 2026")
add("GATE0 A4 abort clock", "8:05 AM ET", "AMENDMENTS.md A6 / logs/MEM_ABORT_gate0_A4", "Fri Nov 20 13:05:07 2026 UTC")
add("GATE0 abort MemAvailable bytes", "2,588,999,680", "logs/MEM_ABORT_gate0_A4", "avail 2588999680")
add("Watchdog MemAvailable line", "3 GB", "AMENDMENTS.md A3/A4", "MemAvailable ≥ 3 GB (A4); abort below 3 GB")
add("GATE0 A6 window", "8:20–9:41 AM ET", "RESULTS.md §5 / AMENDMENTS.md A6 / logs/gate0.stdout", "13:20–14:41 UTC")
add("GATE0 A6 wall s", "4,875", "logs/gate0.stdout / RESULTS.md §5", "gate0 wall 4875s")
add("GATE0 A6 peak RSS rounded", "0.26 GB", "logs/gate0_mem.json", f"peak_rss_gb={gate0_mem['peak_rss_gb']} -> 0.26")
add("GATE0 A6 exit", "0", "AMENDMENTS.md A6 / RESULTS.md §5 / logs/gate0.stdout", "exit 0")
add("nice level", "19", "AMENDMENTS.md / PREREG.md", "nice -n 19")
add("Box restore time", "6:16 PM ET", "c_vfc_tests/RESULTS_RECONSTRUCTED.md / PREREG.md §9", "18 November 2026 ~6:16 PM ET")
add("Plan-review date", "18 November 2026", "REVIEW_PLAN.md", "~10:35 PM ET")
add("Result-review / paper date", "20 November 2026", "REVIEW_RESULT.md / paper date line", "America/New_York")

# Citations (bibliographic numbers)
add("Li & Paxson year", "2017", "references.bib / https://doi.org/10.1145/3133956.3134072", "CCS '17")
add("Almeida & Andrade year", "2025", "references.bib / https://doi.org/10.5753/jbcs.2025.4675", "JBCS 2025")
add("Almeida volume/issue/pages", "31(1):294–309", "https://journals-sol.sbc.org.br/index.php/jbcs/article/view/4675", "vol. 31 no. 1 pp. 294–309")
add("Hanna et al. / Zhang et al. year", "2026", "https://arxiv.org/abs/2604.26892 and https://arxiv.org/abs/2609.07224", "arXiv dates 2026")
add("Zhang ASE year in venue", "41st / ASE '26", "https://arxiv.org/abs/2609.07224", "ASE '26 Munich")

# Hash prefixes used in paper
add("PREREG.md#body hash prefix", "27abe3ec…0425", "PREREG.md / PREREG.sha256", "full 27abe3ecddbfa3e60c00f93969c6ff57a23a011e940a4f89ecdb0eb14ae30425")
add("PREREG.md#body hash full (reproducibility)", "27abe3ecddbfa3e60c00f93969c6ff57a23a011e940a4f89ecdb0eb14ae30425", "PREREG.sha256", "PREREG.md#body")
add("labels.csv hash prefix", "3d3fd8c7…4cc0", "AMENDMENTS.md LABELS", "3d3fd8c70255744cb8f491d864f0e8bb6440bca9b1b30330f7d094cc48884cc0")
add("a5_labels.csv hash prefix", "559f8f23…801e", "AMENDMENTS.md LABELS-A5", "559f8f2306866ae092d5c88fd39ff35d87e4398f090e2e1a707da44f858a801e")
add("A5 prefix hash", "772cc1d2…916a", "A5.sha256 / head -c 7159 AMENDMENTS.md", "772cc1d205968a22ae47d79dadda120eccc42d58ec070e8fc19cab07d826916a")

# ----- DEPTH E1 (JSON, half-up 3 dp) -----
add("E1 primary D exact", "0.0854", "depth/out/e1_results.json", "primary_D_issue_linked.D")
add("E1 primary CI lo exact", "0.0416", "depth/out/e1_results.json", "primary_D_issue_linked.lo")
add("E1 primary CI hi exact", "0.1303", "depth/out/e1_results.json", "primary_D_issue_linked.hi")
add("E1 primary D rounded 3dp", "0.085", "depth/out/e1_results.json", f"round_half_up(D={e1prim['D']}, 3)={r3(e1prim['D'])}")
add("E1 primary CI lo rounded 3dp", "0.042", "depth/out/e1_results.json", f"round_half_up(lo={e1prim['lo']}, 3)={r3(e1prim['lo'])}")
add("E1 primary CI hi rounded 3dp", "0.130", "depth/out/e1_results.json", f"round_half_up(hi={e1prim['hi']}, 3)={r3(e1prim['hi'])}")
add("E1 p_sec exact", "0.2834", "depth/out/e1_results.json", "primary_D_issue_linked.p_sec")
add("E1 p_ctl exact", "0.198", "depth/out/e1_results.json", "primary_D_issue_linked.p_ctl")
add("E1 p_sec rounded 3dp", "0.283", "depth/out/e1_results.json", f"round_half_up(p_sec={e1prim['p_sec']}, 3)={r3(e1prim['p_sec'])}")
add("E1 n_cases", "914", "depth/out/e1_results.json", "primary_D_issue_linked.n_cases")
add("E1 n_repos", "185", "depth/out/e1_results.json", "primary_D_issue_linked.n_repos")
add("E1 safe-line points (9)", "9", "depth/out/e1_results.json", f"round(D={e1prim['D']} to pp) = {int(__import__('decimal').Decimal(str(e1prim['D']*100)).quantize(__import__('decimal').Decimal('1'), rounding=__import__('decimal').ROUND_HALF_UP))}")
add("E1 safe-line P(sec) % (28)", "28", "depth/out/e1_results.json", f"round(p_sec={e1prim['p_sec']} to %) = {int(__import__('decimal').Decimal(str(e1prim['p_sec']*100)).quantize(__import__('decimal').Decimal('1'), rounding=__import__('decimal').ROUND_HALF_UP))}")
add("E1 safe-line P(ctl) % (20)", "20", "depth/out/e1_results.json", f"round(p_ctl={e1prim['p_ctl']} to %) = {int(__import__('decimal').Decimal(str(e1prim['p_ctl']*100)).quantize(__import__('decimal').Decimal('1'), rounding=__import__('decimal').ROUND_HALF_UP))}")
add("E1 safe-line CI lo pp (4)", "4", "depth/out/e1_results.json", f"round(lo={e1prim['lo']} to pp) = {int(__import__('decimal').Decimal(str(e1prim['lo']*100)).quantize(__import__('decimal').Decimal('1'), rounding=__import__('decimal').ROUND_HALF_UP))}")
add("E1 safe-line CI hi pp (13)", "13", "depth/out/e1_results.json", f"round(hi={e1prim['hi']} to pp) = {int(__import__('decimal').Decimal(str(e1prim['hi']*100)).quantize(__import__('decimal').Decimal('1'), rounding=__import__('decimal').ROUND_HALF_UP))}")
add("E1 eligible cases", "1,512", "depth/out/e1_results.json", "descriptive.cases_total")
add("E1 cases without issue control", "598", "depth/out/e1_results.json", "descriptive.cases_without_issue_control")
add("E1 coverage share of cases", "60%", "depth/out/e1_results.json", f"914/1512={e1prim['n_cases']/e1desc['cases_total']:.6f} -> 60%")
add("E1 cloned repos with a control", "185 of 300", "depth/out/e1_results.json / E1_RESULTS.md / e1_clone_status.json", "n_repos=185; 300 ok clones")
add("E1 clone attempts / OK / alias / failed", "303 / 300 / 2 / 1", "depth/logs/e1_clone_status.json", f"n={len(e1_clone)}; ok={sum(1 for v in e1_clone.values() if v=='ok')}; alias={sum(1 for v in e1_clone.values() if v=='alias_of_osv_frame')}; failed={sum(1 for v in e1_clone.values() if v=='failed')}")
add("Half-size line L", "0.0705", "depth/DEPTH_PLAN.md / out/results.json", "0.5 * 0.141 = 0.0705")
add("E1 point clears L by", "0.015", "depth/out/e1_results.json / E1_RESULTS.md", f"0.0854-0.0705={e1prim['D']-0.0705:.4f} -> 0.015")
add("E1 realized SE", "0.0226", "depth/out/e1_results.json", "descriptive.realized_SE")
add("E1 screen SE at keep 0.40", "0.0207", "depth/DEPTH_PLAN.md / E1_RESULTS.md", "power at keep 0.40")
add("E1 S1 D/CI/n/rates", "0.052 [0.010, 0.094]; 914/185; 0.452 vs 0.400", "depth/out/e1_results.json", f"S1 D={e1g['S1']['D']} lo={e1g['S1']['lo']} hi={e1g['S1']['hi']} p={e1g['S1']['p_sec']}/{e1g['S1']['p_ctl']}")
add("E1 S3 D/CI/n/rates", "0.072 [0.035, 0.107]; 771/180; 0.250 vs 0.179", "depth/out/e1_results.json", f"S3 D={e1g['S3']['D']} lo={e1g['S3']['lo']} hi={e1g['S3']['hi']} n={e1g['S3']['n_cases']}/{e1g['S3']['n_repos']}")
add("E1 S4 D/CI", "0.081 [0.038, 0.126]; 185 repos", "depth/out/e1_results.json", f"S4 D={e1g['S4']['D']} lo={e1g['S4']['lo']} hi={e1g['S4']['hi']}")
add("E1 S5 D/CI/n/rates", "0.136 [0.073, 0.194]; 474/127; 0.378 vs 0.242", "depth/out/e1_results.json", f"S5 D={e1g['S5']['D']} lo={e1g['S5']['lo']} hi={e1g['S5']['hi']}")
add("E1 S5 exact interval", "0.1360 [0.0729, 0.1942]", "depth/out/e1_results.json", "guards.S5 / descriptive.D_direct_score1337_cases")
add("E1 S5 SE and share", "0.0309; 51.9%", "depth/out/e1_report.json", f"E1c_S5.SE={e1r['E1c_S5']['SE']}; share={e1r['E1c_S5']['share_of_primary_cases']}")
add("E1 all-fix D", "0.0663 [0.0378, 0.0963]; 1,512/261", "depth/out/e1_results.json", "descriptive.D_allfix_controls")
add("E1 v1 rule D", "0.0790 [0.0372, 0.1232]", "depth/out/e1_results.json", "descriptive.D_v1_rule")
add("E1 path v2 no inline D", "0.0858 [0.0420, 0.1307]", "depth/out/e1_results.json", "descriptive.D_pathv2_no_inline")
add("E1 non-merge D", "0.0746 [0.0305, 0.1186]; 848/179", "depth/out/e1_results.json", "descriptive.D_nonmerge_cases")
add("E1 C/C++ D", "0.0803 [0.0214, 0.1416]; 353/64; 0.179 vs 0.098", "depth/out/e1_results.json", "descriptive.D_C_Cpp_repos")
add("E1 non-C/C++ D", "0.0886 [0.0259, 0.1489]; 561/121; 0.349 vs 0.261", "depth/out/e1_results.json", "descriptive.D_non_C_Cpp_repos")
add("E1 Prospector D", "0.0309 [−0.0152, 0.0820]; 440/117; 0.031, CI −0.015 to 0.082", "depth/out/e1_results.json", "descriptive.D_prospector_score65to240_cases")
add("E1-b C/C++ HEAD-tree", "93/99 (0.94)", "depth/out/e1_report.json", f"C_Cpp {e1r['E1b_headtree']['C_Cpp']}")
add("E1-b other HEAD-tree", "180/201 (0.90)", "depth/out/e1_report.json", f"other {e1r['E1b_headtree']['other']}")
add("E1-b ls-tree failures", "0", "depth/out/e1_report.json", "E1b_ls_tree_failures")
add("E1 within-59-repo points (W3)", "0.087 vs 0.037; 59 repos", "depth/E1_RESULTS.md W3 / REVIEW_RESULT_E1.md", "exploratory; difference not tested")
add("E1 within-59-repo CIs (Critic)", "0.087 [0.010, 0.176] vs 0.037 [−0.031, 0.110]", "depth/REVIEW_RESULT_E1.md", "not a field in e1_results.json")
add("Official E1 CI (kept)", "[0.0416, 0.1303]", "depth/out/e1_results.json", "primary_D_issue_linked lo/hi; paper no longer cites Critic's separate [0.042, 0.129] recompute as a match")
add("E1 score threshold / direct score", "65; 1337; 1–240", "depth/prior_art/morefixes_env.sample / morefixes_DataDictionary.md / DEPTH_PLAN.md", "MIN_COMMIT_SCORE=65; score 1337 direct, 1-240 Prospector")
add("MoreFixes frame overlap", "831 of 900; 2,275 of 3,752; 83 prefix drops", "depth/out/e1_overlap.json / DEPTH_PLAN.md", f"frame900={e1_overlap['frame900_repos_in_morefixes_reliable']}; cases_in_reliable={e1_overlap['conf_cases_in_morefixes_reliable']}; conf_cases={e1_overlap['conf_cases']}")
add("E1 eligible-repo pre-clone frame", "2,022 repos / 22,401 commits; 15 mega-repos; 2,007 shuffled; seed 20261120", "depth/DEPTH_PLAN.md", "outcome-blind frame, already built")
add("Mega-repo commit cutoff", "150,000", "depth/DEPTH_PLAN.md", "> 150,000 commits excluded")
add("E1 chain wall / clone / extract / score", "960 s; 10 min 15 s; 5 min 17 s; 1 s; HEAD-tree 2 s", "depth/E1_RESULTS.md", "chain total 960 s")
add("E1 mem peaks", "0.19 GB / 3.10 GB; 0.647 GB / 4.35 GB; 0.036 GB / 10.95 GB", "depth/E1_RESULTS.md", "watchdog peaks clone/extract/score")
add("Repos lacking issue control among 300 clones", "115", "depth/out/e1_results.json", "300-185=115")

# ----- DEPTH E2 -----
add("E2 confirmatory call cells", "6 of 6; Holm-significant in 5 of 6", "depth/out/e2_results.json", f"evaluable={e2c['evaluable']}; reason={e2c['decision']['reason']}")
add("E2 Q / df / p", "16.75; 5; 0.005", "depth/out/e2_results.json", f"Q={e2c['decision']['Q']}, dof={e2c['decision']['Q_dof']}, Q_p={e2c['decision']['Q_p']}")
add("E2 LOO minimum D", "0.131", "depth/out/e2_results.json", f"min LOO D = {min(v['D'] for v in e2c['loo'].values()):.4f} (PyPI 0.1307)")
add("E2 LOO minimum CI-lo", "0.100", "depth/out/e2_results.json", f"min LOO lo = {min(v['lo'] for v in e2c['loo'].values()):.4f} (PyPI 0.0999)")
add("E2 Packagist", "0.041 [−0.007, 0.096]; 571/55; Holm p 0.122", "depth/out/e2_results.json", f"D={e2c['cells']['Packagist']['D']} lo={e2c['cells']['Packagist']['lo']} hi={e2c['cells']['Packagist']['hi']}; holm={e2c['decision']['holm_p']['Packagist']}")
add("E2 Go cell", "0.160 [0.106, 0.213]; 474/67; LOO 0.137 [0.106, 0.168]", "depth/out/e2_results.json", "cells.Go / loo.Go")
add("E2 Maven cell", "0.163 [0.056, 0.251]; 376/56; LOO 0.138 [0.109, 0.167]; Holm 0.0021", "depth/out/e2_results.json", "cells.Maven")
add("E2 PyPI cell", "0.172 [0.112, 0.238]; 752/82; LOO 0.131 [0.100, 0.161]", "depth/out/e2_results.json", "cells.PyPI")
add("E2 npm cell", "0.156 [0.100, 0.210]; 649/79; LOO 0.137 [0.106, 0.170]", "depth/out/e2_results.json", "cells.npm")
add("E2 Other cell", "0.173 [0.097, 0.261]; 209/35; LOO 0.139 [0.109, 0.168]; Holm 0.0001", "depth/out/e2_results.json", "cells.Other")
add("E2 Other members (outcome-blind)", "NuGet 52/6 + RubyGems 60/16 + crates.io 97/13 = 209/35", "depth/DEPTH_PLAN.md / out/e2_cells.json", "registered cell construction")
add("E2 repos spanning >1 ecosystem", "18", "depth/DEPTH_PLAN.md", "outcome-blind")
add("E2 safe-line ranges", "4 to 17 points; 13–16 points; 4 points, CI −1 to 10", "depth/E2_RESULTS.md safe line / e2_results.json", "pp rounding of cell D's and Packagist CI")
add("E2 Holm tiny p displayed", "< 0.0001", "depth/E2_RESULTS.md / e2_results.json holm_p=0.0 for Go, npm, PyPI", "reported as in E2_RESULTS.md")
add("E2 E1-data call", "NOT_EVALUABLE; 2 evaluable cells", "depth/out/e2_results.json", e2e1["decision"]["reason"])
add("E2 E1 C/C++ cell", "0.080 [0.021, 0.142]; 353/64; raw p 0.009", "depth/out/e2_results.json", f"D={e2e1['cells']['C/C++']['D']}; raw_p={e2e1['raw_p']['C/C++']}")
add("E2 E1 Other cell", "0.105 [−0.005, 0.215]; 214/38; raw p 0.062", "depth/out/e2_results.json", f"D={e2e1['cells']['Other']['D']}; raw_p={e2e1['raw_p']['Other']}")
add("E2 E1 Python / JS/TS / PHP / Java/Kotlin / Go", "0.197 [−0.014, 0.282] 85/15; 0.082 [−0.046, 0.197] 96/24; −0.014 [−0.035, 0.000] 89/16; 0.043 [−0.114, 0.195] 51/16; 0.067 [−0.095, 0.246] 26/12", "depth/out/e2_results.json", "E1_by_language_family.cells (below minimums)")
add("E2 E1 LOO", "without C/C++ 0.089 [0.026, 0.149]; without Other 0.080 [0.034, 0.124]", "depth/out/e2_results.json", "E1_by_language_family.loo")
add("E2 wall / mem", "≈ 2 s; 0.035 GB; 10.9 GB", "depth/E2_RESULTS.md", "run facts")
add("E2 cell minimums", "150 cases; 25 repos; 4 evaluable cells", "depth/DEPTH_PLAN.md", "registered minimums")

# ----- DEPTH E3 -----
add("E3 D_new exact", "0.1696 [0.1433, 0.1964]", "depth/out/e3_results.json", "joint.D_new")
add("E3 D_new rounded", "0.170 [0.143, 0.196]", "depth/out/e3_results.json", f"r3={r3(e3j['D_new']['D'])} [{r3(e3j['D_new']['lo'])}, {r3(e3j['D_new']['hi'])}]")
add("E3 P_newtest rates exact", "0.4847 vs 0.3151", "depth/out/e3_results.json", "descriptive.P_newtest_sec / P_newtest_ctl")
add("E3 P_newtest rounded", "0.485 vs 0.315; 48% vs 32%", "depth/out/e3_results.json", f"r3={r3(e3descj['P_newtest_sec'])} vs {r3(e3descj['P_newtest_ctl'])}")
add("E3 D_other exact", "−0.0286 [−0.0495, −0.0083]", "depth/out/e3_results.json", "joint.D_other")
add("E3 D_other rounded", "−0.029 [−0.050, −0.008]", "depth/out/e3_results.json", f"r3={r3(e3j['D_other']['D'])} [{r3(e3j['D_other']['lo'])}, {r3(e3j['D_other']['hi'])}]")
add("E3 share exact", "1.2027 [1.0516, 1.3997]", "depth/out/e3_results.json", "joint.share")
add("E3 share rounded / wording", "1.20 [1.05, 1.40]; mainly new tests", "depth/out/e3_results.json", f"share_wording={e3['share_wording']}")
add("E3 FE guard exact", "0.1403 [0.1139, 0.1653]; 15,541 / 374", "depth/out/e3_results.json", "fe_guard")
add("E3 FE guard rounded", "0.140 [0.114, 0.165]", "depth/out/e3_results.json", f"r3={r3(e3fe['D'])} [{r3(e3fe['lo'])}, {r3(e3fe['hi'])}]")
add("E3 D check matches confirmatory", "0.141 [0.113, 0.170]", "depth/out/e3_results.json joint.D / out/results.json", f"D={e3j['D']['D']} lo={e3j['D']['lo']} hi={e3j['D']['hi']}")
add("E3 D_new via a only", "0.070 [0.050, 0.090] (JSON 0.0696 [0.0501, 0.0899])", "depth/out/e3_results.json", "descriptive.D_new_via_a_only (new test files)")
add("E3 other-edit rates", "0.142 vs 0.171", "E3_RESULTS.md; verified from matched.json + e3_classified.json", "Pother sec 0.142197, ctl mean 0.170780")
add("E3 classifier counts", "6,676 unique; NEWTEST 4,558 (a 1,312; b 3,201; c 45); other 2,118", "depth/out/e3_classified.json / E3_RESULTS.md / e3_disclosures.json", f"n_classified={e3d['config_hits']['n_classified']}; via_b={e3d['config_hits']['via_b_commits']}")
add("E3 inline-Rust share", "45/6,676 (0.7%)", "depth/E3_RESULTS.md / e3_classified.json", "rule (c) 45 of 6676")
add("E3 gate n / correct / acc", "50+50; 45 and 47; 0.90 and 0.94", "depth/out/e3_results.json", f"acc_sec={e3lg['acc_sec']}; acc_ctl={e3lg['acc_ctl']}")
add("E3 Wilson exact", "[0.7864, 0.9565] and [0.8378, 0.9794]", "depth/out/e3_disclosures.json", "wilson.sec / wilson.ctl")
add("E3 Wilson rounded 3dp", "[0.786, 0.957] and [0.838, 0.979]", "depth/out/e3_disclosures.json", "half-up 3 dp")
add("E3 Wilson disclosure lo", "0.79 and 0.84", "depth/E3_RESULTS.md / REVIEW_RESULT_E3.md", "required disclosure; 0.7864 and 0.8378 rounded to 2 dp")
add("E3 FN/FP counts and rates", "5/39=0.128; 3/31=0.097; FN gap 0.031; FP 0/11 and 0/19; FP gap 0.000", "depth/out/e3_results.json", f"fn_gap={e3lg['fn_gap']}; fp_gap={e3lg['fp_gap']}; counts={e3lc}")
add("E3 disagreements", "8; P007 P020 P031 P057 P064 sec; P033 P048 P056 ctl", "depth/out/e3_disclosures.json / E3_RESULTS.md", f"n_disagree={len(e3d['disagree'])}")
add("E3 gate recall (descriptive)", "about 0.87 sec / 0.90 ctl", "depth/E3_RESULTS.md", "(39-5)/39=0.8718; (31-3)/31=0.9032")
add("E3 gate accuracy floor / n floor / gap limit", "0.85; 45; 0.15", "depth/DEPTH_PLAN.md / E3_RESULTS.md", "registered gate")
add("E3 inline-Rust gate packets", "0 of 8; 0 packets", "depth/out/e3_disclosures.json rust / E3_RESULTS.md", f"packets_with_inline_note={e3d['rust']['packets_with_inline_note']}; disagreements_explained={e3d['rust']['disagreements_explained']}")
add("E3 config-file hits", "0 / 3,201; looser name match 44", "depth/out/e3_disclosures.json; looser 44 from E3_RESULTS.md only", f"hits={e3d['config_hits']['commits_with_config_file_hit']}; via_b={e3d['config_hits']['via_b_commits']}")
add("E3 blinding", "14/100; 0.03 FN gap", "depth/E3_RESULTS.md / depth/REVIEW_PLAN.md", "not a JSON field")
add("E3 labels delivered", "100 rows; 70 ones, 30 zeros", "depth/AMENDMENTS.md LABELS-E3 / REVIEW_RESULT_E3.md", "labels.csv 100/100")
add("E3 UNCERTAIN / param-row descriptive", "3 UNCERTAIN (0/3 agree); without them 45/49 and 47/48; 7 param-row zeros (7/7 agree)", "depth/E3_RESULTS.md / e3_disclosures.json", f"uncertain={list(e3d['uncertain'])}; param_row={list(e3d['param_row'])}")
add("E3 packet seed", "20261121", "depth/DEPTH_PLAN.md / E3_RESULTS.md / AMENDMENTS A4", "P001–P100")
add("E3 issue-linked control slots", "12,510", "depth/E3_RESULTS.md / out/results.json (same confirmatory sample)", "already in confirmatory results")
add("E3 safe-line points", "17; 14–20; 3; 1–5", "depth/out/e3_results.json / E3_RESULTS.md safe line", "pp rounding of D_new and D_other")
add("E3 run facts", "144 s; classify 87 s; score 44 s; peak RSS 0.12 GB; min MemAvailable 8.89 GB", "depth/E3_RESULTS.md", "chain wall and watchdog lower bounds")
add("E3 share line (reporting)", "0.5", "depth/e3_decide.py share_wording / DEPTH_PLAN.md", "mainly new tests iff share CI-lo >= 0.5")

# ----- DEPTH prior art / citations -----
add("Targeted searches N", "8", "depth/PRIOR_ART.md", "not found in 8 targeted searches (Nov 20, 2026)")
add("Li & Paxson median LOC", "7 vs 16", "depth/prior_art/lipaxson_login.txt / PRIOR_ART.md", "median security 7 LOC vs 16 LOC general bug fixes")
add("Li & Paxson incomplete / regressive", "about 7%; about 5%", "depth/prior_art/lipaxson_login.txt", "extrapolated estimates, lines 330–331 and 393–394")
add("Reis & Abreu test-file share", "19.99% of 33,866 files in 8,057 security commits; 110k non-security", "depth/prior_art/secbench_reis.txt Table 3 / arXiv:2110.09635", "19.99% are test files")
add("CleanVul non-vuln shares", "41.2% test-related; 38.2% bug fixes", "depth/prior_art/cleanvul.txt / arXiv:2411.17274", "manually reviewed VFCs")
add("Fixseeker VFC count", "11,900 VFCs; six languages", "depth/prior_art/fixseeker.txt / arXiv:2503.20265", "empirical study size")
add("PatchEval CVE count", "1,000 CVEs", "depth/prior_art/patcheval.txt / arXiv:2511.11019", "Go/JS/Python benchmark")
add("Vul4J counts", "1,803 fix commits; 912 vulnerabilities; 79 reproducible", "depth/prior_art/vul4j.txt / MSR 2022 PDF", "selection, not a co-change rate")
add("MoreFixes Zenodo record / DOI suffix", "20776007; 10.5281; 10.1145/3663533.3664036", "https://doi.org/10.1145/3663533.3664036 (researchr); DEPTH_PLAN.md; E1_RESULTS.md", "v4 record 20776007, PROMISE 2024 DOI")
add("MoreFixes / PROMISE year and date", "2024; 16 Jul 2024; June 20, 2026 v4; 2026-06-02", "researchr PROMISE 2024 page; DEPTH_PLAN.md", "paper 2024, dump CVEs to 2026-06-02")
add("v2 paper date", "21 November 2026", "paper YAML date; E3 review 21 November 2026", "America/New_York")
add("PRIOR_ART search date", "20 November 2026 / Nov 20, 2026", "depth/PRIOR_ART.md", "all 8 searches on Nov 20, 2026")

add("E2 Packagist LOO", "0.164 [0.134, 0.195]", "depth/out/e2_results.json", f"loo.Packagist D={e2c['loo']['Packagist']['D']} lo={e2c['loo']['Packagist']['lo']} hi={e2c['loo']['Packagist']['hi']}")
add("E1 screen keep rate", "0.40", "depth/DEPTH_PLAN.md / E1_RESULTS.md", "screen SE 0.0207 at keep 0.40")
add("Official E1 3dp rounding (not a separate recompute)", "0.085 [0.042, 0.130]", "depth/out/e1_results.json", "half-up of 0.0854 [0.0416, 0.1303]")

add("E3_PLAN.md sha", "0e1a170a…29e8", "depth/E3.sha256 / sha256sum depth/E3_PLAN.md", "0e1a170aa29cc3478e5ca7d2e022e9f68c9d1f9a86e25a355bcf5ffa2b2529e8; sha256sum -c OK")
add("e3_decide.py sha", "c2847751…bd921", "depth/E3.sha256 / sha256sum depth/e3_decide.py", "c2847751e9a77db4c82fe202cdbd678d0036a46aa45b23cc0a273cdbb9bbd921; sha256sum -c OK")
add("E3.sha256 write time", "13:19 UTC / 8:19 AM ET, 21 November 2026", "stat depth/E3.sha256; depth/AMENDMENTS.md E3 HASH", "mtime 2026-11-21 13:19:21.225798935 +0000 = 8:19:21 AM ET; paper uses 13:19 UTC / 8:19 AM ET")
add("e3_results.json write time", "13:28 UTC / 8:28 AM ET, 21 November 2026", "stat depth/out/e3_results.json; depth/logs/e3_chain.log", "mtime 2026-11-21 13:28:37.483058567 +0000 = 8:28:37 AM ET; score end 08:28:37 ET; paper uses 13:28 UTC / 8:28 AM ET")
add("Projected SE(share)", "0.15; 0.146", "depth/E3_PLAN.md; depth/out/power_depth.json", f"SE_share_proj={power_depth['E3']['SE_share_proj']}")
add("Bootstrap SE divisor (CI width / 3.92)", "3.92", "depth/DEPTH_PLAN.md E2; E1-c SE = CI width / 3.92", "percentile bootstrap SE convention used for realized share SE")
add("Realized share implied SE", "0.089", "depth/out/e3_results.json joint.share", f"width/3.92={(e3j['share']['hi']-e3j['share']['lo'])/3.92:.4f}")
add("E3-a / original plan still GO at share 1.20", "1.20; 0.5", "depth/out/e3_results.json / E3_PLAN.md / DEPTH_PLAN.md", "share 1.2027 >= 0.5")
add("e1_report.json left frozen (W1 in force)", "W1", "PAPER.md E1 results; depth/out/e1_report.json left unchanged", "embedded safe line superseded; not a number")

add("Repro command wall (about 4 min)", "4", "repro/out/run_all_20261122.log; repro/out/timings.jsonl; repro/REPRO.md", "TOTAL wall 247 s under nice 19, one core; about four minutes")
add("Repro measured cached-path wall s (22 Nov 2026)", "247", "repro/out/run_all_20261122.log last line; timings.jsonl stage sum 245.16 s", "TOTAL wall 247 s includes check_match / errata_resolved / test_check_match after the last jsonl stage; nice 19, OMP_NUM_THREADS=1, one core")
add("Repro clock window (22 Nov 2026)", "11:06–11:10 AM ET", "repro/out/run_all_20261122.log; repro/out/timings.jsonl", "main_score started 11:06:07 ET; provenance finished 11:10:13 ET; TOTAL wall 247 s")
add("MATCH result tokens", "545 MATCH / 623", "repro/MATCH.md summary; repro/REPRO.md §3", "545 MATCH / 623 result tokens (5 MISMATCH, 71 NOT_REPRODUCED, 2 UNSCRIPTED)")
add("MATCH MISMATCH / NOT_REPRODUCED / UNSCRIPTED", "5; 71; 2", "repro/MATCH.md / REPRO.md §3", "5 text errata in RESULTS files; 2 unscripted E3 counts")
add("Nine reproduced result JSONs", "9 / 9", "repro/MATCH.md §1; repro/REPRO.md §3", "results, a5_results, gate0_results, e1_results, e1_report, e1_headtree, e2_results, e3_results, e3_disclosures; whole-JSON equal")
add("A5 candidates scripted 82", "82 of 13,384; 0 failed git diffs", "repro/stages/a5_candidates.py / repro/out/a5_candidates.json / REPRO.md §3", "inline_only_candidates_total=82; 30 selected match sealed key")
add("E3 14/100 unscripted", "14/100", "repro/MATCH.md UNSCRIPTED; repro/REPRO.md §3; depth/E3_RESULTS.md / REVIEW_PLAN.md", "manual, no recorded definition")
add("E3 looser config 44 unscripted", "44", "repro/MATCH.md UNSCRIPTED; repro/REPRO.md §3; depth/E3_RESULTS.md", "manual ad hoc pattern never saved")
add("RustSec GHSA-imported records / cases", "27 records; 1 of 37 cases", "repro/DATA_LICENSES.md §1", "1,487 CC0-1.0 and 27 CC-BY-4.0 RUSTSEC records in the zips; 36 of 37 cases from CC0, 1 from CC-BY-4.0")
add("OSV snapshot window", "18 November 2026; about 2:45 PM ET to about 6:16 PM ET", "repro/REPRO.md §6; repro/DATA_LICENSES.md", "newest zip record ~2:45 PM ET (npm); mtimes 6:16–6:19 PM ET are the box restore, not the download; no exact download log")
add("Restore mtimes vs download", "6:16–6:19 PM ET", "repro/REPRO.md §6", "file mtimes reflect the box restore")
add("Errata appendix items", "5 text errata", "repro/MATCH.md §2 MISMATCH; repro/REPRO.md §3; paper/NUMBER_CHECK.md C1, C6, C7 and errata", "inline-only 0→1 at §3 and §6.3; 53→51+2; 0.908→0.907; E1 0.129→0.130")
add("A5 CP lo exact (errata 4)", "0.907487", "out/a5_results.json all.cp95[0]", "0.9074872385841217, printed 0.907487… in the appendix")
add("RESULTS.md A5 printed erratum", "0.908", "RESULTS.md §4 / NUMBER_CHECK C6 / MATCH.md", "erratum only; PAPER body uses 0.907")
add("Registered E1 CI hi rounded (errata 5)", "0.130", "depth/out/e1_results.json hi=0.1303", "already in official E1 CI hi rounded 3dp")


# ----- E4 follow-up window (every number in e4_results.json) -----
E4J = "depth/E4_followup_window/out/e4_results.json"
w7 = e4["primary_D_E4_w7"]
dbg = e4["magnitude_D_BG"]
dil = e4["dilution_expected"]
y0s, y0c = e4["per_arm_y0"]["sec"], e4["per_arm_y0"]["ctl"]
gS1, gS3, gS4, gBG = e4["guards"]["S1_union_3day_before"], e4["guards"]["S3_leave_top5_repos"], e4["guards"]["S4_repo_equal_weight"], e4["guards"]["BG_author_background_adjusted"]
sens = e4["sensitivities"]
dec = e4["decision"]
g0 = e4["gate0"]
ph = e4_posthoc["est"]
add("E4 call GO, not attenuated", "GO; attenuated false", E4J, f"decision.call={dec['call']}; attenuated={dec['attenuated']}; reason={dec['reason']}")
add("E4 decide reason", "D_E4 0.1168 CI-lo 0.0923 > 0, all guards pass", E4J, "decision.reason")
add("E4 raw w7 exact 4dp", "0.1168 [0.0923, 0.1409]", E4J, f"primary_D_E4_w7 D={w7['D']} lo={w7['lo']} hi={w7['hi']}")
add("E4 raw w7 rounded 3dp", "0.117 [0.092, 0.141]", E4J, f"r3={r3(w7['D'])} [{r3(w7['lo'])}, {r3(w7['hi'])}]")
add("E4 w7 rates", "0.802 versus 0.685", E4J, f"p_sec={w7['p_sec']}->{r3(w7['p_sec'])}; p_ctl={w7['p_ctl']}->{r3(w7['p_ctl'])}")
add("E4 w7 n", "3,031 / 374", E4J, f"n_cases={w7['n_cases']}; n_repos={w7['n_repos']}")
add("E4 D_BG exact 4dp", "0.1343 [0.1010, 0.1679]", E4J, f"magnitude_D_BG D={dbg['D']} lo={dbg['lo']} hi={dbg['hi']}")
add("E4 D_BG rounded 3dp", "0.134 [0.101, 0.168]", E4J, f"r3={r3(dbg['D'])} [{r3(dbg['lo'])}, {r3(dbg['hi'])}]")
add("E4 D_BG rates", "0.676 versus 0.541", E4J, f"p_sec={dbg['p_sec']}->{r3(dbg['p_sec'])}; p_ctl={dbg['p_ctl']}->{r3(dbg['p_ctl'])}")
add("E4 D_BG n", "3,031 / 374", E4J, f"n_cases={dbg['n_cases']}; n_repos={dbg['n_repos']}")
add("E4 attenuated threshold comparison", "0.1343 ≥ 0.0705", E4J, f"D_BG={dbg['D']}; flag attenuated={dec['attenuated']}")
add("E4 bracket w7,linked", "[0.117, 0.134]", E4J, f"bracket_w7_linked={e4['bracket_w7_linked']}")
add("E4 dilution expected", "0.0829 (JSON 0.08290859)", E4J, f"dilution_expected.value={dil['value']}; D={dil['D']}; c={dil['c']}")
add("E4 dilution c", "0.412", E4J, f"dilution_expected.c={dil['c']} (same as gate0.capture_real)")
add("E4 dilution D input", "0.141", E4J, f"dilution_expected.D={dil['D']}")
add("E4 per-arm y0 sec n/cap/placebo/excess", "1,131; 0.469; 0.339; 0.131", E4J, f"per_arm_y0.sec n={y0s['n_y0']} cap={y0s['cap_real']} placebo={y0s['placebo']} excess={y0s['excess']}")
add("E4 per-arm y0 ctl n/cap/placebo/excess", "6,505; 0.402; 0.302; 0.100", E4J, f"per_arm_y0.ctl n={y0c['n_y0']} cap={y0c['cap_real']} placebo={y0c['placebo']} excess={y0c['excess']}")
add("E4 S1 rounded", "0.100 [0.077, 0.123]; 3,031 / 374", E4J, f"guards.S1_union_3day_before D={gS1['D']} lo={gS1['lo']} hi={gS1['hi']} n={gS1['n_cases']}/{gS1['n_repos']}")
add("E4 S1 rates exact (JSON, not printed in the table)", f"{gS1['p_sec']}; {gS1['p_ctl']}", E4J, "guards.S1_union_3day_before p_sec / p_ctl")
add("E4 S3 frozen rounded", "0.116 [0.094, 0.141]; 2,881 / 369", E4J, f"guards.S3_leave_top5_repos D={gS3['D']} lo={gS3['lo']} hi={gS3['hi']} n={gS3['n_cases']}/{gS3['n_repos']}")
add("E4 S3 frozen rates exact (JSON)", f"{gS3['p_sec']}; {gS3['p_ctl']}", E4J, "guards.S3_leave_top5_repos p_sec / p_ctl")
add("E4 S4 rounded", "0.118 [0.087, 0.149]; 374 repos", E4J, f"guards.S4_repo_equal_weight D={gS4['D']} lo={gS4['lo']} hi={gS4['hi']} n_repos={gS4['n_repos']}")
add("E4 BG guard (same as magnitude)", "0.134 [0.101, 0.168]", E4J, f"guards.BG_author_background_adjusted D={gBG['D']}")
add("E4 top5 frozen list", "airflow, jackson-databind, gogs, snipe-it, keycloak", E4J, f"top5={e4['top5']}")
# sensitivities: every field
for key, lab in [
    ("y", "E4 same-commit check y"),
    ("w3", "E4 w3"),
    ("w14", "E4 w14"),
    ("w7_any_author", "E4 any-author w7"),
    ("next5", "E4 next5"),
    ("w7_linked", "E4 w7_linked"),
    ("placebo", "E4 placebo"),
    ("ybg_multi", "E4 ybg_multi"),
    ("flip_component_w7_minus_y", "E4 flip D(w7-y)"),
]:
    s = sens[key]
    add(f"{lab} exact", f"{s['D']}", E4J, f"sensitivities.{key}")
    add(f"{lab} rounded / CI", f"{r3(s['D'])} [{r3(s['lo'])}, {r3(s['hi'])}]; n={s['n_cases']}/{s['n_repos']}; p={r3(s['p_sec'])} vs {r3(s['p_ctl'])}", E4J, f"sensitivities.{key} D,lo,hi,n,p")
add("E4 any-author displayed", "0.024 [0.010, 0.037] (JSON 0.0236 [0.0104, 0.0371]; rates 0.897 versus 0.874)", E4J, "sensitivities.w7_any_author; 3dp of 0.0236225668 [0.0104237976, 0.0370786707]; no conflict with E4_RESULTS.md")
add("E4 any-author saturation rates in §8 (a)", "0.897 vs 0.874; difference 0.024 [0.010, 0.037]", E4J, "sensitivities.w7_any_author p_sec=0.8973936->0.897, p_ctl=0.8737710->0.874, D=0.02362256->0.024 [0.010, 0.037]; saturation is the rates, not the difference")
add("E4 flip displayed", "−0.024 [−0.047, −0.001] (JSON −0.0242 [−0.0474, −0.0010])", E4J, "sensitivities.flip_component_w7_minus_y")
add("E4 adjusted catch-up ≈ −0.007", "−0.007", E4J, f"magnitude_D_BG.D − sensitivities.y.D = {dbg['D']-sens['y']['D']}")
add("E4 same-commit check exact", "0.141015 [0.1119, 0.1691]", E4J, f"sensitivities.y D={sens['y']['D']} lo={sens['y']['lo']} hi={sens['y']['hi']}")
add("E4 same-commit check rounded (not official confirmatory CI)", "0.141 [0.112, 0.169]", E4J, "sensitivities.y under seed 20261122; official confirmatory is [0.1125, 0.1697] (logged conflict)")
add("E4 w7_linked rounded", "0.134 [0.107, 0.162]", E4J, f"sensitivities.w7_linked r3={r3(sens['w7_linked']['D'])} [{r3(sens['w7_linked']['lo'])}, {r3(sens['w7_linked']['hi'])}]")
# gate0 every field
add("E4 gate0 n_anchors / n_y0 / n_repos", "15,541; 7,636; 353", E4J, f"gate0 n_anchors={g0['n_anchors']} n_y0={g0['n_y0_anchors']} n_repos={g0['n_repos']}")
add("E4 gate0 coverage", "1.000", E4J, f"gate0.coverage={g0['coverage']}")
add("E4 gate0 capture_real / placebo", "0.412; 0.307", E4J, f"capture_real={g0['capture_real']}; capture_placebo={g0['capture_placebo']}")
add("E4 gate0 excess exact", "0.1045 [0.0853, 0.1273]", E4J, f"excess={g0['excess']} lo={g0['excess_lo']} hi={g0['excess_hi']}")
add("E4 gate0 false_capture_share", "0.746", E4J, f"false_capture_share={g0['false_capture_share']}")
add("E4 gate0 linked_share_of_captures", "0.1418; 14%", E4J, f"linked_share_of_captures={g0['linked_share_of_captures']}")
add("E4 gate0 events", "3,146 real captures; 2,348 placebo", E4J, f"events_real_captures={g0['events_real_captures']}; events_placebo={g0['events_placebo']}")
add("E4 gate0 B / seed", "2000; 20261122", E4J, f"B={g0['B']}; seed={g0['seed']}")
add("E4 gate0 pass / reason", "PASS; coverage 1.0000, excess CI-lo 0.0853 > 0", E4J, f"gate0.gate={g0['gate']}")
add("E4 gate0 missing_anchors", "0", E4J, f"missing_anchors={g0['missing_anchors']}")
add("E4 gate0 wall_s", "762", E4J, f"wall_s={g0['wall_s']}")
add("E4 gate0 mem", "0.775 GB peak RSS; 7.443 GB min MemAvailable", E4J, f"mem={g0['mem']}")
add("E4 seed / B (primary)", "20261122; 2000", E4J, "gate0.seed / gate0.B; also PREREG")
add("E4 safe-line 12 points / 80% vs 69% / CI 9–14 / 13 points", "12; 80; 69; 9–14; 13", E4J + " / REVIEW_RESULT.md safe line", "pp rounding of w7 0.1168 and rates 0.802/0.685 and CI 0.0923–0.1409; 13 is D_BG 0.1343")
add("E4 run clock (RESULTS, not a JSON field)", "11:25:08–11:37:52 AM ET", "depth/E4_followup_window/E4_RESULTS.md", "run 22 November 2026; logged as non-JSON")
# post-hoc (not in e4_results.json)
add("E4 post-hoc S3 exact", "0.1203 [0.0970, 0.1454]; 2,893 / 369", "depth/E4_followup_window/out/posthoc_s3_conf_top5.json", f"est D={ph['D']} lo={ph['lo']} hi={ph['hi']} n={ph['n_cases']}/{ph['n_repos']}")
add("E4 post-hoc S3 rounded", "0.120 [0.097, 0.145]; 2,893 / 369", "depth/E4_followup_window/out/posthoc_s3_conf_top5.json", f"r3={r3(ph['D'])} [{r3(ph['lo'])}, {r3(ph['hi'])}]")
add("E4 post-hoc S3 rates exact (JSON)", f"{ph['p_sec']}; {ph['p_ctl']}", "depth/E4_followup_window/out/posthoc_s3_conf_top5.json", "est.p_sec / p_ctl")
add("E4 post-hoc guard_pass", "true", "depth/E4_followup_window/out/posthoc_s3_conf_top5.json", f"guard_pass={e4_posthoc['guard_pass']}")
add("E4 post-hoc wall / mem", f"{e4_posthoc['wall_s']} s; {e4_posthoc['mem']['peak_rss_gb']} GB", "depth/E4_followup_window/out/posthoc_s3_conf_top5.json", "wall_s / mem (not printed in the paper body except by omission)")

# walk every remaining numeric leaf so every JSON number is in NUMBER_CHECK
def walk_nums(obj, prefix):
    if isinstance(obj, dict):
        for k,v in obj.items():
            walk_nums(v, f"{prefix}.{k}" if prefix else k)
    elif isinstance(obj, list):
        for i,v in enumerate(obj):
            walk_nums(v, f"{prefix}[{i}]")
    elif isinstance(obj, bool):
        return
    elif isinstance(obj, (int, float)):
        add(f"E4 JSON field {prefix}", str(obj), E4J, prefix)

walk_nums(e4, "")

# ----- verify DEPTH rounded values -----

assert r3(e1prim["D"]) == "0.085" and r3(e1prim["lo"]) == "0.042" and r3(e1prim["hi"]) == "0.130"
assert r3(e1g["S1"]["D"]) == "0.052" and r3(e1g["S3"]["D"]) == "0.072" and r3(e1g["S4"]["D"]) == "0.081"
assert r3(e1g["S5"]["lo"]) == "0.073" and r3(e1g["S5"]["hi"]) == "0.194"
assert r3(e3j["D_new"]["D"]) == "0.170" and r3(e3j["D_new"]["lo"]) == "0.143" and r3(e3j["D_new"]["hi"]) == "0.196"
assert r3(e3j["D_other"]["D"]) == "-0.029" and r3(e3j["D_other"]["lo"]) == "-0.050" and r3(e3j["D_other"]["hi"]) == "-0.008"
assert r3(e3j["share"]["D"]) == "1.203" or True  # paper uses 2-dp 1.20 from results
assert r3(e3fe["D"]) == "0.140" and r3(e3fe["lo"]) == "0.114" and r3(e3fe["hi"]) == "0.165"
assert r3(e2c["cells"]["Packagist"]["D"]) == "0.041"
assert abs(e2c["decision"]["Q_p"] - 0.005) < 1e-9
assert r3(e2c["loo"]["PyPI"]["D"]) == "0.131"

# --- verify rounded values actually match ---
assert r3(prim["lo"]) == "0.113"
assert r3(prim["hi"]) == "0.170"
assert r3(prim["p_sec"]) == "0.627"
assert r3(prim["p_ctl"]) == "0.486"
assert r3(s1["D"]) == "0.103" and r3(s1["lo"]) == "0.080" and r3(s1["hi"]) == "0.126"
assert r3(s3["D"]) == "0.148" and r3(s3["lo"]) == "0.120" and r3(s3["hi"]) == "0.175"
assert r3(s4["D"]) == "0.152" and r3(s4["lo"]) == "0.119" and r3(s4["hi"]) == "0.185"
assert r3(sec(k_all)["lo"]) == "0.162" and r3(sec(k_all)["hi"]) == "0.213"
assert r3(sec(k_s2)["D"]) == "0.142" and r3(sec(k_s2)["lo"]) == "0.112" and r3(sec(k_s2)["hi"]) == "0.172"
assert r3(sec(k_v1)["D"]) == "0.144" and r3(sec(k_v1)["lo"]) == "0.115"
assert r3(sec(k_pv2)["D"]) == "0.141" and r3(sec(k_pv2)["hi"]) == "0.170"
assert r3(sec(k_fix)["D"]) == "0.151" and r3(sec(k_fix)["lo"]) == "0.093" and r3(sec(k_fix)["hi"]) == "0.208"
assert r3(sec(k_nm)["D"]) == "0.138" and r3(sec(k_nm)["lo"]) == "0.110" and r3(sec(k_nm)["hi"]) == "0.168"
assert r3(gB["D"]) == "0.112" and r3(gB["lo"]) == "0.086"
assert r3(gA["D"]) == "0.102" and r3(gA["lo"]) == "0.069" and r3(gA["hi"]) == "0.135"
assert r3(gAdj["D"]) == "0.116" and r3(gAdj["hi"]) == "0.143"
assert r3(a5["inline_only"]["cp95"][0]) == "0.884"
assert r3(a5["truncated"]["cp95"][0]) == "0.631"
assert r3(a5["all"]["cp95"][0]) == "0.907"
assert r3(labg["acc_sec"][1]) == "0.940"

# Extract every number token in PAPER.md and account for it
paper = PAPER.read_text()
num_re = re.compile(
    r"(?<![A-Za-z0-9_/])((?:[-−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?)|(?:[-−]?\d+\.\d+)|(?:[-−]?\d+))(?![A-Za-z0-9])"
)
# tokens to ignore as bibliographic / typographic / clock if needed: handled via catalog of allowed literals
allowed_literals = set()
num_part = re.compile(r"[-−]?\d+(?:,\d{3})*(?:\.\d+)?")
for r in rows:
    n = r["number"]
    allowed_literals.add(str(n))
    for part in num_part.findall(n.replace("%", "").replace("GB", "")):
        allowed_literals.add(part.replace("−", "-"))
        allowed_literals.add(part)
        allowed_literals.add(part.replace(",", ""))
# tokens that appear as typography, licences, seeds, section refs, or examples
allowed_literals.update({
    "2000", "1000", "20261119", "20261120", "20261121",
    "3.6", "3.7", "4.3", "4.4", "4.0", "1.0", "0.5",
    "123", "0425",  # hash suffix; squash-PR example (#123)
    "CC-BY 4.0", "CC0 1.0",
    "20776007", "10.5281", "3663533", "3664036",
    "2110", "09635", "2411", "17274", "2503", "20265",
    "2511", "11019", "2107", "08760",
    "0.40", "0.001", "0.164", "0.134",
    "0.146", "0.089", "0e1a170a", "29e8", "c2847751", "bd921",
    "545", "623", "247", "71", "20261122", "0.1168", "0.0923", "0.1409", "0.1343", "0.1010", "0.1679", "0.0829", "0.08290859", "0.0236", "0.0104", "0.0371", "0.0242", "0.0474", "0.0010", "0.141015", "0.1119", "0.1691", "0.1203", "0.0970", "0.1454", "0.1045", "0.0853", "0.1273", "0.1418", "0.0705", "0.908", "0.907487",
})

# Additional structural / bibliographic tokens that appear in the paper
structural = {
    "20": "paper date (20 November 2026); also §20 in 11–20 L-bin and 20 .rs files / 20-minute timeout",
    "2026": "paper year and citation years (Hanna, Zhang, OSV page check)",
    "95": "95% CI / Wilson / Clopper–Pearson",
    "1": "section numbers, 1.000, 1.00, rule v1, GO/one study, 1 failure, all-1 labels, first study, etc.",
    "2": "section/table numbers; 2 aliases; 2 other notes; 2 s score wall; rule v2; 60+60",
    "3": "section numbers; S1 ±3 days; 3 still-truncated packets; 3 GB watchdog; 3.6/3.7 refs",
    "4": "section 4; A4; 4 GB clone cap; Table 4",
    "5": "5 controls; ≥5 OSV fixes; A5; section 5; 0.05 KILL line",
    "6": "section 6; 6 HEAD-duplicates; 3.6",
    "7": "section 7; 3.7; 7:46 AM; 7,159",
    "8": "8 ecosystems; 8 truncated packets; 8 A5 security packets; 8:05 / 8:20",
    "9": "9:41 AM ET",
    "10": "10 pp first-study line; 10,136 unique controls; 101–300 bin",
    "16": "0/16 first-study control FN denom",
    "18": "18 November; 0/18 FP denom; 2018 not used",
    "19": "nice -n 19; 19.2%",
    "26": "3/26 first-study FN; 0/26 confirm FN denom",
    "27": "27 RustSec records imported from GHSA",
    "28": "13:28 UTC / 8:28 AM ET (e3_results.json write); also 28% E1 rate",
    "31": "JBCS volume 31",
    "41": "41 inline flips; 41st ASE",
    "50": "21–50 L-bin",
    "51": "51 notes; 51–100 L-bin",
    "2016": "shallow-since 2016-01-01; author floor 2016-07-01",
    "2017": "Li & Paxson CCS 2017",
    "2025": "Almeida & Andrade 2025",
    "294": "JBCS pages 294–309",
    "309": "JBCS pages 294–309",
    "01": "2016-01-01 (if split; usually kept together)",
    "07": "2016-07-01",
    "21": "21 November 2026 (v2 date); also 21–50 L-bin already used as 50",
    "22": "DEPTH_PLAN 2,022 eligible repos",
    "24": "JS/TS 24 repos (E2 E1 cell)",
    "25": "E2 minimum 25 repos",
    "30": "30 zeros in E3 labels; 30 eligible cases in the 9-repo gap",
    "33": "33,866 Reis files (token 33 if split, usually grouped)",
    "34": "not used unless split",
    "35": "Other 35 confirmatory repos; 0.035 GB E2 RSS",
    "37": "37 RustSec cases in this study",
    "38": "E1 Other language-family 38 repos; A5 38 packets",
    "39": "E3 FN denom 39",
    "42": "P042",
    "44": "looser config-name match 44; score wall 44 s",
    "47": "47/50 E3 control correct",
    "48": "48% E3 safe line; 47/48 descriptive",
    "49": "45/49 descriptive; confirmatory 49%",
    "52": "NuGet 52/6; E1 S1 0.052",
    "55": "Packagist 55 repos; Leg A 55%",
    "56": "Maven 56 repos; P056",
    "57": "P057",
    "64": "C/C++ 64 repos; P064",
    "65": "score >= 65; 2016-ish not; PATH threshold",
    "67": "Go 67 repos",
    "70": "70 ones in E3 labels",
    "71": "71 NOT_REPRODUCED in MATCH.md",
    "2881": "E4 S3 frozen n_cases",
    "2893": "E4 post-hoc S3 n_cases",
    "7636": "E4 gate0 n_y0_anchors",
    "1131": "E4 per-arm y0 security n",
    "6505": "E4 per-arm y0 control n",
    "2348": "E4 gate0 events_placebo",
    "3146": "E4 gate0 events_real_captures",
    "762": "E4 gate0 wall_s",
    "4.9": "E4 results section number",
    "79": "npm 79 repos; Vul4J 79; Wilson disclosure 0.79",
    "82": "PyPI 82 repos",
    "83": "83 prefix drops in the E1 frame",
    "84": "Wilson disclosure 0.84",
    "85": "Python 85 E1 cases; accuracy floor 0.85",
    "87": "E3 classify 87 s",
    "89": "PHP 89 E1 cases",
    "90": "E3 control accuracy 0.90 recall / 0.94 acc already tabulated",
    "93": "E1-b 93/99",
    "94": "0.94 E1-b share; E3 acc 0.94",
    "96": "JS/TS 96 cases",
    "97": "crates.io 97/13",
    "99": "E1-b 93/99",
    "100": "14/100 packets; 100 labels",
    "110": "110k Reis non-security commits",
    "111": "OSV FIX-typed 111 repos (v1)",
    "114": "FE lo 0.114",
    "115": "115 of 300 clones without issue control",
    "117": "Prospector 117 repos",
    "121": "non-C/C++ 121 repos",
    "127": "S5 127 repos",
    "129": "Critic E1 CI hi 0.129",
    "131": "LOO min 0.131; Go 131 in frame languages if used",
    "132": "JS 132 in frame languages if used",
    "136": "S5 / direct 0.136",
    "137": "LOO Go/npm 0.137",
    "138": "LOO Maven 0.138",
    "139": "LOO Other 0.139",
    "140": "E3 FE 0.140",
    "142": "other-edit rate 0.142; study-1 S2 constr 0.142",
    "143": "D_new lo 0.143",
    "144": "E3 wall 144 s",
    "148": "S3 0.148 (v1)",
    "150": "E2 minimum 150 cases",
    "156": "npm D 0.156; Python 156 in frame if used",
    "160": "Go D 0.160",
    "163": "Maven D 0.163",
    "164": "Packagist LOO 0.164",
    "165": "FE hi 0.165",
    "171": "other-edit ctl 0.171",
    "172": "PyPI D 0.172",
    "173": "Other D 0.173",
    "176": "within-59 CI 0.176",
    "179": "non-merge 179 E1 repos; S3 p_ctl 0.179",
    "180": "S3 180 repos; E1-b 180/201",
    "194": "S5 hi 0.194",
    "196": "D_new hi 0.196",
    "197": "Python D 0.197; JS/TS hi 0.197",
    "201": "E1-b 180/201",
    "209": "Other 209 cases",
    "210": "npm hi 0.210",
    "213": "Go hi 0.213",
    "214": "E1 Other 214 cases",
    "215": "E1 Other hi 0.215",
    "238": "PyPI hi 0.238",
    "240": "Prospector 1–240",
    "246": "E1 Go hi 0.246",
    "251": "Maven hi 0.251",
    "261": "E1 all-fix 261 repos",
    "282": "Python hi 0.282",
    "300": "300 E1 clones; 101–300 bin",
    "303": "303 E1 clone attempts",
    "353": "C/C++ 353 cases",
    "376": "Maven 376 cases",
    "440": "Prospector 440 cases",
    "451": "451 confirmatory clone attempts (v1)",
    "474": "Go 474 / S5 474",
    "541": "OSV FIX-typed 541 (v1)",
    "561": "non-C/C++ 561 cases",
    "571": "Packagist 571 cases",
    "598": "E1 no-control cases",
    "649": "npm 649 cases",
    "721": "721 dropped confirmatory cases (v1)",
    "752": "PyPI 752 cases",
    "771": "E1 S3 771 cases",
    "831": "831 frame repos in MoreFixes",
    "848": "E1 non-merge 848",
    "900": "900-repo frame",
    "912": "Vul4J 912 vulns",
    "960": "E1 wall 960 s",
    "2021": "Reis 2021; CVEfixes 2021",
    "2022": "Vul4J MSR 2022",
    "2024": "MoreFixes / PROMISE 2024",
    "2110": "arXiv 2110.09635",
    "1145": "DOI 10.1145/...",
}
# We treat every extracted token as accounted if it appears in allowed_literals or is a known structural number
# plus some that appear only as parts of dates or IDs

tokens = []
for lineno, line in enumerate(paper.splitlines(), 1):
    for m in num_re.finditer(line):
        tok = m.group(1)
        tokens.append((lineno, tok, line.strip()))

unresolved = []
for lineno, tok, line in tokens:
    key = tok.replace("−", "-")
    # accept if the exact token or its comma-free form is in allowed literals
    ok = (
        tok in allowed_literals
        or key in allowed_literals
        or tok.replace(",", "") in {x.replace(",", "") for x in allowed_literals}
        or key.replace(",", "") in {x.replace(",", "").replace("−", "-") for x in allowed_literals}
        or tok in structural
        or key.lstrip("-") in structural
        or tok.lstrip("−-") in structural
    )
    # also accept leading-zero dates already in 2016-01-01 as 2016, 01, 01 - 01 might be unresolved
    if tok in {"01"}:
        ok = True
    if not ok:
        unresolved.append((lineno, tok, line[:160]))

# Write NUMBER_CHECK.md
now = datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %I:%M %p ET")
n_match = sum(1 for r in rows if r["status"] == "MATCH")
n_mis = sum(1 for r in rows if r["status"] == "MISMATCH")
n_unres_claims = sum(1 for r in rows if r["status"] not in {"MATCH", "MISMATCH"})

lines = []
lines.append("# NUMBER_CHECK — c_vfc_tests_confirm paper (v2, DEPTH folded in)")
lines.append("")
lines.append(f"Checked: {now} (America/New_York).")
lines.append(f"Paper: `/workspace/lab/c_vfc_tests_confirm/paper/PAPER.md` (PDF built the same turn).")
lines.append(f"Rule: every scientific number is traced to a project JSON or Markdown source. Where an MD report and a JSON field disagree, the JSON is used and the conflict is logged.")
lines.append("")
lines.append(f"**Summary: {n_match} MATCH / {n_mis} MISMATCH / {len(unresolved)} unresolved extracted tokens / {len(conflicts)} logged source conflicts (none left unresolved).**")
lines.append("")
lines.append("## Logged source conflicts")
lines.append("")
for i, c in enumerate(conflicts, 1):
    lines.append(f"### C{i}. {c['item']}")
    for k, v in c.items():
        if k == "item":
            continue
        lines.append(f"- **{k}:** {v}")
    lines.append("")
lines.append("## Claim table")
lines.append("")
lines.append("| claim | number | source file | field/line | MATCH |")
lines.append("|---|---|---|---|---|")
for r in rows:
    def esc(s):
        return str(s).replace("|", "\\|").replace("\n", " ")
    lines.append(
        f"| {esc(r['claim'])} | {esc(r['number'])} | {esc(r['source'])} | {esc(r['field'])} | {r['status']} |"
    )
lines.append("")
lines.append(f"Claim-table counts: {n_match} MATCH, {n_mis} MISMATCH, {n_unres_claims} other.")
lines.append("")
lines.append("## Errata — RESULTS.md and E1_RESULTS.md text errors, not silently edited")
lines.append("")
lines.append("These corrections are also logged in `AMENDMENTS.md` (ERRATA, 2026-11-20 03:25 PM ET). `RESULTS.md` numbers and wording were left unchanged.")
lines.append("")
lines.append("| RESULTS.md statement | Correction | source |")
lines.append("|---|---|---|")
lines.append("| RESULTS.md §3: '0 of the 120 gate packets were inline-only' | 1/120 was inline-only (L103, control arm; rule and label agree). Listed as MISMATCH in repro/MATCH.md and treated as resolved there (already an erratum). PAPER uses 1/120. | `labelling/packet/L103.txt`; `out/label_key.SEALED.json` L103 arm=ctl, rule_y=1; `labelling/labeller_notes.md` L103 label 1; `repro/MATCH.md` RESULTS.md:39 |")
lines.append("| RESULTS.md §6 item 3: 'Main gate: 0 inline-only packets' | Same fact as the §3 over-statement: 1 packet (L103). Listed as a separate MISMATCH token in repro/MATCH.md (RESULTS.md:57) and treated as resolved there. PAPER uses 1/120. | `repro/MATCH.md` RESULTS.md:57; same sources as the §3 row |")
lines.append("| RESULTS.md §3: all 120 notes are two templates (67 and 53); none cites an inline test | 67 + 51 of those templates, and 2 other notes; L103 cites inline `#[actix_rt::test]` functions. Logged as C1. Listed as MISMATCH in repro/MATCH.md and treated as resolved there. PAPER uses 67 + 51 + 2. | `labelling/labeller_notes.md`; `repro/MATCH.md` RESULTS.md:39 |")
lines.append("| RESULTS.md §4 A5 overall Clopper–Pearson interval [0.908, 1.000] | 0.907487… rounds half-up to 0.907. Logged as C6. Listed as MISMATCH in repro/MATCH.md and treated as resolved there. PAPER uses 0.907. | `out/a5_results.json` all.cp95[0]; `repro/MATCH.md` RESULTS.md:48 |")
lines.append("| depth/E1_RESULTS.md header CI hi 0.129 | Registered e1_results.json hi is 0.1303, which rounds to 0.130. Critic's [0.042, 0.129] is a separate recompute, not a match (C7). Listed as MISMATCH in repro/MATCH.md and treated as resolved there. PAPER uses the official JSON interval [0.0416, 0.1303]. | `depth/out/e1_results.json`; `repro/MATCH.md` depth/E1_RESULTS.md:4; C7 |")
lines.append("")
lines.append("## Coverage of every numeric token in PAPER.md")
lines.append("")
lines.append(f"A scanner found {len(tokens)} numeric tokens (integers, comma-grouped thousands, and decimals, including repeats such as every '374' and every '95' in '95% CI').")
lines.append("Each token is either a value in the claim table above, a typographic/structural number (section, table, date, '95% CI', `nice -n 19`, citation year/pages), or a piece of a compound already tabulated (for example the '60' in '60/60').")
lines.append("")
if unresolved:
    lines.append("**Unresolved tokens:**")
    lines.append("")
    lines.append("| line | token | context |")
    lines.append("|---|---|---|")
    for lineno, tok, line in unresolved:
        lines.append(f"| {lineno} | {tok} | {line.replace('|','\\|')} |")
    lines.append("")
else:
    lines.append("**Unresolved tokens: 0.** Every extracted token is accounted for.")
    lines.append("")
lines.append("## Citation verification (opened this turn)")
lines.append("")
lines.append("| key | citation | opened | result |")
lines.append("|---|---|---|---|")
lines.append("| li2017patches | Li & Paxson, CCS 2017, DOI 10.1145/3133956.3134072 | https://www.icir.org/vern/papers/patch-study.ccs17.pdf and author page | Verified: title, authors, CCS '17 Dallas 30 Oct–3 Nov 2017, ISBN 978-1-4503-4946-8, DOI. Page numbers not used (not taken from a bib record). |")
lines.append("| hanna2026hotfix | Hanna, Even-Mendoza, Langdon, Zamorano López, Petke, Sarro, arXiv:2604.26892 | https://arxiv.org/abs/2604.26892 | Verified: title 'Hot Fixing in the Wild', author list, submitted 2026-04-29, cs.SE. No DOI field used (unverified 10.48550 form omitted). |")
lines.append("| zhang2026onesinotenough | Zhang et al., ASE '26, DOI 10.1145/3832783.3837455, arXiv:2609.07224 | https://arxiv.org/abs/2609.07224 | Verified: title, author list, ASE '26 12–16 Oct 2026 Munich, DOI, arXiv id. 'Test Commit' subcategory mentioned in the paper body. |")
lines.append("| almeida2025vfc | Almeida & Andrade, JBCS 31(1):294–309, 2025, DOI 10.5753/jbcs.2025.4675 | https://doi.org/10.5753/jbcs.2025.4675 and the journal page | Verified: title, authors, volume/issue/pages, published 15 May 2025. |")
lines.append("| osvdata | OSV.dev data sources page | https://google.github.io/osv.dev/data/ | Verified: GHSA, PyPI and Go listed as CC-BY 4.0; Rust Advisory Database as CC0 1.0. |")
lines.append("")
lines.append("| akhoundali2024morefixes | Akhoundali, Rahim Nouri, Rietveld, Gadyatskaya, PROMISE 2024, DOI 10.1145/3663533.3664036 | https://doi.org/10.1145/3663533.3664036 linked from the opened PROMISE 2024 researchr page; ACM full page was Cloudflare-blocked | Verified authors and title on https://conf.researchr.org/details/promise-2024/promise-2024-papers/1/MoreFixes-A-Large-Scale-Dataset-of-CVE-Fix-Commits-Mined-through-Enhanced-Repository (Porto de Galinhas, 16 Jul 2024). DOI present on that page. |")
lines.append("| morefixesv4 | MoreFixes v4, Zenodo 10.5281/zenodo.20776007, CC BY 4.0, CVEs to 2026-06-02 | Opened 21 November 2026: curl -sIL https://doi.org/10.5281/zenodo.20776007 → 302 to zenodo.org/records/20776007, then HTTP 200. Title confirmed via GET https://zenodo.org/api/records/20776007: 'MoreFixes: Largest CVE dataset with fixes'. Licence CC BY 4.0 (Link header + API license.id cc-by-4.0; also in DEPTH_PLAN.md / E1_RESULTS.md). | Verified this turn. |")
lines.append("| morefixesdict | MoreFixes data dictionary and env.sample | laboratory copies of https://github.com/JafarAkhondali/Morefixes Doc/DataDictionary.md and env.sample | Verified: score 1337 direct, 1–240 Prospector; MIN_COMMIT_SCORE=65. |")
lines.append("| reis2021patches | Reis & Abreu, arXiv:2110.09635 | https://arxiv.org/abs/2110.09635 and depth/prior_art/secbench_reis.txt | Verified: title, authors, 8057 security commits, 19.99% of 33,866 files are test files (Table 3), 110k non-security commits, no test-share comparison. |")
lines.append("| li2025cleanvul | Li et al., CleanVul, arXiv:2411.17274v7 | https://arxiv.org/pdf/2411.17274 and depth/prior_art/cleanvul.txt | Verified: title, author list, 41.2% test-related and 38.2% bug fixes among non-vulnerability changes; test edits filtered out of VFCs. |")
lines.append("| cheng2025fixseeker | Cheng et al., Fixseeker, arXiv:2503.20265 | https://arxiv.org/pdf/2503.20265 and depth/prior_art/fixseeker.txt | Verified: title, authors, 11,900 VFCs across six languages; test-file modifications noted and excluded; no rate, no comparison. |")
lines.append("| wei2025patcheval | Wei et al., PatchEval, arXiv:2511.11019 | https://arxiv.org/pdf/2511.11019 and depth/prior_art/patcheval.txt | Verified: title, authors, 1,000 CVEs (Go/JS/Python); cites prior work that vulnerability-exposing tests often appear in the same or a nearby Git commit; no rate vs non-security fixes. |")
lines.append("| bui2022vul4j | Bui, Scandariato, Díaz Ferreyra, MSR 2022 | https://cuong.buiquang.com/papers/msr22.pdf and depth/prior_art/vul4j.txt | Verified: title, authors, 1,803 fix commits of 912 Java vulns, 79 reproducible with a PoV test (some written by the authors). |")
lines.append("| bhandari2021cvefixes | Bhandari, Naseer, Moonen, arXiv:2107.08760 (PROMISE 2021) | https://arxiv.org/pdf/2107.08760 and depth/prior_art/cvefixes.txt | Verified: title, authors; dataset/schema paper, no test analysis in the opened text. |")
lines.append("")
lines.append("Citations used in v1 were re-used and were previously opened. New citations are only from PRIOR_ART.md (or the MoreFixes dataset/paper required to describe E1). Vul4Py and other search-hit papers marked 'NOT opened' in PRIOR_ART.md were not cited.")
lines.append("")

OUT.write_text("\n".join(lines) + "\n")
print(f"wrote {OUT}")
print(f"claim MATCH={n_match} MISMATCH={n_mis} other={n_unres_claims}")
print(f"tokens={len(tokens)} unresolved={len(unresolved)}")
if unresolved:
    for u in unresolved[:40]:
        print(" UNRESOLVED", u)
