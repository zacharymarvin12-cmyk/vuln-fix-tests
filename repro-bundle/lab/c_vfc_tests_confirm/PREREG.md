# c_vfc_tests_confirm — PRE-REGISTRATION (2026-11-18, Computer Systems). INTERNAL ONLY.
Status: hashed, awaiting Critic plan review. Every phase of `run.py` (`--clone`, `--extract`, `--score`) refuses unless `CRITIC_CLEARED` exists and every hash in `PREREG.sha256` matches. No repo of the new sample has been cloned and no commit content of it has been read. Changes after hashing go only in `AMENDMENTS.md` (append-only, timestamped ET). Screen: `SCREEN.md` (PASS).

## 1. Hypothesis (directional, confirmatory)
H1: In repositories not used in the first study, commits that fix publicly advised vulnerabilities (OSV-linked fix commits) change test code in the same commit MORE often than matched issue-linked ordinary bug-fix commits from the same repository: D = P(test | security fix) − P(test | issue-linked control) > 0.
This is the first study's reversed sign (there G = P(test|ctl) − P(test|sec) = −0.139, i.e. P(test|sec) 0.555 > P(test|ctl) 0.416; S2 issue-linked −0.077). Only the direction is tested; magnitude is reported with its CI.

## 2. Estimand and metric
- y = 1 if the commit's first-parent change touches ≥ 1 path where `common_confirm.is_test_path2` is true, OR (for commits with y_path = 0 that change a production `.rs` file) `common_confirm.rust_inline_touched` is true for any of up to 20 changed production `.rs` files (sorted path order). Rule v2 is frozen in `common_confirm.py` and unit-tested in `test_common_confirm.py`.
- Primary controls: 5 per case, drawn without replacement (seed `20261119:<repo>:issue`) from same-repo non-merge, non-bot, non-advisory commits whose subject matches `FIX_MSG`, does not match `SEC_MSG`, and matches `ISSUE_REF` (first study's S2 definition), with ≥ 1 production file, same production-file-count bin, author time within ±180 days. Fewer than 5: take all; none: the case leaves the primary (counted).
- For case i: d_i = y_i − mean_j(y_j). **D = mean_i d_i** (case-weighted; ≤ 30 cases per repo).
- 95% CI: percentile cluster bootstrap over repos, `_lib/stats.bootstrap_ci`, B = 2000, seed 20261119.

## 3. Sample (held out; frozen before any clone)
- Frame: the first study's 900 repos (≥ 5 OSV fix commits; same OSV export of 2026-11-18, read from `../c_vfc_tests/data/`).
- Excluded: positions 0–299 of the first study's order. The first study used the first 200 repos that cloned OK (positions 0…199+f, f = its clone failures; f = 0 in the 46 attempts whose log survives), so 0–299 is a superset unless f > 100.
- Also dropped (`sample_confirm.py`, outcome-blind): any remaining repo that shares an OSV advisory commit prefix with an excluded repo (0 found); whose `git ls-remote HEAD` equals an excluded repo's (2: answerdev/answer, vendure-ecommerce/vendure); duplicates of another remaining repo by HEAD (6, e.g. moby/moby = docker/docker). ls-remote failures would also be dropped (0). 592 candidates, shuffled with seed 20261119 → `data/sample_order_confirm.json`; HEADs in `data/heads.json`.
- Take the first **450** that clone (bare, `--filter=blob:none`, `--shallow-since=2016-01-01`; failure = error, 20-min timeout or > 4 GB; replacement follows the order only).
- Commit-level hold-out at extract: a case whose hash starts with any excluded repo's advisory prefix is dropped (expected 0, counted); a case hash already used by an earlier repo in the sample (forks) is dropped (counted).
- Cases: advisory commits found in the clone, author time ≥ 2016-07-01, ≥ 1 production file (v2 rule; manifests excluded), not a bot; capped at 30 per repo by seeded shuffle; advisory merges use the first-parent diff. Shallow-boundary commits excluded.
- Disjointness is asserted in `sample_confirm.py`, in `run.py` (clone and extract) and in `test_sample_confirm.py`.

## 4. Baseline
Matched issue-linked ordinary bug fixes from the same repo, same ±180-day window and same size bin: the strongest cheap baseline (excludes untracked feature-ish "fix" commits; Lead Innovator's choice of primary).

## 5. Decision rule (`decide.py`; `test_decide.py`, every leg with best case and near miss)
- **NOT_EVALUABLE:** primary missing, or the label gate (LABELLING.md) failed or was not run.
- **GO:** CI-lo > 0, AND every guard has point ≥ 0.015 and CI-lo > 0. Guards are downgrade-only (GO → PIVOT):
  - S1: test change by the same author within ±3 days (path rule v2 for the window commits; final y for the commit itself), both arms;
  - S3: leave out the top 5 repos by case count (outcome-blind);
  - S4: repo-equal weighting (bootstrap over repo means).
- **KILL:** CI-hi < 0.05 and CI-lo ≤ 0 (an effect of 5 pp or more is excluded; the first study's 0.06–0.08 would be refuted). Guards never rescue or cause a KILL.
- **PIVOT:** otherwise.

## 6. Label gate
LABELLING.md: 60 + 60 fresh blind packets (seed 20261119, new repos), non-builder labeller requested by Lead Innovator. Pass: ≥ 54 per arm, accuracy ≥ 0.90 per arm, |FN gap| ≤ 0.10, |FP gap| ≤ 0.10; else NOT_EVALUABLE. Rule v2 was calibrated only against the CLASSES of the first study's misses (synthetic tests); this gate is its validation.

## 7. Reported regardless (descriptive, never enter decide)
- P(test|sec), P(test|issue-linked ctl); D with all-fix controls drawn separately (seed `…:allfix`, the first study's primary construction, sign sec − ctl); D with the first study's S2 construction (all-fix draws filtered to issue refs); D on the primary with the v1 path rule and with path v2 without the inline check; D for OSV-`FIX`-typed cases and for non-merge cases;
- Rogan–Gladen corrected D; count of commits flipped 0→1 by the inline rule per arm;
- per-repo counts (commits, advisories listed/found, cases without an issue-linked control, drops of §3); realized SE vs the screen's 0.0169; label-gate Wilson CIs.

## 8. Wrong-reason risks and controls
1. Differential rule error (what sank the first study): label gate, inline-aware rule, v1/v2 descriptives.
2. Tests landing in separate commits: S1.
3. Control commits that are features or hidden security fixes: issue-linked primary, `SEC_MSG` exclusion. `ISSUE_REF` also matches squash-merge PR numbers "(#123)"; this applies to both the pool and cases' repos alike and is a known limitation.
4. Size: matched production-file bins. Time: ±180 days. Repo mix: within-repo matching, S3, S4.
5. Overlap with the first study: repo, alias and commit-level hold-out (§3).
6. Regression to the mean: the first-study effect was selected; SCREEN §4 plans for true D ≈ 0.04.
7. Survivorship of clonable repos: outcome-blind replacement; failures logged.

## 9. Already seen (disclosure)
- First study (OLD repos): its descriptive results G, S1, S2, P(test|sec)/P(test|ctl) and its label-gate post-mortem (miss classes: inline Rust `#[cfg(test)]`/`mod tests`, `*.unit.*` names; 3 security-arm misses, FN gap 0.115). These motivated rule v2 and the SE calibration.
- **The first study's run outputs are not on the box** (RESULTS.md, out/, labelling/labels.csv, labels_NOTES.md, REVIEW_RESULT.md, data/cloned_repos.json; repos/ holds only the first 46 clones and every file has mtime 2026-11-18 6:16 PM ET; LESSONS.md lacks the vfc post-mortem). The box appears restored from an earlier snapshot. So: (a) the numbers above are as relayed in Lead/Critic messages; (b) rule v2 was calibrated on synthetic reconstructions of the miss classes, not the actual packets; (c) disjointness uses the superset rule of §3, not cloned_repos.json.
- New sample: only OSV metadata and `git ls-remote HEAD` of the 900 frame repos. No clone, commit, diff or rate.
- Smoke: 30 synthetic local repos (`logs/smoke_go.log`: GO, D 0.298, inline flips 231, v1 rule D −0.010; `logs/smoke_kill.log`: KILL). Numbers meaningless beyond the known-answer check.
- Side finding: the first study's sample contained one repo twice under two names (facebook/react and react/react, positions 8 and 33, same HEAD). Not fixed there (frozen); avoided here.

## 10. Run (each phase once, in order). run.py takes `/workspace/lab/cpu.lock` itself (fcntl.flock on a read-only fd, blocking; never written or deleted) and renices to 19. Do not wrap in flock(1).
```
cd /workspace/lab/c_vfc_tests_confirm
OMP_NUM_THREADS=1 nohup nice -n 19 python3 run.py --clone   > logs/clone.stdout 2>&1 &   # then
OMP_NUM_THREADS=1 nohup nice -n 19 python3 run.py --extract > logs/extract.stdout 2>&1 &  # then labeller fills labelling/labels.csv, then
OMP_NUM_THREADS=1 nice -n 19 python3 run.py --score > logs/score.stdout 2>&1
```
Estimate: clone 45–90 min wall, 10–20 GB; extract 1–3 CPU-h; score < 5 min. Per-repo CPU seconds in `logs/repo_timing_*.csv`, items > 2× median flagged.

## 11. Data licenses
As the first study: OSV (GHSA CC-BY 4.0, PyPI/Go CC-BY 4.0, RustSec CC0); public GitHub code; only paths and the 120 packets' diffs are read by people. Internal only; nothing published or sent outside the lab.
<!-- HASH BLOCK -->
## SHA256 (body = text above this block; files as in PREREG.sha256), 2026-11-18 ET
- `PREREG.md#body`: `27abe3ecddbfa3e60c00f93969c6ff57a23a011e940a4f89ecdb0eb14ae30425`
- `common_confirm.py`: `ee780759a2d9bb62f5e9e19681eb0746d6c3713ae3a1fdd111144859467d050a`
- `decide.py`: `8b7e8dab1c508ed44c3a42b701ab069b8cbb3ee38f97a2148a4844f29c3f1013`
- `run.py`: `1203104f83da6d934be918a14696d1b776a50b9f58204f36aca700d1a4dd2d56`
- `sample_confirm.py`: `ef60262633b30973d13b632a791e782332cfa35f4ed9bc54d260c7872ee2c8d0`
- `power_confirm.py`: `7cbb5fe356700f02d72d83c95c62c0654fa830a834b9e84cee79352bc683960c`
- `test_decide.py`: `7d1bddfa950806aa7e5d740063f1c16bfa5fd484fb2ab76d00acb627b2f859a4`
- `test_common_confirm.py`: `e20f49bcc616c74eaf37bc1f87edce608fe2e44ba32dae4cea12c577f350489c`
- `test_sample_confirm.py`: `06f8bb12ef11b009df51df160578fd50bc437208e0c28f1edbcd10e702c9ee39`
- `LABELLING.md`: `6db274ef13d5560ddc858b58c48661083f194a3db9df70476647ec25c81c3562`
- `data/sample_order_confirm.json`: `98f0bc8806a4d1480c38a0df877b03a931cdc8d3b325e75515c011e043913c3a`
- `data/heads.json`: `b1b5c9ede7472c09bc4f47658677bc0dc4885589f7bb43e5b2259effead20838`
- `../c_vfc_tests/common.py`: `96e0aa77b9fe8bdbf668ed0c459d57a7008122d1bf3819c330faf1f6244e3772`
- `../c_vfc_tests/decide.py`: `d72c8c90e002483110b55d489a1328177beb533969c02dff2bbff369e91dbbdb`
- `../c_vfc_tests/data/sample_order.json`: `3c207c6df35e1bd7f5897f42e4ed20ce561faab8e6ae2197077eb0d85442f93f`
