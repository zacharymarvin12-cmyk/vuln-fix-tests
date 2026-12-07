# c_vfc_tests_confirm — RESULTS (2026-11-20, Computer Systems). INTERNAL ONLY. Provisional until Critic's result review.

## Pre-registered call: **GO** (decide.py: "D=0.1410, CI-lo 0.1125>0, gate and guards pass")
In 450 held-out repos (427 with ≥ 1 case; 374 in the primary), OSV-linked security-fix commits changed test files in the same commit more often than same-repo, same-size fix commits that reference an issue or PR: **D = 0.141 [0.113, 0.170]** (repo-cluster bootstrap, B = 2000, seed 20261119; 3,031 cases). P(test | security fix) **0.627** vs P(test | issue- or PR-referencing control) **0.486**. Descriptive of commit practice, not of test quality; no causal claim. The label gate validated **path-based detection only** (see §3).

Scored 7:46 AM ET Fri Nov 20 off cpu.lock (A4; 2 s wall, peak RSS 0.05 GB). Outputs: `out/results.json`, `logs/score.stdout`.

## 1. Primary and guards (all downgrade-only; all pass)
| Estimate | D | 95% CI | cases / repos | P(sec) | P(ctl) |
|---|---|---|---|---|---|
| **Primary (issue/PR-referencing controls)** | **0.141** | **[0.113, 0.170]** | 3,031 / 374 | 0.627 | 0.486 |
| S1 same author ±3 days | 0.103 | [0.080, 0.126] | 3,031 / 374 | 0.801 | 0.698 |
| S3 leave out top-5 repos (airflow, contao, craftcms/cms, jackson-databind, grav) | 0.148 | [0.120, 0.175] | 2,893 / 369 | 0.639 | 0.491 |
| S4 repo-equal weight | 0.152 | [0.119, 0.185] | — / 374 | — | — |

Guard rule (point ≥ 0.015 and CI-lo > 0): all four legs pass. S1 attenuates the gap by about a quarter (0.141 → 0.103), consistent in sign.

## 2. Secondaries and rule descriptives (never enter decide)
| Estimate | D | 95% CI | cases / repos |
|---|---|---|---|
| All-fix controls (first study's primary construction, sign sec − ctl) | 0.187 | [0.162, 0.213] | 3,752 / 427 |
| First study's S2 construction (all-fix draws filtered to issue/PR refs) | 0.142 | [0.112, 0.172] | 2,629 / 356 |
| Primary with v1 path rule (first study's rule, no inline) | 0.144 | [0.115, 0.173] | 3,031 / 374 |
| Primary with path rule v2, no inline check | 0.141 | [0.112, 0.170] | 3,031 / 374 |
| OSV FIX-typed cases only | 0.151 | [0.093, 0.208] | 541 / 111 |
| Non-merge cases only | 0.138 | [0.110, 0.168] | 2,870 / 364 |
| Rogan–Gladen corrected (Se = Sp = 1 in the gate) | 0.141 | — | — |

- Rule v1 vs v2: the primary barely moves (0.144 v1, 0.141 path-v2, 0.141 v2 with inline). The inline rule flipped 17 case commits and 41 issue/PR-control commits from 0 to 1.
- Realized SE of the primary 0.0146 vs the screen's projection 0.0169 (smaller than planned).
- Held-out vs first study (different repos, rules and control construction; descriptive): first study G = −0.139 (all-fix controls, P 0.555 vs 0.416) and S2 −0.077 [−0.128, −0.029]. Here the same constructions give 0.187 and 0.142 (sign sec − ctl). The direction replicates; the issue/PR-referencing gap is about twice the first study's S2 point estimate.

## 3. Label gate (pre-registered; passed)
| Arm | n | Accuracy (Wilson 95%) | FN (rule 0, label 1) | FP (rule 1, label 0) |
|---|---|---|---|---|
| Security cases | 60 | 60/60 = 1.000 [0.940, 1.000] | 0/42 = 0 [0, 0.084] | 0/18 = 0 [0, 0.176] |
| Issue/PR controls | 60 | 60/60 = 1.000 [0.940, 1.000] | 0/26 = 0 [0, 0.129] | 0/34 = 0 [0, 0.102] |
FN gap 0.000, FP gap 0.000 (limits 0.10). Labeller: Scout (blind, non-builder), labels sha256 3d3fd8c7…4cc0.
**The gate validated path-based detection only: 0 of the 120 gate packets were inline-only.** All 120 labeller notes are one of two templates (67 "modifies test code: <test paths>", 53 "production/docs/build files only"); none cites an inline test or a truncated diff. **The 120/120 main gate is near-circular:** Scout's templated notes indicate path-based judging, and a path-based labeller agrees with a path rule almost by construction. The real evidence for detection validity is Engineer's content-based A5 check (§4), whose notes cite the specific test functions and modules. It is one-sided: all 38 A5 labels are 1, so it gives sensitivity only and no false-positive information.

## 4. A5 — inline-only and truncated packets (secondary, NON-GATING; pre-registered before scoring, AMENDMENTS A5, A5.sha256)
- Candidates (arm-blind): 13,384 commits with no test path under rule v2 scanned; **82** inline-only candidates (added `.rs` line matching `#\[\s*(?:cfg\s*\(\s*test\s*\)|(?:[A-Za-z_]\w*::)*test)\s*\]`); **30** selected (seed 20261120). Plus the **8** truncated main-gate packets rebuilt with a 5,000-line cap (3 still cut: A04, A07, A08). 38 packets; sealed key sha256 e482666a…8030.
- Labeller: Engineer (blind, non-builder), labels sha256 559f8f23…801e, notes cite the specific test functions/modules per packet.
| Subset | Agreement (detector y vs label) | Clopper–Pearson 95% | rule 1 / label 0 | rule 0 / label 1 |
|---|---|---|---|---|
| Inline-only | 30/30 = 1.00 | [0.884, 1.000] | 0 | 0 |
| Truncated | 8/8 = 1.00 | [0.631, 1.000] | 0 | 0 |
| All | 38/38 = 1.00 | [0.908, 1.000] | 0 | 0 |
- **All 38 labels are 1, so A5 measures sensitivity only, not specificity.** Selection required an added Rust test attribute, so every inline candidate is a detector positive by construction; A5 shows the labeller agrees these are test changes, not that the detector avoids false positives or finds inline changes without an added attribute (e.g. edits inside an existing test body are caught by the line-range rule but were not sampled here). By arm: 8 security, 30 control packets.

## 5. GATE0 (EXPLORATORY; GATE0.md, hashed before scoring; does not alter the PREREG call)
**PASS** (`out/gate0_results.json`, rule frozen in GATE0.md; does not alter the GO call). Leg B, repo + lines-bin + file-bin FE LPM (all 374 repos, 15,541 rows): D = 0.112 [0.086, 0.140] (0.80 × primary 0.141). Leg A, size-matched on lines-changed bin: D = 0.102 [0.069, 0.135], 1,674 cases / 319 repos, which keeps only 55% of the 3,031 primary cases (0.72 × primary). Threshold 0.5 × 0.141 = 0.0705; both CI-lo > 0 and both point estimates ≥ 0.0705. Descriptive: adjacent-bin size match 0.116 [0.088, 0.143] (2,606 cases / 354 repos); repo-equal size-matched 0.109. Exploratory bound only: line-count size may account for roughly 20–28% of the primary gap (point estimates, wide CIs, Leg A on a 55% subsample), not more than half. Run: A4 attempt watchdog-aborted 8:05 AM ET (box MemAvailable 2.59 GB); A6 retry off-lock 8:20–9:41 AM ET, exit 0, wall 4,875 s, peak RSS 0.26 GB, min MemAvailable 2.28 GB, no abort, no locked fallback; backup verified 9:41 AM ET.

## 6. Critic's plan-review items (TODO_RESULTS.md)
1. **Clone failures:** 1 of 451 attempted (apache/tomcat55, failed; 0 timeouts, 0 too-big) = 0.2%. Far below the ~33% that would threaten the first-study hold-out (positions 0–299 exclude everything unless f > 100).
2. **Cases without an issue/PR-referencing control:** 721 of 3,752 (19.2%) leave the primary; 53 repos have cases only in this group (427 → 374 repos). P(test | sec) dropped 0.638 (721) vs kept 0.627 (3,031): no visible shift in the case population.
3. **Inline detection is Rust-only.** Vitest in-source tests, Python doctests, Zig/D test blocks etc. are not detected in either arm. Main gate: 0 inline-only packets; A5 checks Rust sensitivity only.
4. **Wording:** controls are "fix commits that reference an issue or PR". `ISSUE_REF` matches squash-merge "(#123)" PR numbers, so the pool leans to reviewed-PR commits (likely more tests), which works against H1.
5. **Size** is matched on production-file count only; lines changed are not matched in the primary (GATE0 leg A addresses this, exploratory).

## 7. Amendments (AMENDMENTS.md; all operational except A5 and GATE0, none changes estimand/sample/rule)
- A1: clone off cpu.lock, nice 19, 5 GB disk guard. A2: clone crash fix (du race on vanished lock file) + wall-time alerts; resumed in frozen order. A3: extract off lock under memory watchdog (peak RSS 0.75 GB, min MemAvailable 7.86 GB, 974 s wall / 689 s CPU, 7:13–7:29 AM ET). A4: score and gate0 off lock, same watchdog; label gate stands; RESULTS states path-only validation. A5: non-gating inline/truncated check, pre-registered before scoring. GATE0 note: written and hashed before scoring. LABELS / LABELS-A5: label file hashes.
- PREREG.md and all PREREG.sha256 hashes unchanged throughout.

- Hash note: A5.sha256 pins the first 7,159 bytes of the append-only AMENDMENTS.md, so `sha256sum -c A5.sha256` reports AMENDMENTS.md FAILED by design once later entries are appended. Verify with `head -c 7159 AMENDMENTS.md | sha256sum` (expect 772cc1d2…916a; checked 3:09 PM ET Nov 20).

## 8. Limitations
- Label gate validated path detection only (§3); inline detection checked for sensitivity on attribute-adding Rust commits only (§4).
- Commit-level measure: tests landing in a separate commit are partly captured by S1 only; "changed test files in the same commit" is not "tested" and says nothing about test quality.
- Controls are regex-selected fix commits (FIX_MSG, not SEC_MSG, issue/PR ref); unreported security fixes or feature work can remain in the pool.
- Size matched on file-count bins; repo, time (±180 days) and size are the only matched factors. No causal interpretation.
- Frame: repos with ≥ 5 OSV fix commits in 8 ecosystems (one OSV export, 2026-11-18); blobless shallow clones since 2016.
- The first study's original outputs were lost in a box restore; its comparison numbers are from relayed/Critic records.
- Novelty: "not found in two targeted searches", never "first". Internal only; nothing published or sent outside the lab.
- **Selection of cases:** OSV-recorded fixes may lean toward reviewed, well-maintained, tested fixes, so D may not generalize to unrecorded security fixes.
- **Contaminated controls:** some issue/PR-linked controls are likely unflagged security fixes; this biases D toward 0 (conservative).


Critic result review: ACCEPT (REVIEW_RESULT.md, Nov 20). Safe one-line claim (verbatim): "In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause."
