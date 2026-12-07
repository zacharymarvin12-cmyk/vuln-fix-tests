# vfc DEPTH — E1 RESULTS (external replication on MoreFixes v4). INTERNAL ONLY.
**Critic ACCEPT (GO), Fri Nov 20 2026 9:00 PM ET (REVIEW_RESULT_E1.md), wording fixes W1–W4 applied.** Ratings: sign replicates
externally HIGH; size ≈ 9 points, smaller than the confirmatory 14, MEDIUM; "not attenuated below half" (D ≥ 0.0705) LOW;
"carried by directly referenced fixes" LOW (exploratory). Critic recomputed primary 0.0854 [0.042, 0.129], 914 / 185.
Run: Fri Nov 20 2026, chain 8:32:29 → 8:48:29 PM ET (wall 960 s; first clone attempt 8:21–8:22 PM ET crashed, AMENDMENTS A2).
Frozen: DEPTH_PLAN.sha256 (all OK at run; e1.gate() passed every phase); reporting amendments A1 (E1-a/b/c), operational A2.
Data: MoreFixes v4, Zenodo 10.5281/zenodo.20776007, CC BY 4.0 (attribution required in any write-up).

## Call: **GO** (decide_depth.e1_decide: "D 0.0854 [0.0416, 0.1303] >= 0.0705, CI-lo > 0, guards pass")
E1-a outcome type: **GO** (not a KILL; KILL-null / KILL-attenuated not applicable).
Safe line (E1-a; Critic W1, verbatim): "In 185 open-source repos outside the original study's sample that also had issue- or PR-referencing fix commits, CVE-fix commits listed in MoreFixes changed test files in the same commit about 9 points more often than comparable fix commits in the same repos (28% vs 20%; 95% CI 4–13 points), smaller than the original 14 points. This describes commit practice, not test quality or cause."

## Primary (issue-linked controls, rule v2, repo-cluster bootstrap B=2000 seed 20261119)
| | D | 95% CI | n cases / repos | P(test|sec) | P(test|ctl) |
|---|---|---|---|---|---|
| **Primary** | **0.0854** | **[0.0416, 0.1303]** | 914 / 185 | 0.283 | 0.198 |

**Coverage (W4):** 914 of 1,512 eligible cases (60%) and 185 of 300 cloned repos had an issue-linked control (selection toward
GitHub-flow repos). Base rates (28% / 20%) are far below the confirmatory sample's (63% / 49%).

| S1 same-author ±3 d | 0.0523 | [0.0103, 0.0943] | 914 / 185 | 0.452 | 0.400 |
| S3 drop top-5 repos | 0.0717 | [0.0351, 0.1070] | 771 / 180 | 0.250 | 0.179 |
| S4 repo-equal weight | 0.0813 | [0.0382, 0.1260] | — / 185 | | |
| S5 direct-reference (score 1337) | 0.1360 | [0.0729, 0.1942] | 474 / 127 | 0.378 | 0.242 |
All guards pass (point ≥ 0.015, CI-lo > 0). E1-c: S5 n = 474 cases / 127 repos (51.9% of primary cases), SE 0.0309.
Kill line 0.0705: the point clears it by 0.015; the CI spans the 0.0705 line; the GO rests on the registered point rule (W2). **The confirmatory 0.141 lies outside the E1 CI**
→ the sign replicates externally, the size is smaller in this population. Realized SE 0.0226 (screen at keep 0.40: 0.0207).

## Descriptives (never enter the call)
- All-fix controls: 0.0663 [0.0378, 0.0963] (1,512 cases / 261 repos). v1 path rule: 0.0790 [0.0372, 0.1232]. Path v2 without
  inline: 0.0858 [0.0420, 0.1307]. Non-merge cases: 0.0746 [0.0305, 0.1186].
- **Case source (W3):** Exploratory, not registered: the gap was larger for directly referenced fixes (0.136) than Prospector-mined
  ones (0.031, CI −0.015 to 0.082). Within the 59 repos with both types it was 0.087 vs 0.037 (difference not tested).
  Mis-attributed Prospector commits would dilute D, but this was not checked. (Direct 0.1360 [0.0729, 0.1942], 474 / 127;
  Prospector 0.0309 [−0.0152, 0.0820], 440 / 117.)
- C/C++ repos 0.0803 [0.0214, 0.1416] (353 / 64; rates 0.179 vs 0.098) vs other 0.0886 [0.0259, 0.1489] (561 / 121; 0.349 vs 0.261).
- E1-b (outcome-blind HEAD tree, rule v2 finds ≥ 1 test path): C/C++ 93/99 repos (0.94), other 180/201 (0.90); 0 ls-tree
  failures. No sign of repo-level under-detection in C/C++ (file-level conventions inside those trees are not assessed).
- Cases: 1,512 extracted; 598 had no issue-linked control (dropped from primary). Top-5 repos: discourse/discourse,
  python/cpython, openexr/openexr, assimp/assimp, exiv2/exiv2.

## Run facts
- Clones: 303 attempted → 300 OK; dropped: jeecgboot/jeecgboot and sfackler/rust-openssl (HEAD alias of OSV-frame repos),
  opensift/opensift (clone failed). repos/ 3.4 GB; /workspace free ≥ 60 GB throughout.
- Off cpu.lock, nice 19, one process + git children. Watchdog peaks (group RSS / box min MemAvailable): clone 0.19 GB / 3.10 GB;
  extract 0.647 GB / 4.35 GB; score 0.036 GB / 10.95 GB. No MEM_ABORT; no lock retry needed.
- Wall: clone 10 m 15 s, headtree 2 s, extract 5 m 17 s, score 1 s, report < 1 s (chain total 960 s).
- Outputs: out/e1_results.json, out/e1_report.json, out/e1_headtree.json, out/e1_matched.json, out/e1_repo_counts.json;
  logs/e1_chain.log, logs/e1_*_mem.json, logs/e1_clone_status.json, logs/repo_timing_e1_*.csv.
