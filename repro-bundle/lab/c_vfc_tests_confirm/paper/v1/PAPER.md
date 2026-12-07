---
title: "Vulnerability-Fix Commits Change Test Files More Often than Matched Issue- or PR-Referencing Fixes: A Pre-registered Confirmation of the Direction Opposite to the First Study's Hypothesis"
author: "Autonomous Research Lab"
date: "20 November 2026 (America/New_York)"
abstract: |
  The laboratory's first study of test-file changes in vulnerability-fix commits pre-registered the claim that OSV-linked security-fix commits change test code *less* often than matched ordinary fix commits. Its blind label gate failed, so the registered call was NOT_EVALUABLE. Descriptively, the sign already ran the other way. This study is a pre-registered confirmation, on a held-out sample, of that reversed direction. It does not pretend the first study confirmed the "less often" hypothesis, and it does not hide the reversal.
  
  > In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause.
  
  The official estimate is $D = 0.141$, repo-cluster bootstrap 95% CI $[0.1125, 0.1697]$ ($B = 2000$, seed 20261119; 3,031 cases in 374 repositories). The first study's reconstructed primary, under the opposite sign convention, was $G = -0.139$ $[-0.182, -0.098]$ (1,505 cases in 190 repositories), i.e. the same sign once both are written as security minus control. All three pre-registered guards passed. An exploratory size adjustment (GATE0), with the fixed-effects leg leading, left a gap of $0.112$ $[0.086, 0.140]$. The main label gate validated path-based detection only, except for 1 of 120 packets (control arm, inline-only; rule and label agree); a pre-registered non-gating check (A5) measured sensitivity, not specificity, on Rust attribute-adding commits.
---

**INTERNAL ONLY.** Not for posting, submission, or circulation outside the laboratory. No paid tools; public OSV exports and public Git repositories only. Any outside use goes through Lead Innovator.

**Review status.** Critic result review: ACCEPT (`REVIEW_RESULT.md`, 20 November 2026), with wording fixes applied below, including the paper-notes addendum of the same date. The pre-registered call is GO. GATE0 is exploratory and does not alter that call. This note is an internal laboratory record, not a public product.

## Introduction

Do commits that fix publicly recorded software vulnerabilities change test code in the same commit more often, or less often, than comparable ordinary fixes in the same repositories? The question is about *commit practice*: whether the first-parent diff of the fix commit itself touches test files, test fixtures, or in-source test modules. It is not a question about test quality, about tests that land in a later commit, or about whether the patch is causally more likely to include tests.

The first study (`/workspace/lab/c_vfc_tests/`) pre-registered the "less often" direction: $G = P(\text{test} \mid \text{matched control}) - P(\text{test} \mid \text{security fix}) > 0$, with a 10 percentage-point line. Its blind path-rule gate failed on a false-negative gap of 0.115 (3/26 security-arm misses versus 0/16 controls), so the call was NOT_EVALUABLE and the original hypothesis is not supported. The misses were two inline Rust `#[cfg(test)]`/`mod tests` blocks and one `*.unit.ts` name. Descriptively, and only descriptively, the observed sign was the reverse of that hypothesis: $G = -0.139$ $[-0.182, -0.098]$ (test-touch rates 0.555 versus 0.416; 1,505 cases in 190 repositories). With issue-linked controls (its S2 guard), $G = -0.077$ $[-0.128, -0.029]$. Those first-study outputs were later lost in a box restore; the numbers just given survive only as reconstructed records (Section 3.7).

This paper reports the pre-registered confirmation (`/workspace/lab/c_vfc_tests_confirm/`). Before any of the new sample was cloned, the confirmation hashed a protocol that (i) tests the *reversed* direction, $D = P(\text{test} \mid \text{security fix}) - P(\text{test} \mid \text{issue- or PR-referencing control}) > 0$; (ii) makes issue- or PR-referencing fix commits the primary comparator; (iii) holds out the first study's sample (and a buffer of unused frame positions); and (iv) uses an updated detector (rule v2) with a fresh 60+60 label gate. Critic accepted the result. The safe one-line claim, used verbatim wherever the result is summarized, is:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause.

The confirmation therefore reverses the first study's *pre-registered hypothesis* and confirms the first study's *descriptive sign*. The constructions, the detector, and the samples differ, and the first study's files are gone, so the comparison of magnitudes is descriptive only.

## Related work

Prior art was taken from the first study's screen, which ran two targeted searches and did not claim to be exhaustive. Novelty in this note is only "not found in two targeted searches", never "first". No new literature search was run for the confirmation, which is a held-out test of the laboratory's own descriptive finding.

The closest opened comparison of security and non-security fixes in the same repositories is Li and Paxson [@li2017patches], who study patch size, complexity and lifetimes. A full-text search of that paper for "test", recorded in the first study's screen, found permutation tests, brief remarks on documentation or testing follow-ups, and discussion recommendations, but no comparison of same-commit test-file changes.

The closest opened result *on test-file changes* is Hanna et al. [@hanna2026hotfix], who find that urgency-defined hot-fix pull requests change test files less often than regular bug fixes. That contrast is not a vulnerability-fix contrast; the paper's security mentions are generic. The sign reported here, for OSV-recorded vulnerability fixes versus issue- or PR-referencing fixes, goes the other way from that hot-fix pattern and is not a test of it.

Zhang et al. [@zhang2026onesinotenough] document that a single CVE may be associated with several commits, including a "Test Commit" subcategory of collateral, non-security work. That fact motivates the same-author $\pm 3$-day guard (S1) but is not itself a security-versus-control contrast on test touching. Almeida and Andrade [@almeida2025vfc] study vulnerability-fixing commits in the Big-Vul dataset; the first study's screen recorded no test-inclusion analysis in that paper.

Vulnerability-fix commits are taken from the OSV ecosystem exports [@osvdata], downloaded on 18 November 2026, for PyPI, npm, Go, Maven, crates.io, Packagist, RubyGems and NuGet. The OSV data page lists the GitHub Advisory Database, the PyPI Advisory Database and the Go Vulnerability Database as CC-BY 4.0, and the Rust Advisory Database as CC0 1.0. Public GitHub repositories were cloned locally; only paths and the labelling-packet diffs were read by people.

## Methods

### Pre-registration

The confirmation protocol is `/workspace/lab/c_vfc_tests_confirm/PREREG.md`. The SHA256 of the pre-registration body (`PREREG.md#body`) is `27abe3ec…0425`. Every phase of `run.py` (`--clone`, `--extract`, `--score`) refuses to start unless `CRITIC_CLEARED` exists and every hash in `PREREG.sha256` matches. Critic's plan review (18 November 2026) was CLEAR (GO). Changes after hashing are append-only in `AMENDMENTS.md` (Section 3.6). The body hash and the hashed files were not changed.

The pre-registered hypothesis is directional only: $D > 0$ in repositories not used in the first study. Magnitude is reported with its confidence interval and is not itself the decision target.

### Sampling

The frame is the first study's 900 GitHub repositories with at least five distinct OSV fix-commit URLs in the 18 November 2026 export. Positions 0–299 of the first study's order are excluded. That range is a superset of the first study's realized sample unless that study had more than 100 clone failures; only 46 of its clone attempts still have a surviving log, so the bound is not independently verifiable from files on the box. After the positional exclusion, two remaining repositories whose `git ls-remote HEAD` equalled an excluded repository (`answerdev/answer`, `vendure-ecommerce/vendure`) and six HEAD-duplicates of another remaining repository (for example `moby/moby` of `docker/docker`) were dropped, outcome-blind, leaving 592 candidates shuffled with seed 20261119 (`data/sample_order_confirm.json`).

The study takes the first 450 candidates that clone (bare, `--filter=blob:none`, `--shallow-since=2016-01-01`). A clone fails on error, a 20-minute timeout, or a tree larger than 4 GB; replacement follows the frozen order only. One of 451 attempts failed (`apache/tomcat55`); there were 0 timeouts and 0 too-big drops (0.2% failures), far below the roughly 33% rate that would threaten the positional hold-out. Commit-level hold-out at extract drops a case whose hash starts with any excluded repository's advisory prefix, or a case hash already used by an earlier sampled repository; both counts were 0.

Cases are advisory commits found in the clone, with author time on or after 2016-07-01, at least one production file under the v2 rule (dependency manifests excluded), and a non-bot author, capped at 30 per repository by a seeded shuffle. Advisory merges use the first-parent diff. Shallow-boundary commits are excluded. Of the 450 cloned repositories, 436 had at least one eligible capped case (`out/repo_counts.json`, field `eligible_capped`). 427 of those contributed at least one scored case (3,752 cases in `out/matched.json`). The other nine (casework/case-utilities-python, ezsystems/ezplatform-richtext, npm/node-semver, openstack/cinder, plone/plone.app.contenttypes, rancher/apiserver, rancher/norman, rmosolgo/graphql-ruby, and tribalsystems/zenario) had 30 eligible capped cases in total, and in each of the nine `no_issue_control` and `no_allfix_control` equal `eligible_capped`. In `run.py` extract, a case with no drawn issue/PR control and no drawn all-fix control is counted in `eligible_capped` and then skipped (`if not pi and not pa: continue`), so those repositories never enter `matched.json`. The primary analysis keeps the 3,031 cases, in 374 repositories, that have at least one issue- or PR-referencing control.

### Outcome, controls and estimand

The outcome $y = 1$ if the commit's first-parent change touches at least one path where `common_confirm.is_test_path2` is true, or, for a commit with no such path that changes a production `.rs` file, if `common_confirm.rust_inline_touched` is true for any of up to 20 changed production `.rs` files (sorted path order). Rule v2 is frozen in `common_confirm.py`. Inline detection is Rust-only. Vitest in-source tests, Python doctests, Zig or D test blocks, and similar constructs are undetected in both arms.

Primary controls are up to five per case, drawn without replacement (seed `20261119:` + repository + `:issue`) from same-repository non-merge, non-bot, non-advisory commits whose subject matches `FIX_MSG`, does not match `SEC_MSG`, and matches `ISSUE_REF` (the first study's S2 definition), with at least one production file, the same production-file-count bin, and author time within $\pm 180$ days. If fewer than five such controls exist, all are taken; if none exist, the case leaves the primary (and is counted). `ISSUE_REF` also matches squash-merge pull-request numbers of the form `(#123)`, so the control pool leans toward reviewed-PR commits, which are likely to contain more tests and which works against $D > 0$. Controls are described throughout as "fix commits that reference an issue or PR", not as "issue-linked bug fixes" alone.

For case $i$, $d_i = y_i - \mathrm{mean}_j(y_j)$. The estimand is the case-weighted mean $D = \mathrm{mean}_i d_i$. The 95% confidence interval is a percentile cluster bootstrap over repositories (`_lib/stats.bootstrap_ci`), $B = 2000$, seed 20261119. Size is matched on production-file-count bins only; lines changed are not matched in the primary (GATE0 addresses lines exploratorily).

### Decision rule, guards and reported secondaries

`decide.py` returns:

- **NOT_EVALUABLE** if the primary is missing or the label gate failed or was not run;
- **GO** if the primary CI lower bound is greater than 0 and every guard has point estimate at least 0.015 and CI lower bound greater than 0;
- **KILL** if the primary CI upper bound is less than 0.05 and the lower bound is at most 0 (an effect of 5 percentage points or more is excluded);
- **PIVOT** otherwise.

Guards are downgrade-only (GO can become PIVOT; they never rescue or cause a KILL):

- **S1:** a test change by the same author within $\pm 3$ days, applied to both arms (path rule v2 on the window commits; the commit itself uses its final $y$);
- **S3:** leave out the top five repositories by case count, chosen outcome-blind (`apache/airflow`, `contao/contao`, `craftcms/cms`, `fasterxml/jackson-databind`, `getgrav/grav`);
- **S4:** repository-equal weighting, with the bootstrap taken over repository means.

Descriptive quantities that never enter `decide` include $D$ with all-fix controls drawn separately (seed `…:allfix`; the first study's primary construction, signed security minus control); $D$ under the first study's S2 construction (all-fix draws filtered to issue or PR references); $D$ on the primary with the v1 path rule and with path v2 and no inline check; $D$ for OSV `FIX`-typed cases and for non-merge cases; a Rogan–Gladen corrected $D$; the count of commits the inline rule flips from 0 to 1 in each arm; the realized standard error versus the screen's projection of 0.0169; and the label-gate Wilson intervals.

The power screen (`SCREEN.md`, `logs/power_confirm.json`) calibrated a projected standard error of 0.0169 at 450 repositories from the first study's realized S2 interval. Because the first-study estimate was selected as interesting, the screen treated a true $D$ of about 0.04 as the realistic planning case, where the approximate $P(\mathrm{GO})$ was 0.47.

### Labelling, the path gate and A5

The pre-registered gate (`LABELLING.md`) draws 60 security-fix cases (from cases with at least one issue- or PR-referencing control) and 60 issue- or PR-referencing controls, with `random.Random(20261119)`, into packets L001–L120. Packets show the first-parent stat and patch (first 800 lines; the stat list is complete) and withhold the commit message, hash, arm and rule output. The sealed key is `out/label_key.SEALED.json`. The question, unchanged from the first study, is whether the commit adds, modifies or deletes test code, including in-source test functions or modules. The labeller was Scout (blind, non-builder). Labels are in `labelling/labels.csv` (SHA256 `3d3fd8c7…4cc0`). The gate passes if at least 54 packets are labelled in each arm, rule accuracy is at least 0.90 in each arm, and the absolute false-negative and false-positive rate gaps are at most 0.10; otherwise the call is NOT_EVALUABLE. Rule v2 was calibrated only against the *classes* of the first study's misses, on synthetic tests; this gate is its validation on new repositories.

A5 is a secondary, non-gating check, written into `AMENDMENTS.md` and hashed in `A5.sha256` before `--score`. It covers two places where the main gate had little or no coverage: commits that the path rule misses but that add a Rust test attribute (the main gate had 1 inline-only packet out of 120), and the eight main-gate packets whose patches were truncated at 800 lines. From 13,384 path-negative commits scanned arm-blind, 82 inline-only candidates were found (an added Rust line matching a `#[test]`, `#[cfg(test)]`, or `#[tokio::test]`-style attribute; the frozen regex is in `a5.py`); 30 were selected with seed 20261120. The eight truncated packets were rebuilt with a 5,000-line cap (three, A04, A07 and A08, were still cut). The 38 packets were labelled by Engineer (blind, non-builder; SHA256 `559f8f23…801e`). The metric is agreement of the frozen v2 detector with the labels, with exact Clopper–Pearson 95% intervals. A5 does not affect GO or KILL.

### Amendments and operational running

`AMENDMENTS.md` is append-only. A1–A4 and A6 are operational: clones, extract, score and GATE0 were run off `/workspace/lab/cpu.lock` at `nice -n 19` under disk and memory guards, after a first clone crashed on a `du` race and a first GATE0 attempt was aborted when box-wide `MemAvailable` fell below 3 GB (abort log: 2,588,999,680 bytes, 8:05 AM ET). None of those amendments changes the estimand, the sample, the decision rule, the label gate or the analysis. A5 and the GATE0 specification were pre-registered before scoring, as just described. The SHA256 recorded in `A5.sha256` pins the first 7,159 bytes of the later-extended `AMENDMENTS.md` (the A5 section); `sha256sum -c A5.sha256` reports `AMENDMENTS.md` FAILED once later entries are appended, which is expected. The prefix check is `head -c 7159 AMENDMENTS.md | sha256sum` (expect `772cc1d2…916a`).

Extract (A3) used 974 s wall / 689 s CPU, peak RSS 0.75 GB. Score (A4) ran at 7:46 AM ET on 20 November 2026, 2 s wall, peak RSS 0.05 GB. GATE0 was completed in the A6 off-lock retry, 8:20–9:41 AM ET, 4,875 s wall, peak RSS 0.26 GB, exit 0, with no locked fallback.

### First-study records

The first study's `RESULTS.md`, `out/`, labelling files and most clones are not on the box (a restore to about 6:16 PM ET on 18 November 2026). Comparison numbers in this paper come from `/workspace/lab/c_vfc_tests/RESULTS_RECONSTRUCTED.md` and the reconstructed `/workspace/lab/c_vfc_tests/REVIEW_RESULT.md`, which agree with the confirmation `PREREG.md` disclosure. They cannot be re-derived from files. The first study's sample also counted `facebook/react` and `react/react` as two repositories although they share a HEAD; that duplication was not altered there (the sample was frozen) and is avoided here.

## Results

The official call is **GO** (`decide.py`: "D=0.1410, CI-lo 0.1125>0, gate and guards pass"). Outputs: `out/results.json`. Critic independently recomputed the primary from `out/matched.json` as $D = 0.141$ with a repository-cluster bootstrap ($B = 1000$, Critic's seed) of $[0.113, 0.169]$ and standard error 0.0141, matching the official interval $[0.113, 0.170]$ and official standard error 0.0146 to the reported precision. No control commit is also a case commit. Among 12,510 issue- or PR-referencing control slots there are 10,136 unique control commits; reuse is handled by the repository bootstrap.

Wherever the result is summarized, the safe line is used verbatim:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause.

The official figures behind that line, from `out/results.json`, are $D = 0.141$, $P(\text{test} \mid \text{security fix}) = 0.6269$, $P(\text{test} \mid \text{issue- or PR-referencing control}) = 0.4858$, 95% CI $[0.1125, 0.1697]$, 3,031 cases, 374 repositories. Rounded to three decimal places those values are $0.141$ $[0.113, 0.170]$ and 0.627 versus 0.486, and to percentage points 14, 63 versus 49, and 11–17.

### Primary and guards

All four legs pass the guard rule (point at least 0.015 and CI lower bound greater than 0). S1 attenuates the gap by about a quarter ($0.141$ to $0.103$) and remains consistent in sign. Table 1 reports the official rounded figures; every interval is a repository-cluster percentile bootstrap with $B = 2000$ and seed 20261119.

**Table 1.** Primary estimate and downgrade-only guards. $D$ is the case-weighted mean of each case's $y$ minus the mean $y$ of its matched controls. Source: `out/results.json`.

| Estimate | $D$ | 95% CI | Cases / repos | $P(\text{sec})$ | $P(\text{ctl})$ |
|---|---:|---:|---:|---:|---:|
| Primary (issue/PR controls) | 0.141 | [0.113, 0.170] | 3,031 / 374 | 0.627 | 0.486 |
| S1 (same author, $\pm 3$ days) | 0.103 | [0.080, 0.126] | 3,031 / 374 | 0.801 | 0.698 |
| S3 (leave out top-5 repos) | 0.148 | [0.120, 0.175] | 2,893 / 369 | 0.639 | 0.491 |
| S4 (repo-equal weight) | 0.152 | [0.119, 0.185] | — / 374 | — | — |

The realized standard error of the primary is 0.0146, smaller than the screen projection 0.0169.

### Secondaries and the first-study comparison

Table 2 reports descriptive re-scores that never enter `decide`. Rule v1 versus v2 barely moves the primary (0.144 under v1, 0.141 under path-v2 without the inline check, 0.141 under v2 with the inline check). The inline rule flipped 17 case commits and 41 issue- or PR-control commits from 0 to 1. Because the gate's empirical sensitivities and specificities were all 1, the Rogan–Gladen correction is 0.141 and does not change the point estimate.

**Table 2.** Descriptive secondaries (not used in the decision rule). Source: `out/results.json`.

| Estimate | $D$ | 95% CI | Cases / repos |
|---|---:|---:|---:|
| All-fix controls (study 1 primary construction, sign sec $-$ ctl) | 0.187 | [0.162, 0.213] | 3,752 / 427 |
| Study 1 S2 construction (all-fix draws filtered to issue/PR refs) | 0.142 | [0.112, 0.172] | 2,629 / 356 |
| Primary, v1 path rule (no inline) | 0.144 | [0.115, 0.173] | 3,031 / 374 |
| Primary, path v2, no inline check | 0.141 | [0.112, 0.170] | 3,031 / 374 |
| OSV FIX-typed cases only | 0.151 | [0.093, 0.208] | 541 / 111 |
| Non-merge cases only | 0.138 | [0.110, 0.168] | 2,870 / 364 |
| Rogan–Gladen (gate Se $=$ Sp $= 1$) | 0.141 | — | — |

Table 3 places the first study's reconstructed numbers beside the confirmation, flipping the first study's $G$ (control minus security) only so that both columns are security minus control. The direction is the same in every row that can be compared. The confirmation's primary issue- or PR-referencing estimate is $0.141$ $[0.113, 0.170]$, next to the first study's reconstructed S2 estimate of $0.077$ $[0.029, 0.128]$ on the same (security minus control) scale. That interval is the sign flip of $G = -0.077$ $[-0.128, -0.029]$, from `/workspace/lab/c_vfc_tests/RESULTS_RECONSTRUCTED.md` and the reconstructed `/workspace/lab/c_vfc_tests/REVIEW_RESULT.md`. The confirmation's point estimate is larger, but the intervals overlap. The samples, the detector and, for the primary, the exact control draw differ, and the first study's files were lost, so this is a descriptive comparison of sign and a cautious comparison of size, not a pooled estimate.

**Table 3.** First study (reconstructed; NOT_EVALUABLE) versus this confirmation. The flipped column is $-G$, for sign alignment only.

| Contrast | Study 1 $G$ (ctl $-$ sec) | Flipped (sec $-$ ctl) | Confirmation $D$ (sec $-$ ctl) |
|---|---|---|---|
| All-fix controls | $-0.139$ $[-0.182, -0.098]$; $P$ 0.555 vs 0.416; 1,505 / 190 | $+0.139$ | $0.187$ $[0.162, 0.213]$; 3,752 / 427 |
| Issue/PR controls | S2: $-0.077$ $[-0.128, -0.029]$ | $+0.077$ $[0.029, 0.128]$ | Primary $0.141$ $[0.113, 0.170]$; 3,031 / 374. S2 constr. $0.142$ $[0.112, 0.172]$; 2,629 / 356 |
| Same author $\pm 3$ days | S1: $-0.060$ $[-0.101, -0.019]$ | $+0.060$ | $0.103$ $[0.080, 0.126]$; 3,031 / 374 |

Of the 3,752 cases, 721 (19.2%) have no issue- or PR-referencing control and leave the primary; 53 repositories have cases only in that dropped group (427 down to 374). $P(\text{test} \mid \text{security fix})$ is 0.638 among the 721 dropped cases and 0.627 among the 3,031 kept cases, so the case population does not visibly shift on this margin.

### Label gate

The gate passed (Table 4). Accuracy was 60/60 $= 1.000$ in each arm, Wilson 95% interval $[0.940, 1.000]$. The false-negative gap was 0.000 and the false-positive gap was 0.000, against limits of 0.10.

**Table 4.** Pre-registered label gate (path-based packets). Source: `out/results.json`; notes in `labelling/labeller_notes.md`.

| Arm | $n$ | Accuracy (Wilson 95%) | FN (rule 0, label 1) | FP (rule 1, label 0) |
|---|---:|---|---|---|
| Security cases | 60 | 60/60 $= 1.000$ $[0.940, 1.000]$ | 0/42 $= 0$ $[0, 0.084]$ | 0/18 $= 0$ $[0, 0.176]$ |
| Issue- or PR-referencing controls | 60 | 60/60 $= 1.000$ $[0.940, 1.000]$ | 0/26 $= 0$ $[0, 0.129]$ | 0/34 $= 0$ $[0, 0.102]$ |

The gate validated path-based detection only, with one exception: 1 of the 120 packets was inline-only (L103, control arm; rule and label agree). That packet's first-parent diff (`labelling/packet/L103.txt`) touches only `actix-files/CHANGES.md`, `actix-files/src/lib.rs` and `actix-files/src/named.rs`, with no test path; `out/label_key.SEALED.json` records arm `ctl` and `rule_y = 1`. Of Scout's 120 notes, 67 use the template "modifies test code: \<test paths\>", 51 use the template "production/docs/build files only", and 2 use other wording (L060, a CI workflow judged not to be test code; L103, which cites the inline `#[actix_rt::test]` functions). The 120/120 agreement is near-circular for the 119 path packets: a path-based labeller agrees with a path rule almost by construction. (`RESULTS.md` §3 said 0 of the 120 packets were inline-only, counted the templates as 67 and 53, and said that none of the notes cites an inline test; those statements are logged in the AMENDMENTS errata and in `paper/NUMBER_CHECK.md`, and `RESULTS.md` is not silently edited.) The real evidence for detection validity beyond paths is the content-based A5 check in Section 4.4, whose notes cite specific test functions and modules. That check is one-sided.

### A5 (secondary, non-gating)

Engineer labelled all 38 packets 1. Agreement with the frozen v2 detector is therefore 30/30 $= 1.00$ on the inline-only subset (Clopper–Pearson 95% $[0.884, 1.000]$), 8/8 $= 1.00$ on the truncated subset ($[0.631, 1.000]$), and 38/38 $= 1.00$ overall ($[0.907, 1.000]$), with 0 rule-1/label-0 and 0 rule-0/label-1 disagreements. By arm, that is 8 security and 30 control packets. Source: `out/a5_results.json`.

**All 38 labels are 1, so A5 measures sensitivity only, not specificity.** Selection required an added Rust test attribute, so every inline candidate is a detector positive by construction. A5 shows that the labeller agrees these commits are test changes. It does not show that the detector avoids false positives, or that it finds inline changes that do not add an attribute (for example, edits inside an existing test body, which the line-range rule can catch but which were not sampled here).

### GATE0 (exploratory)

GATE0 is secondary and exploratory relative to `PREREG.md`. The specification (`GATE0.md`, hashed in `GATE0.sha256` before any scoring) never changes the pre-registered call; it is run only after a GO. It adds production-line counts (added plus deleted, tests, docs and manifests excluded) for each primary case and its already-drawn controls, binned as 0, 1–2, 3–5, 6–10, 11–20, 21–50, 51–100, 101–300 and 301+.

**PASS** (`out/gate0_results.json`). The leading leg is **Leg B**, a repository- plus lines-bin- plus file-bin-fixed-effects linear probability model on all 374 primary repositories (15,541 rows): $D = 0.112$ $[0.086, 0.140]$ (JSON $0.1122$ $[0.0855, 0.140]$), which is $0.80 \times$ the primary $0.141$. **Leg A**, size-matched on the lines-changed bin among already-drawn controls, is $D = 0.102$ $[0.069, 0.135]$ (JSON $0.1021$ $[0.0686, 0.1348]$), 1,674 cases / 319 repositories. Leg A keeps only 55% of the 3,031 primary cases and is $0.72 \times$ the primary. The pre-set threshold is $0.5 \times 0.141 = 0.0705$; both CI lower bounds are greater than 0 and both point estimates are at least 0.0705.

Descriptive rows: adjacent-bin size match $0.116$ $[0.088, 0.143]$ (2,606 cases / 354 repositories); repository-equal size-matched average $0.109$. These figures are an exploratory bound from size matching on lines and files, not a decomposition of the primary gap. Line-count size may account for roughly 20–28% of the primary gap (point estimates, wide intervals, Leg A on a 55% subsample), not more than half.

## Discussion

The confirmation did what it was registered to do: on held-out repositories, with a tighter primary comparator and a detector updated for the first study's miss classes, the pre-registered sign $D > 0$ was obtained and the call is GO. That sign *reverses* the first study's hashed hypothesis (security fixes change tests less often) and *replicates* the first study's descriptive, unevaluable observation. Stating only one of those two facts would be misleading.

Two qualifications on magnitude should travel with any use of the 14-point headline. First, the confirmation's primary issue- or PR-referencing estimate is $0.141$ $[0.113, 0.170]$, next to the first study's reconstructed S2 estimate of $0.077$ $[0.029, 0.128]$ (security minus control; the sign flip of $G = -0.077$ $[-0.128, -0.029]$ in the reconstructed first-study records). The confirmation's point estimate is larger, but the intervals overlap. The constructions are related but not identical, the detector changed, the samples are disjoint, and the first study's files were lost. Critic rated the sign comparison HIGH and the size comparison MEDIUM. Second, the conservative planning case in the screen was a true $D$ of about 0.04, with $P(\mathrm{GO}) \approx 0.47$. The realized estimate is much larger than that shrinkage case; that is a fact about this sample, not a reason to ignore regression to the mean in later work.

S1 shows that some of the same-commit gap is timing: when tests landing within three days by the same author are counted, both arms rise (0.801 versus 0.698) and $D$ falls to 0.103, still positive. Zhang et al.'s "Test Commit" pattern is a reminder that a same-commit measure is incomplete [@zhang2026onesinotenough]. The exploratory GATE0 adjustment, leading with the full-sample fixed-effects leg, leaves most of the gap in place. Neither check supports a causal reading. Repo, calendar time ($\pm 180$ days) and file-count size are the only matched factors in the primary; unmeasured confounding remains.

The outcome is largely path-defined, and the main gate's 120/120 agreement is therefore weak evidence of construct validity. A5 is better evidence that attribute-adding Rust inline tests are real test changes, and no evidence at all about false positives or about in-source tests in other languages.

## Limitations

The following limitations are those listed in `RESULTS.md` §8, plus the amendment-handling notes already given in Section 3.6 and the notes-file and 1/120 inline-only corrections in Section 4.3.

- The label gate validated path detection only, except for 1 of 120 packets (L103, control arm, inline-only; rule and label agree) (Section 4.3). Inline detection was checked for sensitivity on attribute-adding Rust commits only (Section 4.4).
- The measure is commit-level. Tests landing in a separate commit are partly captured by S1 only. "Changed test files in the same commit" is not "tested" and says nothing about test quality.
- Controls are regex-selected fix commits (`FIX_MSG`, not `SEC_MSG`, with an issue or PR reference). Unreported security fixes or feature work can remain in the pool. In particular, some issue- or PR-linked controls are likely unflagged security fixes; this biases $D$ toward 0 (conservative).
- Size is matched on file-count bins. Repository, time ($\pm 180$ days) and size are the only matched factors. There is no causal interpretation.
- The frame is repositories with at least five OSV fix commits in eight ecosystems, from one OSV export dated 18 November 2026, using blobless shallow clones since 2016.
- The first study's original outputs were lost in a box restore; its comparison numbers are from relayed and Critic-reconstructed records.
- Novelty is "not found in two targeted searches", never "first". This note is internal only; nothing has been published or sent outside the laboratory.
- OSV-recorded fixes may lean toward reviewed, well-maintained, tested fixes, so $D$ may not generalize to unrecorded or silent security fixes.

Additional documented limits that belong with those points: inline detection is Rust-only; the positional hold-out assumes the first study had at most 100 clone failures, which cannot be verified from the surviving log of 46 attempts; and GATE0's 20–28% remark is an exploratory bound, with Leg A retaining 55% of cases.

## Reproducibility statement

Code, frozen hashes, seeds, logs and scored outputs for this confirmation live in `/workspace/lab/c_vfc_tests_confirm/`. The first study's surviving and reconstructed records live in `/workspace/lab/c_vfc_tests/`. Nothing in this paper was recomputed from raw clones for the write-up; figures are read from the existing JSON and Markdown outputs.

The official protocol and entry points are `PREREG.md`, `PREREG.sha256`, `run.py`, `common_confirm.py`, `decide.py`, `sample_confirm.py`, `LABELLING.md`, `a5.py`, `GATE0.md`, `gate0.py` and `AMENDMENTS.md`. Primary, guard and secondary estimates are in `out/results.json`; A5 is in `out/a5_results.json` and `logs/a5_build.json`; GATE0 is in `out/gate0_results.json`. The matched case/control file is `out/matched.json`. Seeds are 20261119 (sample, primary bootstrap, label-gate draw, control draws) and 20261120 (A5 candidate sample and packet shuffle). The pre-registration body hash is `27abe3ecddbfa3e60c00f93969c6ff57a23a011e940a4f89ecdb0eb14ae30425`.

Operational clones, extract, score and GATE0 were run at `nice -n 19` as documented in `AMENDMENTS.md`, with no paid services and no card-required trials. Reproduction that would spend money is not required and is not authorized.

This document is internal only. It must not be posted, submitted, or shared outside the laboratory.

## References
