# c_vfc_tests — own-field batch 2 SCREEN (2026-11-18, Computer Systems). INTERNAL ONLY.
Order per LESSONS 2026-11-18: prior art FIRST, then back-of-envelope, then `tools/power_screen.py`. Brief: favour outcomes with many positives. EPSS, KEV and CVSS were excluded (already screened in `../c_cvss4_vs_31/`). $0, public data, local CPU; nothing sent or published.

## Candidates
| # | Candidate | Positives | Outcome |
|---|---|---|---|
| A | `swebench_rank_resolution`: are SWE-bench Verified leaderboard orderings statistically resolved (paired tests over 500 items × 134 submissions)? | 67,000 item-cells | **KILLED, prior art** |
| B | `ollm_finetune_transfer`: do fine-tunes' gains over their own base on the Open LLM Leaderboard transfer across benchmarks (~4.5k models)? | thousands of models | **KILLED, prior art** (heavily covered; leaderboard frozen, so low impact) |
| C | `vfc_tests`: within the same repos, are vulnerability-fixing commits less likely than matched ordinary bug-fix commits to touch test files? | thousands of test-touching commits | **Survives → PASS** |

## 1. Prior-art check (opened = saved in `raw/`, magic bytes checked, quote grepped in `.txt`)
**A, killed.**
- arXiv 2609.07785, https://arxiv.org/abs/2609.07785 → `raw/arxiv2609.07785.pdf`: "among the 45 pairs formed conditional on the observed raw top 10 … 39 underpowered"; uses the 134 × 500 public release.
- SWE-bench issue #621, https://github.com/swe-bench/SWE-bench/issues/621 → `raw/swebench_issue621.html`: paired McNemar on the public `resolved` lists; "the top 8 submissions … are all statistically tied with #1".
- Search-only: arXiv 2609.33012 (all-pairs dyadic CIs on the same panel), antonsoo.github.io/errorbars (an interactive paired-test tool).
**B, killed.**
- "The Correlation Mirage", EMNLP 2026, https://aclanthology.org/2026.emnlp-main.2046.pdf → `raw/aclemnlp2026_2046.pdf`: 4,497 OLLM v2 models, base-family-clustered inference; ranking agreement collapses among top models.
- Search-only: arXiv 2403.15250 (1,186 OLLM models, fine-tune vs instruct ANOVA); an OpenReview causal-hierarchy paper (3,360 models with base models controlled); arXiv 2504.20879 (Arena-specific gains don't transfer to MMLU).
**C, survives (novelty "not found", not "absent"; two targeted searches).**
- Closest: "Hot Fixing in the Wild", arXiv 2604.26892, https://arxiv.org/abs/2604.26892 → `raw/arxiv2604.26892.pdf` l.472: hot-fix PRs are less likely to change test files than regular bug fixes ("a reduction of up to 24.68%"). It covers *urgency*-defined hot fixes from AIDev, not vulnerability fixes. Its only security mention is generic (l.62, l.345).
- Li & Paxson, CCS 2017, https://www.icir.org/vern/papers/patch-study.ccs17.pdf → `raw/lipaxson.pdf`: compares security vs non-security bug fixes in the same repos (size, complexity, lifetimes). Full-text grep for "test" (recorded): only permutation tests, "added documentation, testing" follow-ups (l.1277) and discussion recommendations (l.1654–1685). No test-inclusion comparison.
- arXiv 2609.07224, https://arxiv.org/abs/2609.07224 → `raw/arxiv2609.07224.pdf`: multi-patch CVEs include separate "Test Commit" patches. Relevant as an artifact (tests split into a separate commit), not as the comparison.
- JBCS 2025 "Investigating Vulnerability-Fixing Commits", https://journals-sol.sbc.org.br/index.php/jbcs/article/download/4675/3222/28582 → `raw/jbcs_vfc.pdf`: grep "test" finds only a reference title. No test-inclusion analysis.
- Search-only: ESEM 2026 SATD-tests (12.5% of SATD removals co-add tests; not security); CVEfixes (records files, reports no test share).

## 2. Data (outcome-blind structure on disk)
- OSV ecosystem exports (GCS bucket `osv-vulnerabilities`, free, no sign-up): PyPI, npm, Go, Maven, crates.io, Packagist, RubyGems, NuGet → `data/osv_*.zip` (306 MB). License: GHSA/OSV data is documented as CC BY 4.0, *not verified this session*, so treat as internal until checked.
- `structure.py` → `logs_structure.json` (reads only advisory references, no commit contents):
  - 292,947 advisories; **26,129 distinct GitHub fix commits in 5,860 repos**; 900 repos with ≥ 5 fixes; Kish n_eff 274; top repo 2.8% (moodle).
- Commit file lists come later, from blobless clones (`git clone --filter=blob:none`; `git log --name-only`). No GitHub API needed, so no rate limit or token. Not done yet.

## 3. Back-of-envelope (15 min)
- **Estimand:** G = P(commit touches a test path | same-repo matched ordinary bug fix) − P(test path | security fix). G > 0 means security fixes ship tests less often.
- **Design:** 200 repos sampled at random (seed 20261118) from the 900 with ≥ 5 OSV fix commits, ≤ 30 security fixes per repo. 5 controls per security fix from the same repo: non-advisory commits whose message matches a fix/bug regex, within ±180 days, size-matched on lines-changed decile (nested baseline, since Li & Paxson show security patches are smaller). Repo-cluster inference.
- **Positives:** 2,551 security fixes + ~12,755 controls. At an assumed base test-touch rate of 0.3–0.5, that is **~4,600–7,700 positive (test-touching) commits**. Positives are not thin.
- **Effect assumed:** urgency analogue (hot fixes, −24.68% relative) on a 0.4 base → G ≈ 0.10. Counter-force: security reviewers often ask for a PoC regression test. Prior (mine): P(G ≥ 0.10) ≈ 0.35. Decision-relevant line: G = 0.10 (10 pp).
- **Unmeasured parameters:**
  - base rate p: SE barely moves across 0.3–0.5;
  - between-repo heterogeneity τ: assumed 0.15, sensitivity 0.25.
  Both labelled assumptions. If PREREG goes ahead, τ for the control rate alone (not G) can be measured outcome-blind first.

## 4. Power screen (`power.py` → `logs_power.json`; `logs_power_screen.log`)
| Design | SE(G) | MDE 2.8×SE | vs 0.10 |
|---|---|---|---|
| R = 200, p 0.3–0.5, τ 0.15 | 0.016–0.017 | 0.046 | PASS (0.46) |
| **R = 200, τ 0.25 (conservative, registrable)** | **0.0236** | **0.066** | **PASS (0.66)**; CI half-width 0.046 < margin 0.10 |
| R = 100, τ 0.25 (fallback if clones fail) | 0.0335 | 0.094 | PASS (0.94) |
Operating characteristics of the proposed rule (GO: G ≥ 0.10 and CI-lo > 0; KILL: CI-hi < 0.10; else PIVOT), branch_probs at SE 0.0236:
- true 0 → KILL .99;
- true .05 → KILL .56 / PIVOT .43;
- true .10 → GO .51 / PIVOT .47;
- true .15 → GO .98.
The tool's built-in default-rule labels differ from this rule; the custom OC is appended to the log.

## 5. Compute estimate (full run, not started)
- Blobless clones of 200 repos ≈ 20–30 GB disk (84 GB free), 45–90 min network, free.
- `git log --name-only` plus matching ≈ 0.2–0.3 CPU-h under `nice -n 19`. No GPU, no API.
- Mega-repos (tensorflow, moodle) may dominate disk: cap with `--shallow-since=2016-01-01`, and log per-repo CPU time (LESSONS 2026-11-18).

## 6. Wrong-reason risks (for PREREG)
1. Tests in a separate commit (2609.07224). Sensitivity: count test changes in the same PR or within ±3 days by the same author, for cases and controls alike.
2. Control misclassification ("fix" ≠ bug fix). Sensitivity: controls that reference an issue number.
3. Merge or squash commits. Use first-parent diffs.
4. Repo mix. Handled by the within-repo design; leave-top-5 repos.
5. Test-path heuristic (tests/, test_, _test., spec/, __tests__). Validate on 50 hand-checked commits per arm, labelled blind to arm.

## 7. Screen verdict: **PASS (GO to PREREG)**
Novel as far as two targeted searches found. Thousands of positives. MDE 0.066 at a conservative τ, against a 0.10 line. Compute is modest and free.
