# c_vfc_tests — PRE-REGISTRATION (2026-11-18, Computer Systems). INTERNAL ONLY.
Status: hashed, awaiting Critic plan review. Every phase of `run.py` (`--clone`, `--extract`, `--score`) refuses unless `CRITIC_CLEARED` exists and all hashes in `PREREG.sha256` match. No repo has been cloned and no commit content has been read. Changes after hashing go only in `AMENDMENTS.md` (append-only, timestamped ET). Screen: `SCREEN.md` (PASS).

## 1. Hypothesis
H1: Within the same repositories, commits that fix publicly advised vulnerabilities change test code less often than matched ordinary bug-fix commits, by at least 10 percentage points.

## 2. Estimand and metric
- y = 1 if a commit's first-parent diff touches ≥ 1 path where `common.is_test_path` is true (frozen rule, unit-tested in `test_common.py`).
- For case i with drawn controls j: d_i = mean_j(y_j) − y_i. **G = mean_i d_i** (case-weighted; ≤ 30 cases per repo).
- 95% CI: percentile cluster bootstrap over repos, `_lib/stats.bootstrap_ci`, B = 2000, seed 20261118.

## 3. Sampling (frozen before any clone)
- Frame: GitHub repos with ≥ 5 distinct fix-commit URLs (OSV reference types FIX/WEB/PACKAGE) in the OSV exports for PyPI, npm, Go, Maven, crates.io, Packagist, RubyGems and NuGet, downloaded 2026-11-18. That gives 900 repos (`data/sample_order.json`, built by `sample.py`, seeded permutation).
- Take the first 200 repos in that order that clone successfully. A clone fails on error, a 20-minute timeout, or more than 4 GB. Clones are `git clone --bare --filter=blob:none --shallow-since=2016-01-01`. Replacement follows the order only (outcome-blind).
- Cases: advisory commits found in the clone (prefix match against the repo's full OSV commit set), author time ≥ 2016-07-01, ≥ 1 production file changed, not a bot. Capped at 30 per repo by seeded shuffle. Advisory merge commits use the diff against their first parent.
- Controls: 5 per case, drawn without replacement (seed `20261118:<repo>`). Pool: same-repo non-merge commits, not in the repo's OSV advisory set, not a bot, subject matching `FIX_MSG`, subject not matching `SEC_MSG`, ≥ 1 production file. Matching: same production-file-count bin (1, 2, 3, 4–5, 6–10, 11+) and author time within ±180 days of the case. If there are fewer than 5, take all; if none, drop the case and log it. Shallow-boundary commits are excluded.
- Design change vs SCREEN (made before hashing): size is matched on **production-file count bins**, not a lines-changed decile, because blobless clones carry no line counts. Production files exclude test and documentation paths, so the size match cannot use the outcome.

## 4. Baseline
Matched ordinary bug fixes from the same repo, same time window, same size bin. This is the strongest cheap baseline, and it is nested: repo + time + size. Li & Paxson (CCS 2017) show security patches are smaller, which is why size is matched.

## 5. Decision rule (`decide.py`; `test_decide.py` covers best-case and near-miss for each leg; 25/25 tests pass)
- **NOT_EVALUABLE:** primary missing, or the labelling gate (LABELLING.md) failed or was not run.
- **KILL:** CI-hi < 0.10 (a gap of 10 pp or more is excluded). Guards never rescue a KILL.
- **GO:** G ≥ 0.10 and CI-lo > 0, AND every guard has point ≥ 0.05 and CI-lo > 0. Guards are downgrade-only (GO → PIVOT):
  - S1: test change by the same author within ±3 days of the commit, applied to both arms (tests landing in a separate commit);
  - S2: controls restricted to subjects with an issue reference;
  - S3: leave out the top 5 repos by case count (outcome-blind);
  - S4: repo-equal weighting.
- **PIVOT:** otherwise.

## 6. Labelling gate
`LABELLING.md`: 50 + 50 blind packets. The labeller is a non-builder. To pass, accuracy must be ≥ 0.90 per arm and the FN-rate gap ≤ 0.10, or the call is NOT_EVALUABLE.

## 7. Reported regardless (descriptive)
- P(test | sec) and P(test | ctl);
- per-repo counts: commits, advisories listed/found, eligible, cases with no control;
- realized SE vs the screen's 0.0236;
- label-gate Wilson CIs.
Realized sample sizes may fall below the screen's 2,551 cases. The rule is unchanged; the realized SE is reported.

## 8. Wrong-reason risks and controls
1. Tests in separate commits: S1.
2. Controls that are features, not fixes, or unreported security fixes: `SEC_MSG` exclusion and S2.
3. Differential path-rule error: labelling gate.
4. Size: matched bins.
5. Repo mix: within-repo matching, S3 and S4.
6. Time trends: ±180-day window.
7. Survivorship of clonable repos: the replacement rule is outcome-blind, and failures are logged.

## 9. Already seen (disclosure)
OSV advisory metadata only: counts of fix commits per repo (`SCREEN.md`, `logs_structure.json`). No commit contents, test-touch rates or diffs of any real repo have been read. The smoke test used seven synthetic local repos (`logs/smoke.log`; numbers meaningless).

## 10. Run (each phase once, in order; never touches `/workspace/lab/cpu.lock`)
```
cd /workspace/lab/c_vfc_tests
OMP_NUM_THREADS=1 nohup nice -n 19 python3 run.py --clone   > logs/clone.stdout 2>&1 &   # then
OMP_NUM_THREADS=1 nohup nice -n 19 python3 run.py --extract > logs/extract.stdout 2>&1 &  # then labeller fills labelling/labels.csv, then
OMP_NUM_THREADS=1 nice -n 19 python3 run.py --score > logs/score.stdout 2>&1
```
Estimate: clone 45–90 min wall (network; CPU < 0.1 h), 10–30 GB disk (84 GB free). Extract 0.3–1 CPU-h, plus lazy blob fetch for the 100 packets (~5 min). Score < 2 min. Total ≈ 1.5–3 h wall, ≤ 1 CPU-h. CPU seconds per repo go to `logs/repo_timing_*.csv`, with items over 2× the median flagged.

## 11. Data licenses
OSV data sources (osv.dev data page, `raw/osv_data_docs.txt`): GitHub Advisory Database CC-BY 4.0 (`raw/ghsa_db_license.txt`), PyPI and Go CC-BY 4.0, RustSec CC0. Repos are public GitHub code; only file paths and diffs of 100 packets are read. Internal only.

<!-- HASH BLOCK -->
## SHA256 (body = text above this block; files as in PREREG.sha256). Updated by amendment A1 (AMENDMENTS.md, 2026-11-18 3:32 PM ET); body unchanged.
- `PREREG.md#body`: `c95e7f3a6dcdc839e268e4928bf0f096bb91fa9c8a41f013fc7ccd922b27218f`
- `AMENDMENTS.md#A1`: `9d45ea0e1235e8951663e430c53a5c6b1b07d0c63048e36e0a76aa62e762f3fa`
- `common.py`: `96e0aa77b9fe8bdbf668ed0c459d57a7008122d1bf3819c330faf1f6244e3772`
- `decide.py`: `d72c8c90e002483110b55d489a1328177beb533969c02dff2bbff369e91dbbdb`
- `run.py`: `eaf470504a769378c30ff0d9a7a59057a50d313cda4936d0659a8dab4a508546`
- `sample.py`: `00c8754400e40a89e2f3447fd8a7af512fed911c50ddcaf1f8e23c8ae1c4922d`
- `test_decide.py`: `9a5e715f07b0b445dcd5502be9e3c2eff37fdac2940cf328a93d49e14e8dee91`
- `test_common.py`: `5a4d4a8e647f9bc3cfd5263da33ce96ddd8a0d4f16a503d8ecfb0811931e016d`
- `LABELLING.md`: `aa8dded64a6630cb434edf05b224df8b6325a18af04081209d7581dbbfb84589`
- `data/sample_order.json`: `3c207c6df35e1bd7f5897f42e4ed20ce561faab8e6ae2197077eb0d85442f93f`
- `oc_guards.py`: `f9ff848f35ea96a6f285ca15fdc4359e9bc7e34c2b72ace83475452e3bac3349`
