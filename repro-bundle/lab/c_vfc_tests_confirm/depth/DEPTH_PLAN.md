# c_vfc_tests_confirm — DEPTH PLAN (E1 external replication, E2 ecosystem breakdown, E3 mechanism). INTERNAL ONLY.
Owner: Computer Systems. Assigned by Lead Innovator Fri Nov 20 2026 7:58 PM ET. Written Fri Nov 20 ~8:30 PM ET.
Status: DRAFT for Critic plan review. NOT hashed. No E1/E2/E3 outcome has been computed. `e1.py` refuses every real phase unless
`CRITIC_CLEARED_E1` exists and every hash in `DEPTH_PLAN.sha256` matches (FROZEN list in e1.py). Later changes go only in
`AMENDMENTS.md` (append-only, ET). Order: E1 first (cheapest kill); E2 on the confirmatory data runs after E1's call; E3 last.

Reference (accepted, Critic ACCEPT Nov 20): D = 0.141 [0.113, 0.170], 3,031 cases / 374 repos; GATE0 FE-LPM 0.112 [0.086, 0.140].
Safe line (verbatim in any summary): "In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in
the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%;
95% CI 11–17 points). This describes commit practice, not test quality or cause."
Prior art: PRIOR_ART.md — the sec-vs-non-sec test-touch comparison was not found in 8 targeted searches.

Shared definitions (all extensions): y = confirmatory rule v2 exactly (`common_confirm.is_test_path2` + Rust inline check via the
frozen `run.inline_y`, ≤ 20 .rs files); controls = confirmatory primary construction (same repo, non-merge, non-bot, `FIX_MSG` and
not `SEC_MSG`, `ISSUE_REF`, ≥ 1 production file, same production-file-count bin, author time ±180 d, 5 drawn without replacement,
seed `20261119:<repo>:issue`); d_i = y_i − mean(y_controls); D = mean d_i; 95% CI = percentile repo-cluster bootstrap,
`_lib/stats.bootstrap_ci`, B = 2000, seed 20261119. Guard minimum point 0.015 (as confirmatory). Decision code: `decide_depth.py`
(pure; `test_decide_depth.py`, 40 tests incl. GO / KILL / PIVOT / NOT_EVALUABLE fixtures for E1, E2, E3).

---------------------------------------------------------------------------------------------------------------------------
## E1 — external replication on MoreFixes (runs first)
**Dataset.** MoreFixes v4 (Akhoundali et al., PROMISE 2024), Zenodo record 20776007, DOI 10.5281/zenodo.20776007, file
`dump-2026-06-20.sql.gz` (3,472,298,400 B, md5 bdff6120f1e65626c77d42656162316e, verified), CVEs to 2026-06-02, licence CC BY 4.0
(attribution; mined code keeps its own licences). Anonymous Zenodo download, no login, no click-through. Downloaded to
`data/raw/` (3.3 GB). PostgreSQL text dump, streamed with Python (no Postgres needed). Tables: fixes (567,067 rows: cve_id, hash,
repo_url, rel_type, score), commits (50,986), file_change (paths + diffs, only for score ≥ 65 commits), repository (10,377).
It has **no non-security controls**, and its file_change rows are only kept for some files, so **both arms are measured from our own
blobless clones** (same-quantity rule: identical y for cases and controls). The dataset supplies only the case commit identities.
CVEfixes v1.0.8 (Zenodo 10.5281/zenodo.13118970, CC BY 4.0, 12.7 GB zip) was the alternative: older, smaller, 4× larger download.
**Hypothesis H_E1.** In GitHub repos outside both earlier studies' 900-repo OSV frame, MoreFixes reliable CVE-fix commits touch
test files in the same commit more often than matched issue-linked fix commits: D_E1 > 0, and not attenuated below half of 0.141.
**Sample (outcome-blind, already built by `e1_frame.py` + `e1.py --prepare`; disclosed in §Already seen).**
- Reliable fix = fixes.score ≥ 65 (MoreFixes' own threshold; 1337 = direct NVD/GHSA reference, 65–240 = Prospector-mined).
- **Repo-disjoint externality (primary):** drop every repo of the 900-repo OSV frame of the first and confirmatory studies (831 of
  them are in MoreFixes). After cloning, also drop any repo whose HEAD equals an OSV-frame HEAD (`data/heads.json`; renames/mirrors).
- **Commit-disjoint:** drop any commit equal to one of the 3,752 confirmatory cases or matching any OSV-frame advisory prefix
  (83 dropped in the frame; asserted again at extract). 2,275 of the 3,752 confirmatory cases are in MoreFixes, so without the repo
  exclusion E1 would not be external. The primary E1 sample = MoreFixes fix commits NOT in the 3,752 cases, in repos NOT in the frame.
- Repo eligibility: github.com, ≥ 3 reliable fix commits dated ≥ 2016-07-01 (or undated), not in the frame: 2,022 repos /
  22,401 commits; minus 15 repos with > 150,000 commits in MoreFixes metadata (memory and wall guard; torvalds/linux, nixpkgs,
  freebsd-ports, libreoffice, gcc, rust …, list in `out/e1_big_excluded.json`) → 2,007 repos, shuffled seed 20261120 (`data/e1_order.json`).
- Clone the first **300** that clone OK (bare, `--filter=blob:none`, `--shallow-since=2016-01-01`; failure = error, 20-min timeout,
  > 4 GB, HEAD alias of the frame, or > 150k commits; replacement only in order). Cases: listed reliable commits found in the clone,
  author time ≥ 2016-07-01, ≥ 1 production file, not bot, first-parent diff for merges, shallow boundary excluded, ≤ 30 per repo
  (seeded shuffle `20261119:<repo>`), cross-repo duplicate hashes dropped. Controls: shared construction, and additionally every
  commit MoreFixes lists for that repo at ANY score (and any OSV-frame advisory prefix) is barred from the pool.
- Frame language mix (MoreFixes repository.repo_language, eligible repos): C 453, PHP 262, C++ 172, Java 168, Python 156, none 135,
  JS 132, Go 131, TS 123, Rust 50, … — far more C/C++ than the confirmatory sample (OSV ecosystems have no C/C++).
**Estimand / metric.** D_E1 as in shared definitions (case-weighted, ≤ 30 cases/repo), with its repo-cluster bootstrap CI.
**Strongest cheap baseline.** The same-repo, same-size-bin, ±180 d issue-linked fix commits (confirmatory primary). GATE0 already
showed lines-changed size does not explain the gap; E1 re-tests the whole design on an independent population and case source.
**Guards (downgrade-only, GO → PIVOT; each needs point ≥ 0.015 and CI-lo > 0):** S1 same-author ±3 d window (both arms);
S3 leave the top-5 repos by case count out; S4 repo-equal weighting; **S5 direct-reference cases only (score 1337)** — controls for
Prospector-mined cases being selected on commit features that might correlate with tests.
**Decision rule (`decide_depth.e1_decide`).** Line L = 0.5 × 0.141 = 0.0705.
- NOT_EVALUABLE: primary missing, or < 300 cases or < 60 repos with an issue-linked control.
- **KILL:** CI-lo ≤ 0 (null), OR D < 0.0705 (attenuated). Guards never rescue or cause a KILL.
- **GO (PASS):** CI-lo > 0 AND D ≥ 0.0705 AND every guard S1/S3/S4/S5 passes.
- **PIVOT:** CI-lo > 0 AND D ≥ 0.0705 but a guard is missing or fails (replicates, fragile).
**Reported regardless (never enter the call):** P(test|sec), P(test|ctl); D with all-fix controls; v1 path rule; path v2 without
inline; Prospector-only cases (score 65–240); C/C++ vs non-C/C++ repos; non-merge cases; whether 0.141 lies inside the E1 CI;
realized SE vs the screen; per-repo counts (commits, listed, found, eligible, no-control, drops); clone failure log.
**Power (`power_depth.py`, outcome-blind; calibration from the accepted confirmatory data: sd(d_i) 0.458, repo ICC 0.17; the
design-effect formula reproduces the confirmatory SE within 5%).** Cases kept per listed commit, keep = 0.40 / 0.52 / 0.65
(confirmatory: 0.69 found × 0.745 with control = 0.52; C/C++ repos use fewer issue refs, so 0.40 is the registered pessimistic case).
N = 300 repos: n ≈ 870 / 1,200 / 1,450 cases, SE 0.0207 / 0.0190 / 0.0186, **MDE (2.8 SE) 0.058 / 0.053 / 0.052 < L = 0.0705
→ PASS** (tools/power_screen.py generic, `logs/power_depth.log`). Branch probabilities at keep 0.40 (rule as coded, guards passing):
P(KILL | true 0) = 1.00, P(KILL | 0.035) = 0.96, P(GO | 0.0705) = 0.51 (a point line is a coin flip at the line), P(GO | 0.10) = 0.92,
P(GO | 0.141) = 1.00. N = 200 would give MDE 0.071 at keep 0.40 (fails), hence 300.
**Compute.** Clone: network-bound, est. 1–2.5 h for ~330 attempts (confirmatory: 450 repos in ~0.75 h logged, C repos are larger);
disk est. 6–12 GB (confirmatory 8.8 GB / 450; 61 GB free; disk guard 5 GB). Extract: est. 0.3–1 h (confirmatory 974 s wall,
689 s CPU, peak RSS 0.75 GB for 450 repos; E1 adds repos up to 150k commits). Score: minutes. **Single process + git children,
≤ 1 core, peak RSS expected ≤ 1.2 GB → runs OFF cpu.lock at nice 19**, OMP_NUM_THREADS=1, with the in-process watchdog (kills the
process group if group RSS > 2 GB or MemAvailable < 1.5 GB; `logs/MEM_ABORT_e1_<phase>`). If it aborts, rerun that phase under
the lock (operational amendment). Backup `../backup.sh` after each phase. Total wall ≈ 2–4 h.
**Wrong-reason risks.** (1) Case source differs (NVD/GHSA + Prospector vs OSV refs): S5 and the Prospector-only descriptive.
(2) Rule v2 was built on OSV-ecosystem conventions; C/C++ test names (`*_unittest.cc`, `tests/*.c` …) may be under-detected
— symmetric in both arms within a repo, but it compresses D in C/C++ repos; reported as the C/C++ split, rule NOT changed.
(3) Unflagged security fixes in the control pool bias D toward 0 (as in confirmatory). (4) Mega-repos (> 150k commits) excluded:
the result does not cover them. (5) Repos lacking issue-referencing fix messages drop out (selection toward GitHub-flow repos):
counted per repo.

---------------------------------------------------------------------------------------------------------------------------
## E2 — ecosystem and language breakdown
**Data.** Confirmatory primary (`../out/matched.json`, 3,031 cases / 374 repos), and E1's sample only if E1 is GO or PIVOT.
**Cells.** Confirmatory: repo → modal OSV ecosystem (`eco_map.py`: ecosystem with the most distinct fix-commit prefixes referencing
the repo; ties alphabetical; 18 repos span > 1 ecosystem). Cells (cases / repos, outcome-blind, `out/e2_cells.json`):
Go 474/67, Maven 376/56, Packagist 571/55, PyPI 752/82, npm 649/79, Other = NuGet 52/6 + RubyGems 60/16 + crates.io 97/13 = 209/35.
Each ecosystem maps to its main language (Go, Java/Kotlin, PHP, Python, JS/TS; Other = C#/Ruby/Rust), so this is also the language
breakdown. E1 (if run): cells by MoreFixes repo_language family: C/C++, PHP, Java/Kotlin, Python, JS/TS, Go, Other.
**Minimum cell:** ≥ 150 cases AND ≥ 25 repos (else descriptive only; Other is evaluable as a pooled cell, its members are not).
**Hypothesis H_E2.** The gap is general: present in every evaluable ecosystem, not carried by one.
**Estimates.** Per-cell D with repo-cluster bootstrap (as primary); leave-one-ecosystem-out (LOO) pooled D for every evaluable cell;
per-cell two-sided p = 2Φ(−|D|/SE), SE = CI width / 3.92; **Holm** across evaluable cells; **Cochran's Q** on per-cell D with
inverse-variance weights (heterogeneity flag at p < 0.05, reported, never changes the call).
**Baseline.** Pooled D = 0.141 (the claim being decomposed); a single-ecosystem artefact is the alternative.
**Decision (`decide_depth.e2_decide`).** NOT_EVALUABLE: < 4 evaluable cells or a missing LOO.
**KILL** ("driven by one ecosystem"): any LOO has CI-lo ≤ 0 or D < 0.0705; or ≥ 2 evaluable cells Holm-significant with D < 0.
**GO** (general): no KILL, every evaluable cell D > 0, and ≥ half of evaluable cells Holm-significant with D > 0.
**PIVOT** (partial / heterogeneous): otherwise.
**Power.** SE_cell ≈ 0.0146 × √(374 / repos_cell): Go 0.035, Maven 0.038, Packagist 0.038, PyPI 0.031, npm 0.032, Other 0.048;
MDE 0.087–0.134 per cell. So per-cell CIs resolve effects of ≳ 0.09–0.13 only; a cell with true D ≈ 0.07 will usually be
non-significant (→ PIVOT, not KILL). Q has non-centrality 5.7 for a ±0.035 spread (power ≈ 0.4, df 5): only large heterogeneity
is detectable; a non-significant Q is NOT evidence of homogeneity. **Compute:** seconds (no git; reuses matched.json).
**Multiplicity.** Holm over the evaluable cells within each dataset; E1 cells are a separate family. LOO is a robustness
check, not a test. No other subgroup (CWE, year, stars) is registered; any is exploratory and labelled so.
**Wrong-reason risk.** Ecosystem is repo-level and confounded with repo size and practice; E2 describes where the gap is, not why.

---------------------------------------------------------------------------------------------------------------------------
## E3 — mechanism: new regression tests vs other test-file edits
**Hypothesis H_E3.** The gap is carried mainly by commits that ADD tests (a new test file or a new test function), not by edits
to fixtures, snapshots, helpers or existing assertions.
**Classifier NEWTEST (definition frozen here; `e3.py` + per-language fixture tests are written after E1's call and hashed in `E3.sha256`, with a Critic code check, before any E3 run).**
On each commit with y = 1 (first-parent diff):
- test-code file = `is_test_path2(p)` AND extension in {py, js, jsx, mjs, cjs, ts, tsx, go, rs, java, kt, kts, scala, groovy, rb,
  php, cs, c, cc, cpp, cxx, h, hpp, swift, m, mm, ex, exs, t, pl} AND no path component in {fixtures, __fixtures__, __snapshots__,
  __mocks__, testdata, test-data, test_data, resources, snapshots, golden, mocks, data} AND not `*.snap`.
- NEWTEST = 1 if (a) `--name-status` shows a test-code file with status A; or (b) in a modified test-code file, the number of `-U0`
  added lines matching the test-definition pattern exceeds the removed lines matching it; or (c) for Rust inline tests, added
  lines in a production .rs file containing `#[test]`-family attributes (`common_confirm._ATTR_TEST`, excluding `#[cfg(test)]`)
  exceed removed ones. Test-definition patterns: Python `^\s*(async\s+)?def\s+test\w*\s*\(`; JS/TS
  `^\s*(it|test)(\.(only|each\(.*\)|concurrent))?\s*\(\s*['"`]`; Go `^func\s+(Test|Fuzz)\w*\s*\(`; Java/Kotlin/Groovy/Scala
  `@(Test|ParameterizedTest|RepeatedTest|TestFactory)\b|\btest\s*\(\s*"`; Ruby `^\s*(it|specify|scenario|test)\s+['"]|^\s*def\s+test_`;
  PHP `function\s+test\w*\s*\(|@test\b|#\[Test\]`; C# `\[(Test|Fact|Theory|TestMethod|TestCase)\b`; C/C++
  `\b(TEST|TEST_F|TEST_P|TYPED_TEST|BOOST_AUTO_TEST_CASE|START_TEST)\s*\(`; Swift/ObjC `func\s+test\w*\s*\(|-\s*\(void\)\s*test\w*`;
  Elixir `^\s*test\s+"`; Perl `.t` files count by (a) only. ≤ 20 test-code files per commit (sorted).
- OTHER = y = 1 and NEWTEST = 0 (fixtures, snapshots, helpers, config, assertion edits). By construction D = D_new + D_other.
**Validation gate (`decide_depth.e3_gate`).** 50 + 50 blind packets: 50 random y = 1 cases, 50 random y = 1 issue-linked controls
(seed 20261121), arm and rule output withheld, diff truncated at 800 lines with full file list. Labeller: a non-builder (Scout or
Engineer, as Lead Innovator assigns), codebook = the definition above in plain words. Pass: ≥ 45 labelled per arm, accuracy ≥ 0.85
per arm, |FN-rate gap| ≤ 0.15, |FP-rate gap| ≤ 0.15; else NOT_EVALUABLE. Wilson CIs reported.
**Estimand.** D_new = P(NEWTEST | sec) − P(NEWTEST | ctl) (unconditional, over all cases/controls, controls averaged per case as
in D); share = D_new / D on the same sample; repo-cluster bootstrap (same B and seed) for D_new and share.
**Strongest cheap baseline / artefact.** "Security fixes just churn more test files of any kind" → D_other, reported with D_new;
size → downgrade-only FE-LPM guard: D_new regressed on arm with repo + lines-bin + file-bin fixed effects (GATE0 Leg B code,
`../gate0.py`, reusing `../out/gate0_lines.json`).
**Decision (`decide_depth.e3_decide`).** NOT_EVALUABLE: estimates missing or gate failed/not run. **KILL:** D_new CI-lo ≤ 0, or
share < 0.5. **GO:** D_new CI-lo > 0 and share ≥ 0.5 and FE guard point ≥ 0.015 with CI-lo > 0. **PIVOT:** GO conditions but the FE
guard is missing or fails. (Rescoped before hashing: a share-CI rule is unresolvable at SE(share) ≈ 0.15, so the rule uses the
share point, with its CI reported.)
**Power.** SE(D_new) ≈ 0.0146 (same design and sample as the primary) → MDE 0.041 < 0.0705 → PASS. P(share point ≥ 0.5) at true
share 0.2 / 0.35 / 0.5 / 0.65 / 0.8 = 0.02 / 0.15 / 0.50 / 0.85 / 0.98 (`out/power_depth.json`).
**Data / compute.** Confirmatory clones (`../repos`, 450 blobless, on disk). ~8,000 y = 1 commits (≈ 0.63 × 3,031 cases + 0.49 ×
12,510 controls); `--name-status` is tree-only; (b)/(c) need lazy blob fetches. Est. 1–2 h wall (GATE0's per-commit diff pass:
13,888 commits in ~1.5 h, peak RSS 0.26 GB) → off-lock, nice 19, same watchdog. Labelling: 100 packets (~1–2 h of labeller time).
**Wrong-reason risks.** Moved/renamed tests counted as new (count-based rule (b) nets out moves within a file, not across files;
reported: share of NEWTEST from (a) alone); test-generating frameworks (parametrized tables) under-detected — symmetric by arm.

---------------------------------------------------------------------------------------------------------------------------
## Already seen (disclosure)
- Accepted confirmatory outputs (results.json, matched.json y's, GATE0) — used ONLY for power calibration (sd, ICC, SE).
- MoreFixes: schema; fixes/commits/repository metadata (hashes, repo URLs, scores, dates, languages, commit counts). **file_change
  and method_change were never parsed**; no E1 commit, diff, file path or rate has been read. Frame counts above; overlap counts in
  `out/e1_overlap.json`.
- E2: case and repo counts per ecosystem only (no y read by `eco_map.py`).
- Smoke: `e1.py --smoke go|kill` on 5 synthetic local repos (file:// blobless clone → extract → score): go D 0.298 → relaxed GO,
  kill D −0.010 → relaxed KILL; gated call NOT_EVALUABLE (n gate) in both (`logs/e1_smoke.log`). Synthetic only.

## Run (after CRITIC_CLEARED_E1 + hashes)
```
cd /workspace/lab/c_vfc_tests_confirm/depth
nohup nice -n 19 env OMP_NUM_THREADS=1 python3 e1.py --clone   > logs/e1_clone.stdout 2>&1 && ../backup.sh
nohup nice -n 19 env OMP_NUM_THREADS=1 python3 e1.py --extract > logs/e1_extract.stdout 2>&1 && ../backup.sh
nice -n 19 python3 e1.py --score > logs/e1_score.stdout 2>&1 && ../backup.sh
```
Budget: E1 ≈ 2–4 h wall, 1 core; E2 minutes; E3 1–2 h + labelling. No money, no login, no click-through, nothing public.
