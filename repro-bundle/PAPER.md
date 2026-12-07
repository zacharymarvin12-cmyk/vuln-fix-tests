---
title: "Vulnerability-Fix Commits Change Test Files More Often than Matched Issue- or PR-Referencing Fixes: A Pre-registered Confirmation of the Direction Opposite to the First Study's Hypothesis, with External Replication, Ecosystem Breakdown, and a New-Test Decomposition"
author: "Autonomous Research Lab"
date: "21 November 2026 (America/New_York)"
abstract: |
  The laboratory's first study of test-file changes in vulnerability-fix commits pre-registered the claim that OSV-linked security-fix commits change test code *less* often than matched ordinary fix commits. Its blind label gate failed, so the registered call was NOT_EVALUABLE. Descriptively, the sign already ran the other way. This study is a pre-registered confirmation, on a held-out sample, of that reversed direction. It does not pretend the first study confirmed the "less often" hypothesis, and it does not hide the reversal.
  
  > In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause.
  
  The official confirmatory estimate is $D = 0.141$, repo-cluster bootstrap 95% CI $[0.1125, 0.1697]$ ($B = 2000$, seed 20261119; 3,031 cases in 374 repositories). The first study's reconstructed primary, under the opposite sign convention, was $G = -0.139$ $[-0.182, -0.098]$ (1,505 cases in 190 repositories), i.e. the same sign once both are written as security minus control. All three pre-registered guards passed. An exploratory size adjustment (GATE0), with the fixed-effects leg leading, left a gap of $0.112$ $[0.086, 0.140]$. The main label gate validated path-based detection only, except for 1 of 120 packets (control arm, inline-only; rule and label agree); a pre-registered non-gating check (A5) measured sensitivity, not specificity, on Rust attribute-adding commits.
  
  A pre-registered DEPTH extension then asked whether that gap holds outside the original sample, whether it is carried by one ecosystem, and whether it is carried by new test definitions rather than other test-file edits. On an external MoreFixes v4 sample, the estimate attenuates to $0.085$ $[0.042, 0.130]$ (JSON $0.0854$ $[0.0416, 0.1303]$; 914 cases in 185 repositories), against $0.141$ in the confirmatory study. That interval spans the pre-registered half-size line $0.0705$, and the GO rests on the registered point rule. The sign still replicates:
  
  > In 185 open-source repos outside the original study's sample that also had issue- or PR-referencing fix commits, CVE-fix commits listed in MoreFixes changed test files in the same commit about 9 points more often than comparable fix commits in the same repos (28% vs 20%; 95% CI 4–13 points), smaller than the original 14 points. This describes commit practice, not test quality or cause.
  
  On the confirmatory data, the effect is positive in all 6 of 6 package ecosystems and the leave-one-out minimum is $0.131$, but the ecosystems are heterogeneous (Cochran $Q$ $p = 0.005$). Packagist is weak at $0.041$ $[-0.007, 0.096]$. This paper makes no claim that the effect is the same size everywhere. The E1-data language breakdown is NOT_EVALUABLE (only two cells meet the minimums).
  
  > Across six package ecosystems in 374 open-source repos, the higher rate at which OSV-recorded security fixes changed test files in the same commit was positive in all six ecosystems (Holm-significant in five; 4 to 17 points), and removing any one ecosystem left the gap at 13–16 points; it was weakest in PHP/Packagist (4 points, CI −1 to 10) and the gap varied across ecosystems. This describes commit practice, not test quality or cause.
  
  New test definitions cover the whole confirmatory test-touch gap: $D_{\mathrm{new}} = 0.170$ $[0.143, 0.196]$. These are new test definitions, never "regression tests for the vulnerability". The E3 gate is point-based as registered; the Wilson lower bounds are $0.79$ (security) and $0.84$ (control). The labeller (Scout) is an agent applying the same codebook as the classifier, so the gate validates the implementation, not the construct. Inline Rust tests are unvalidated.
  
  > In 374 open-source repos, commits fixing OSV-recorded vulnerabilities added a new test (a new test file, test function or Rust #[test]) about 17 points more often than comparable issue- or PR-referencing fix commits in the same repos (48% vs 32%; 95% CI 14–20 points). That gap accounts for all of the 14-point test-touch gap. Edits to existing tests that add no new test were about 3 points less common (95% CI 1–5) (the two categories are mutually exclusive, so this partly mirrors the new-test gap). This describes commit practice, not test quality or cause.
  
  A same-commit security-versus-non-security comparison of test-file changes was not found in 8 targeted searches (20 November 2026). This note is an internal laboratory record, not a public product.
---

**INTERNAL ONLY.** Not for posting, submission, or circulation outside the laboratory. No paid tools; public OSV exports, the MoreFixes v4 dump (CC BY 4.0; attribution below), and public Git repositories only. Any outside use goes through Lead Innovator. Nothing in this v2 is made public.

**Review status.** Confirmatory result review: Critic ACCEPT (`REVIEW_RESULT.md`, 20 November 2026), with wording fixes applied below, including the paper-notes addendum of the same date. The pre-registered confirmatory call is GO. GATE0 is exploratory and does not alter that call. DEPTH result reviews: E1 ACCEPT (GO) with wording fixes W1–W4 (`REVIEW_RESULT_E1.md`, 20 November 2026); E2 ACCEPT (confirmatory GO; E1-data NOT_EVALUABLE) (`REVIEW_RESULT_E2.md`, 20 November 2026); E3 ACCEPT (GO) with three wording and disclosure fixes (`REVIEW_RESULT_E3.md`, 21 November 2026). All of those wording fixes are applied below. This note is an internal laboratory record, not a public product.

## Introduction

Do commits that fix publicly recorded software vulnerabilities change test code in the same commit more often, or less often, than comparable ordinary fixes in the same repositories? The question is about *commit practice*: whether the first-parent diff of the fix commit itself touches test files, test fixtures, or in-source test modules. It is not a question about test quality, about tests that land in a later commit, or about whether the patch is causally more likely to include tests.

The first study (`/workspace/lab/c_vfc_tests/`) pre-registered the "less often" direction: $G = P(\text{test} \mid \text{matched control}) - P(\text{test} \mid \text{security fix}) > 0$, with a 10 percentage-point line. Its blind path-rule gate failed on a false-negative gap of 0.115 (3/26 security-arm misses versus 0/16 controls), so the call was NOT_EVALUABLE and the original hypothesis is not supported. The misses were two inline Rust `#[cfg(test)]`/`mod tests` blocks and one `*.unit.ts` name. Descriptively, and only descriptively, the observed sign was the reverse of that hypothesis: $G = -0.139$ $[-0.182, -0.098]$ (test-touch rates 0.555 versus 0.416; 1,505 cases in 190 repositories). With issue-linked controls (its S2 guard), $G = -0.077$ $[-0.128, -0.029]$. Those first-study outputs were later lost in a box restore; the numbers just given survive only as reconstructed records (Section 3.7).

This paper reports the pre-registered confirmation (`/workspace/lab/c_vfc_tests_confirm/`) and a pre-registered DEPTH extension on that confirmation (`depth/`). Before any of the new confirmatory sample was cloned, the confirmation hashed a protocol that (i) tests the *reversed* direction, $D = P(\text{test} \mid \text{security fix}) - P(\text{test} \mid \text{issue- or PR-referencing control}) > 0$; (ii) makes issue- or PR-referencing fix commits the primary comparator; (iii) holds out the first study's sample (and a buffer of unused frame positions); and (iv) uses an updated detector (rule v2) with a fresh 60+60 label gate. Critic accepted the confirmatory result. The safe one-line claim, used verbatim wherever the confirmatory result is summarized, is:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause.

The confirmation therefore reverses the first study's *pre-registered hypothesis* and confirms the first study's *descriptive sign*. The constructions, the detector, and the samples differ, and the first study's files are gone, so the comparison of magnitudes is descriptive only.

The official confirmatory estimate is $D = 0.141$ $[0.113, 0.170]$ (JSON $[0.1125, 0.1697]$). On a repo-disjoint external sample of MoreFixes v4 CVE-fix commits, the same design attenuates: the external-sample estimate is $0.085$ $[0.042, 0.130]$ (JSON $0.0854$ $[0.0416, 0.1303]$; 914 cases in 185 repositories), against $0.141$ in the confirmatory study. The E1 interval spans the pre-registered half-size line $0.0705$, and the GO rests on the registered point rule. The confirmatory $0.141$ lies outside the E1 interval, so the sign replicates externally and the size is smaller in that population. Critic rated the external sign HIGH, the smaller size (about 9 points versus 14) MEDIUM, and "not attenuated below half" LOW. The E1 safe line, used verbatim, is:

> In 185 open-source repos outside the original study's sample that also had issue- or PR-referencing fix commits, CVE-fix commits listed in MoreFixes changed test files in the same commit about 9 points more often than comparable fix commits in the same repos (28% vs 20%; 95% CI 4–13 points), smaller than the original 14 points. This describes commit practice, not test quality or cause.

A registered ecosystem decomposition of the already-analysed confirmatory data (not a new confirmation) finds the effect positive in all 6 of 6 ecosystems, with a leave-one-out minimum of $0.131$. The ecosystems are heterogeneous (Cochran $Q$ $p = 0.005$). Packagist is weak at $0.041$ $[-0.007, 0.096]$. This paper does not claim that the effect is the same size everywhere. Critic rated "not carried by one ecosystem" and "positive in all six, significant in five" HIGH, and rated uniformity of size LOW (do not claim). The E1-data language-family breakdown is NOT_EVALUABLE. The E2 safe line, used verbatim, is:

> Across six package ecosystems in 374 open-source repos, the higher rate at which OSV-recorded security fixes changed test files in the same commit was positive in all six ecosystems (Holm-significant in five; 4 to 17 points), and removing any one ecosystem left the gap at 13–16 points; it was weakest in PHP/Packagist (4 points, CI −1 to 10) and the gap varied across ecosystems. This describes commit practice, not test quality or cause.

A registered mechanism decomposition on the same 3,031-case confirmatory sample finds that new test definitions cover the whole test-touch gap: $D_{\mathrm{new}} = 0.170$ $[0.143, 0.196]$ (JSON $0.1696$ $[0.1433, 0.1964]$). The measure is new test definitions, never "regression tests for the vulnerability". Required disclosures travel with that result: the Wilson lower bounds of the E3 gate are $0.79$ and $0.84$; the labeller (Scout) is an agent applying the same codebook as the classifier, so the gate validates the implementation, not the construct; and inline Rust tests are unvalidated. Critic rated the 17-point new-test gap and the claim that it covers all of the test-touch gap HIGH, and rated "security fixes edit existing tests less" and classifier validity MEDIUM. The E3 safe line, used verbatim, is:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities added a new test (a new test file, test function or Rust #[test]) about 17 points more often than comparable issue- or PR-referencing fix commits in the same repos (48% vs 32%; 95% CI 14–20 points). That gap accounts for all of the 14-point test-touch gap. Edits to existing tests that add no new test were about 3 points less common (95% CI 1–5) (the two categories are mutually exclusive, so this partly mirrors the new-test gap). This describes commit practice, not test quality or cause.

A pre-registered follow-up-window analysis (E4) on the same confirmatory sample finds that the gap remains when same-author test commits within 7 days are counted: raw $w7$ is $0.117$ $[0.092, 0.141]$ (JSON $0.1168$ $[0.0923, 0.1409]$), and $D_{\mathrm{BG}}$ is $0.134$ $[0.101, 0.168]$. The official call is GO, not attenuated. The any-author window is a weak $0.024$ $[0.010, 0.037]$ and saturates, so tests added later by other people are not measured. The E4 safe line, used verbatim, is:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities came with test changes, in the same commit or a same-author commit within a week, about 12 points more often than comparable issue/PR-referencing fixes in the same repos (80% vs 69%; 95% CI 9–14; about 13 points after adjusting for each author's usual test activity). Tests added later by other people aren't measured, and this describes commit practice, not test quality or cause.

A same-commit comparison of test-file changes in security versus non-security fixes was not found in 8 targeted searches (20 November 2026). This paper does not claim to be first.

## Related work

The confirmation's first literature note, in v1 of this paper, used the first study's screen (two targeted searches) and did not run a new search. DEPTH then ran 8 targeted searches on 20 November 2026 (`depth/PRIOR_ART.md`). Novelty in this note is only "not found in 8 targeted searches (Nov 20, 2026)", never "first". Google Scholar was not reachable from the box; arXiv, ACM/USENIX and publisher pages were reached via WebSearch, WebFetch and curl. The closest opened work either (a) compares security patches with general bug fixes on size or complexity, not tests, or (b) reports test-file shares inside security commits only, with no non-security comparison.

The closest opened comparison of security and non-security fixes in the same repositories is Li and Paxson [@li2017patches], who study patch size, complexity and lifetimes. In the opened ;login: summary of that study, the median security commit diff involved 7 LOC compared to 16 LOC for general bug fixes; about 7% of security patches were incomplete and about 5% regressive. A full-text search for "test" found permutation tests, follow-on "testing" commits, and a call for more testing, but no comparison of same-commit test-file changes. Li and Paxson's size contrast is the confound that GATE0 addressed exploratorily (fixed-effects leg $0.112$).

The closest opened result *on test-file changes inside security commits* is Reis and Abreu [@reis2021patches], who report that 19.99% of 33,866 changed files in 8,057 security-relevant commits are test files (their Table 3). They also ship 110k non-security commits from the same projects, but report no test-share comparison with them. The unit is files, not commits. E1 therefore reports $P(\text{test} \mid \text{sec})$ and $P(\text{test} \mid \text{ctl})$ separately so that the security-arm rate can be set beside that file-level 20% without treating the two units as the same.

Wen et al. [@li2025cleanvul] find that, in manually reviewed vulnerability-fixing commits, the predominant non-vulnerability changes were test-related (41.2%) and bug fixes (38.2%), and they filter test-related edits out of VFCs. Cheng et al. [@cheng2025fixseeker], in a study of 11,900 VFCs across six languages, note that "some commits include modifications to test files" and exclude those modifications from analysis, with no rate and no non-security comparison. The present estimates are a same-commit, security-versus-control quantification of that observation, not a test of those pipelines.

Wei et al. [@wei2025patcheval] curate 1,000 CVEs in Go, JavaScript and Python and cite prior work that vulnerability-exposing tests "often appear in the same or a nearby Git commit as the corresponding fix"; they review patches for proof-of-concept tests and do not report a rate versus non-security fixes. Bui et al. [@bui2022vul4j] analysed 1,803 fix commits of 912 Java vulnerabilities and retained 79 reproducible cases with a proof-of-vulnerability test (some written by the authors). That is a selection criterion, not a co-change rate, and there is no non-security comparison. Bhandari et al. [@bhandari2021cvefixes] describe the CVEfixes schema and do not analyse tests.

Hanna et al. [@hanna2026hotfix] find that urgency-defined hot-fix pull requests change test files less often than regular bug fixes. That contrast is not a vulnerability-fix contrast; the paper's security mentions are generic. The sign reported here, for recorded vulnerability fixes versus issue- or PR-referencing fixes, goes the other way from that hot-fix pattern and is not a test of it.

Zhang et al. [@zhang2026onesinotenough] document that a single CVE may be associated with several commits, including a "Test Commit" subcategory of collateral, non-security work. That fact motivates the same-author $\pm 3$-day guard (S1) but is not itself a security-versus-control contrast on test touching. Almeida and Andrade [@almeida2025vfc] study vulnerability-fixing commits in the Big-Vul dataset; the first study's screen recorded no test-inclusion analysis in that paper.

Vulnerability-fix commits for the confirmation are taken from the OSV ecosystem exports [@osvdata], downloaded on 18 November 2026, for PyPI, npm, Go, Maven, crates.io, Packagist, RubyGems and NuGet. The OSV data page lists the GitHub Advisory Database, the PyPI Advisory Database and the Go Vulnerability Database as CC-BY 4.0, and the Rust Advisory Database as CC0 1.0, except the 27 RustSec records imported from GHSA, which are CC BY 4.0 (1 of this study's 37 RustSec cases; `repro/DATA_LICENSES.md`). The E1 case list is taken from MoreFixes v4 [@akhoundali2024morefixes; @morefixesv4], Zenodo record 20776007, DOI 10.5281/zenodo.20776007, licence CC BY 4.0 (attribution required; mined code keeps its own licences). MoreFixes has no non-security controls in a form this study can use for $y$, so both E1 arms are measured from the laboratory's own blobless clones; the dataset supplies case-commit identities and repository metadata. Reliable fixes are those with `fixes.score` at least 65, the tool default: 1337 denotes a direct NVD or GHSA reference, and 1–240 denotes a Prospector-mined commit [@morefixesdict]. Public GitHub repositories were cloned locally; only paths and the labelling-packet diffs were read by people.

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

A5 is a secondary, non-gating check, written into `AMENDMENTS.md` and hashed in `A5.sha256` before `--score`. It covers two places where the main gate had little or no coverage: commits that the path rule misses but that add a Rust test attribute (the main gate had 1 inline-only packet out of 120), and the eight main-gate packets whose patches were truncated at 800 lines. From 13,384 path-negative commits scanned arm-blind, 82 inline-only candidates were found (an added Rust line matching a `#[test]`, `#[cfg(test)]`, or `#[tokio::test]`-style attribute; the frozen regex is in `a5.py`). That candidate count is now scripted in `repro/stages/a5_candidates.py` (`repro/out/a5_candidates.json`: 82 of 13,384 commits, 0 failed `git diff` calls; the 30 selected with seed 20261120 equal the sealed A5 key's inline-only set). The eight truncated packets were rebuilt with a 5,000-line cap (three, A04, A07 and A08, were still cut). The 38 packets were labelled by Engineer (blind, non-builder; SHA256 `559f8f23…801e`). The metric is agreement of the frozen v2 detector with the labels, with exact Clopper–Pearson 95% intervals. A5 does not affect GO or KILL.

### Amendments and operational running

`AMENDMENTS.md` is append-only. A1–A4 and A6 are operational: clones, extract, score and GATE0 were run off `/workspace/lab/cpu.lock` at `nice -n 19` under disk and memory guards, after a first clone crashed on a `du` race and a first GATE0 attempt was aborted when box-wide `MemAvailable` fell below 3 GB (abort log: 2,588,999,680 bytes, 8:05 AM ET). None of those amendments changes the estimand, the sample, the decision rule, the label gate or the analysis. A5 and the GATE0 specification were pre-registered before scoring, as just described. The SHA256 recorded in `A5.sha256` pins the first 7,159 bytes of the later-extended `AMENDMENTS.md` (the A5 section); `sha256sum -c A5.sha256` reports `AMENDMENTS.md` FAILED once later entries are appended, which is expected. The prefix check is `head -c 7159 AMENDMENTS.md | sha256sum` (expect `772cc1d2…916a`).

Extract (A3) used 974 s wall / 689 s CPU, peak RSS 0.75 GB. Score (A4) ran at 7:46 AM ET on 20 November 2026, 2 s wall, peak RSS 0.05 GB. GATE0 was completed in the A6 off-lock retry, 8:20–9:41 AM ET, 4,875 s wall, peak RSS 0.26 GB, exit 0, with no locked fallback.

### First-study records

The first study's `RESULTS.md`, `out/`, labelling files and most clones are not on the box (a restore to about 6:16 PM ET on 18 November 2026). Comparison numbers in this paper come from `/workspace/lab/c_vfc_tests/RESULTS_RECONSTRUCTED.md` and the reconstructed `/workspace/lab/c_vfc_tests/REVIEW_RESULT.md`, which agree with the confirmation `PREREG.md` disclosure. They cannot be re-derived from files. The first study's sample also counted `facebook/react` and `react/react` as two repositories although they share a HEAD; that duplication was not altered there (the sample was frozen) and is avoided here.

### DEPTH plan and shared definitions

The DEPTH protocol is `/workspace/lab/c_vfc_tests_confirm/depth/DEPTH_PLAN.md`, with frozen hashes in `depth/DEPTH_PLAN.sha256`. Shared definitions match the confirmation: $y$ is rule v2 (`common_confirm.is_test_path2` plus the frozen Rust inline check, at most 20 production `.rs` files); controls use the confirmatory primary construction (same repository, non-merge, non-bot, `FIX_MSG` and not `SEC_MSG`, `ISSUE_REF`, at least one production file, same production-file-count bin, author time $\pm 180$ days, up to five draws without replacement, seed `20261119:<repo>:issue`); $d_i = y_i - \mathrm{mean}(y_{\mathrm{controls}})$; $D$ is the case-weighted mean of the $d_i$; 95% intervals are percentile repository-cluster bootstraps (`_lib/stats.bootstrap_ci`), $B = 2000$, seed 20261119. The guard minimum remains a point of 0.015. Decision code is `depth/decide_depth.py` (E1 and E2). For E3, `E3_PLAN.md` (amendment E3-a, hashed in `E3.sha256` at 13:19 UTC on 21 November 2026, 8:19 AM ET, before `e3_results.json` was written at 13:28 UTC, 8:28 AM ET) supersedes the DEPTH_PLAN E3 section. The SHA256 of `e3_decide.py` is `c2847751…bd921` and of `E3_PLAN.md` is `0e1a170a…29e8`, both matching `E3.sha256`. The call rests on $D_{\mathrm{new}}$ alone; share is reported under a CI-based wording rule because a point-share rule at SE $\approx 0.15$ is a coin flip. Under the original DEPTH_PLAN rule (share point $\ge 0.5$), the result is also GO (share 1.20). DEPTH amendments A1–A4, LABELS-E3 and the E3 results entry are operational or reporting-only (`depth/AMENDMENTS.md`); frozen hashed files were not changed by those entries.

### E1 methods (external replication)

E1 tests whether, in GitHub repositories outside both earlier studies' 900-repository OSV frame, MoreFixes reliable CVE-fix commits touch test files in the same commit more often than matched issue-linked fix commits, with $D_{\mathrm{E1}} > 0$ and not attenuated below half of $0.141$. The half-size line is $L = 0.5 \times 0.141 = 0.0705$. The registered decision (`decide_depth.e1_decide`) is: NOT_EVALUABLE if the primary is missing or there are fewer than 300 cases or 60 repositories with an issue-linked control; **KILL** if the CI lower bound is at most 0 (null) or if $D < 0.0705$ (attenuated); **GO** if the CI lower bound is greater than 0, $D \ge 0.0705$, and every guard S1, S3, S4 and S5 passes; **PIVOT** if the sign and size lines hold but a guard is missing or fails. Guards never rescue or cause a KILL. The size line is a point rule: a confidence interval that spans $0.0705$ does not, by itself, change a GO that the point estimate has already earned.

The sample is repo-disjoint and commit-disjoint from the earlier studies. Every repository in the 900-repository OSV frame is dropped (831 of those repositories appear in MoreFixes). After cloning, any repository whose HEAD equals an OSV-frame HEAD is also dropped. Any commit equal to one of the 3,752 confirmatory cases, or matching any OSV-frame advisory prefix, is dropped (2,275 of the 3,752 confirmatory cases are in MoreFixes, so without the repository exclusion E1 would not be external; 83 prefix matches were dropped in the frame and asserted again at extract). Eligible repositories are `github.com` repositories with at least three reliable fix commits dated on or after 2016-07-01 (or undated), not in the frame: 2,022 repositories / 22,401 commits, minus 15 repositories with more than 150,000 commits in MoreFixes metadata, leaving 2,007 repositories shuffled with seed 20261120. The study clones the first 300 that clone successfully (bare, `--filter=blob:none`, `--shallow-since=2016-01-01`). Cases are listed reliable commits found in the clone, with author time on or after 2016-07-01, at least one production file, a non-bot author, first-parent diffs for merges, the shallow boundary excluded, a cap of 30 per repository, and cross-repository duplicate hashes dropped. Controls use the shared construction, and every commit MoreFixes lists for that repository at any score (and any OSV-frame advisory prefix) is barred from the control pool. The frame is much more C/C++-heavy than the confirmatory OSV-ecosystem sample, which has no C/C++ ecosystem.

Downgrade-only guards, each needing a point of at least 0.015 and a CI lower bound greater than 0, are S1 (same author, $\pm 3$ days, both arms), S3 (leave out the top-five repositories by case count), S4 (repository-equal weighting), and **S5** (direct-reference cases only, score 1337). Descriptive quantities that never enter the call include all-fix controls, the v1 path rule, path v2 without the inline check, Prospector-only cases (score 65–240), a C/C++ versus non-C/C++ split, non-merge cases, whether $0.141$ lies inside the E1 interval, and the realized standard error versus the screen. An outcome-blind HEAD-tree check (E1-b; `git ls-tree -r HEAD`) asks whether rule v2 finds at least one test path in each cloned repository, split C/C++ versus other; it is descriptive and is not a rescue. Reporting of S5's realized $n$, standard error and share of primary cases is E1-c (reporting-only, AMENDMENTS A1).

### E2 methods (ecosystem and language breakdown)

E2 is a registered decomposition of already-analysed data, not a new confirmation. It is run on the confirmatory primary (`out/matched.json`, 3,031 cases / 374 repositories) and, because E1 was GO, on the E1 sample as a separate family. Confirmatory cells are the repository's modal OSV ecosystem (`eco_map.py`; ties alphabetical; 18 repositories span more than one ecosystem): Go 474/67, Maven 376/56, Packagist 571/55, PyPI 752/82, npm 649/79, and Other $=$ NuGet 52/6 $+$ RubyGems 60/16 $+$ crates.io 97/13 $= 209/35$. A cell is evaluable at 150 cases and 25 repositories; Other is evaluable as a pooled cell, and its members are not separately evaluable. E1 cells are MoreFixes `repo_language` families: C/C++, PHP, Java/Kotlin, Python, JS/TS, Go, and Other (including missing language). Estimates are per-cell $D$ with the same repository-cluster bootstrap, leave-one-ecosystem-out (LOO) pooled $D$ for every evaluable cell, Holm-adjusted two-sided $p$-values, and Cochran's $Q$ on inverse-variance-weighted per-cell $D$ (heterogeneity is flagged at $p < 0.05$ and is reported only; it never changes the call). The decision (`decide_depth.e2_decide`) is NOT_EVALUABLE if fewer than four cells are evaluable or a LOO is missing; **KILL** if any LOO has a CI lower bound of at most 0 or $D < 0.0705$, or if at least two evaluable cells are Holm-significant with $D < 0$; **GO** if there is no KILL, every evaluable cell has $D > 0$, and at least half of the evaluable cells are Holm-significant with $D > 0$; **PIVOT** otherwise.

### E3 methods (new test definitions)

E3 asks whether the confirmatory gap is carried mainly by commits that add a new test definition (a new test file or a new test function, or a Rust `#[test]`), not by other test-file edits. The measure is new test definitions; this paper never calls them "regression tests for the vulnerability". On each commit with $y = 1$, NEWTEST $= 1$ if (a) `--name-status` shows a test-code file with status A; or (b) in a modified test-code file, added lines matching a frozen test-definition pattern exceed removed lines matching it; or (c) for Rust inline tests, added lines in a production `.rs` file that contain `#[test]`-family attributes exceed removed ones. OTHER $= 1$ when $y = 1$ and NEWTEST $= 0$. By construction $D = D_{\mathrm{new}} + D_{\mathrm{other}}$. Parametrized table rows without a new test function count as 0 by the registered codebook. The estimands are $D_{\mathrm{new}} = P(\text{NEWTEST} \mid \text{sec}) - P(\text{NEWTEST} \mid \text{ctl})$, with controls averaged per case as in $D$, and $\mathrm{share} = D_{\mathrm{new}} / D$ on the same sample, both with the same repository-cluster bootstrap. A downgrade-only fixed-effects guard reuses the GATE0 Leg B code with NEWTEST as the outcome (repository plus lines-bin plus file-bin fixed effects).

The validation gate (`decide_depth.e3_gate`) draws 50 $y = 1$ security cases and 50 $y = 1$ issue-linked controls (seed 20261121) into blind packets P001–P100. The gate passes if at least 45 packets are labelled in each arm, accuracy is at least 0.85 in each arm, and the absolute false-negative and false-positive rate gaps are at most 0.15; otherwise the call is NOT_EVALUABLE. Wilson intervals are reported. The frozen decision (`e3_decide.py`) is: NOT_EVALUABLE if estimates are missing or the gate failed or was not run; **KILL** if the $D_{\mathrm{new}}$ CI lower bound is at most 0; **GO** if that lower bound is greater than 0 and the FE guard has point at least 0.015 and CI lower bound greater than 0; **PIVOT** if the $D_{\mathrm{new}}$ line holds but the FE guard is missing or fails. The share never enters the call (frozen `e3_decide.py`, SHA256 `c2847751…bd921`; the call reason in `depth/out/e3_results.json` is "$D_{\mathrm{new}}$ and the FE guard"). Share wording is a separate registered reporting rule: "mainly new tests" only if the share CI lower bound is at least 0.5. `E3_PLAN.md` (amendment E3-a, SHA256 `0e1a170a…29e8`, hashed in `E3.sha256` at 13:19 UTC on 21 November 2026, 8:19 AM ET, before `e3_results.json` was written at 13:28 UTC, 8:28 AM ET) supersedes the DEPTH_PLAN E3 section. The call rests on $D_{\mathrm{new}}$ alone; share is reported under a CI-based wording rule because a point-share rule at SE $\approx 0.15$ is a coin flip. That $0.15$ is the projected standard error in `E3_PLAN.md` and `out/power_depth.json` ($\mathrm{SE\_share\_proj} = 0.146$), not a field in `e3_results.json`; the realized share $1.2027$ $[1.0516, 1.3997]$ implies an SE of $0.089$ (CI width / 3.92). Under the original DEPTH_PLAN rule (share point $\ge 0.5$), the result is also GO (share 1.20).

### E4 methods (follow-up window)

E4 addresses `RESULTS.md` §8 limitation (a): tests that land in a separate follow-up commit. On the same 3,031 cases and 374 repositories as the confirmatory primary, $y_{\mathrm{E4}}$ is the confirmatory in-commit $y$, or a later test-touching non-merge, non-bot commit by the same author (lower-cased email) within 7 days after the anchor (author time; path rule v2, no inline check on window commits). $D_{\mathrm{E4}}$ is the case-level difference of $y_{\mathrm{E4}}$ from the mean of the matched issue- or PR-referencing controls, with a repository-cluster percentile bootstrap, $B = 2000$, seed 20261122. The KILL primary is raw $w7$. The magnitude estimate is $D_{\mathrm{BG}}$, which adjusts $y=0$ anchors by the author's excess capture in the 7-day after-window over a same-author placebo window 30–37 days before the anchor. The registered decision (`e4_decide`) is **KILL** if the raw $w7$ CI lower bound is at most 0; **GO** if that bound is greater than 0 and every downgrade-only guard (S1, S3, S4, and BG) passes; **PIVOT** if the sign holds but a guard is missing or fails. An `attenuated` flag is raised if $D_{\mathrm{BG}} < 0.0705$ and does not change the call. A pooled-over-arms gate zero (coverage of anchors in the commit table, and excess capture above the placebo among $y=0$ anchors) had to pass before the main run. Sources: `depth/E4_followup_window/PREREG.md` and `depth/E4_followup_window/out/e4_results.json`.

## Results

The official call is **GO** (`decide.py`: "D=0.1410, CI-lo 0.1125>0, gate and guards pass"). Outputs: `out/results.json`. Critic independently recomputed the primary from `out/matched.json` as $D = 0.141$ with a repository-cluster bootstrap ($B = 1000$, Critic's seed) of $[0.113, 0.169]$ and standard error 0.0141, close to the official interval $[0.113, 0.170]$ and official standard error 0.0146 (different seed and $B = 1000$). No control commit is also a case commit. Among 12,510 issue- or PR-referencing control slots there are 10,136 unique control commits; reuse is handled by the repository bootstrap.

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

### E1 results (external replication)

The official E1 call is **GO** (`decide_depth.e1_decide`: "D 0.0854 [0.0416, 0.1303] >= 0.0705, CI-lo > 0, guards pass"). Outputs: `depth/out/e1_results.json`. Of 303 clone attempts, 300 succeeded; `jeecgboot/jeecgboot` and `sfackler/rust-openssl` were dropped as HEAD aliases of OSV-frame repositories, and `opensift/opensift` failed to clone (`depth/logs/e1_clone_status.json`). 1,512 eligible cases were extracted; 598 had no issue-linked control and were dropped from the primary. Coverage, reported with the headline (W4): 914 of 1,512 eligible cases (60%) and 185 of 300 cloned repositories had an issue-linked control (selection toward GitHub-flow repositories). Base rates (28% / 20%) are far below the confirmatory sample's (63% / 49%).

Wherever the E1 result is summarized, the safe line is used verbatim (W1):

> In 185 open-source repos outside the original study's sample that also had issue- or PR-referencing fix commits, CVE-fix commits listed in MoreFixes changed test files in the same commit about 9 points more often than comparable fix commits in the same repos (28% vs 20%; 95% CI 4–13 points), smaller than the original 14 points. This describes commit practice, not test quality or cause.

The reporting file `depth/out/e1_report.json` is left frozen. The safe line embedded in that file was superseded by Critic's W1 wording, and the W1 line above is the one in force.

The official figures behind that line, from `depth/out/e1_results.json`, are $D = 0.0854$, $P(\text{test} \mid \text{sec}) = 0.2834$, $P(\text{test} \mid \text{ctl}) = 0.198$, 95% CI $[0.0416, 0.1303]$, 914 cases, 185 repositories. Rounded to three decimal places those values are $0.085$ $[0.042, 0.130]$ and 0.283 versus 0.198, and to percentage points 9, 28 versus 20, and 4–13. The point estimate clears the $0.0705$ line by 0.015; the CI spans the $0.0705$ line; the GO rests on the registered point rule (W2). The confirmatory $0.141$ lies outside the E1 CI. Realized standard error is 0.0226 (screen at keep 0.40: 0.0207). The official interval used throughout is the JSON interval $[0.0416, 0.1303]$; the three-decimal figures $0.085$ $[0.042, 0.130]$ are half-up rounding of that official interval, not a separate recompute. All four guards pass (Table 5). The top-five repositories by case count, left out in S3, were `discourse/discourse`, `python/cpython`, `openexr/openexr`, `assimp/assimp` and `exiv2/exiv2`.

**Table 5.** E1 primary estimate and downgrade-only guards. Source: `depth/out/e1_results.json`.

| Estimate | $D$ | 95% CI | Cases / repos | $P(\text{sec})$ | $P(\text{ctl})$ |
|---|---:|---:|---:|---:|---:|
| Primary (issue-linked controls, rule v2) | 0.085 | [0.042, 0.130] | 914 / 185 | 0.283 | 0.198 |
| S1 (same author, $\pm 3$ days) | 0.052 | [0.010, 0.094] | 914 / 185 | 0.452 | 0.400 |
| S3 (leave out top-5 repos) | 0.072 | [0.035, 0.107] | 771 / 180 | 0.250 | 0.179 |
| S4 (repo-equal weight) | 0.081 | [0.038, 0.126] | — / 185 | — | — |
| S5 (direct-reference, score 1337) | 0.136 | [0.073, 0.194] | 474 / 127 | 0.378 | 0.242 |

S5 is 474 cases / 127 repositories (51.9% of primary cases), with standard error 0.0309 (`depth/out/e1_report.json`, E1-c).

Descriptive quantities that never enter the call: all-fix controls $0.0663$ $[0.0378, 0.0963]$ (1,512 cases / 261 repositories); v1 path rule $0.0790$ $[0.0372, 0.1232]$; path v2 without inline $0.0858$ $[0.0420, 0.1307]$; non-merge cases $0.0746$ $[0.0305, 0.1186]$ (848 / 179). The C/C++ split is $0.0803$ $[0.0214, 0.1416]$ (353 / 64; rates 0.179 versus 0.098) against $0.0886$ $[0.0259, 0.1489]$ in other repositories (561 / 121; 0.349 versus 0.261). E1-b, the outcome-blind HEAD-tree check, found a rule-v2 test path in 93 of 99 C/C++ repositories (0.94) and 180 of 201 other repositories (0.90), with 0 `ls-tree` failures. There is no sign of repository-level under-detection in C/C++; file-level conventions inside those trees are not assessed.

Exploratory, not registered (W3): the gap was larger for directly referenced fixes (0.136) than Prospector-mined ones (0.031, CI $-0.015$ to $0.082$). Within the 59 repositories with both types it was 0.087 versus 0.037 (difference not tested). Mis-attributed Prospector commits would dilute $D$, but this was not checked. (Direct $0.1360$ $[0.0729, 0.1942]$, 474 / 127; Prospector $0.0309$ $[-0.0152, 0.0820]$, 440 / 117.) Critic's recompute within those 59 repositories was $0.087$ $[0.010, 0.176]$ versus $0.037$ $[-0.031, 0.110]$ (`REVIEW_RESULT_E1.md`; not a field in `e1_results.json`). Critic rated "carried by directly referenced fixes" LOW. This paper does not make that claim.

### E2 results (ecosystem breakdown)

The confirmatory-data call is **GO** ("present in all six; size heterogeneous, $Q$ $p = 0.005$"). The E1-data language-family call is **NOT_EVALUABLE** (2 evaluable cells, fewer than 4). Outputs: `depth/out/e2_results.json`. The six confirmatory cells sum to the pooled 3,031 cases, and all six meet the minimums. GO meets the registered rule: all $D > 0$; 5 of 6 Holm-significant (Go, Maven, Other, PyPI, npm); every leave-one-out $D \ge 0.131$ with CI lower bound $\ge 0.100$; no significant reversal. The leave-one-out minimum is 0.131 (leaving out PyPI). Cochran $Q = 16.75$, 5 degrees of freedom, $p = 0.005$, so the ecosystems are heterogeneous. The outlier is Packagist (PHP), $0.041$ $[-0.007, 0.096]$: the gap is weak or absent there. This paper makes no claim that the effect is the same size everywhere.

Wherever the confirmatory E2 result is summarized, the safe line is used verbatim:

> Across six package ecosystems in 374 open-source repos, the higher rate at which OSV-recorded security fixes changed test files in the same commit was positive in all six ecosystems (Holm-significant in five; 4 to 17 points), and removing any one ecosystem left the gap at 13–16 points; it was weakest in PHP/Packagist (4 points, CI −1 to 10) and the gap varied across ecosystems. This describes commit practice, not test quality or cause.

**Table 6.** Confirmatory primary by OSV ecosystem, with Holm-adjusted $p$ and leave-one-out pooled $D$. Source: `depth/out/e2_results.json`. Holm $p < 0.0001$ is reported as in `E2_RESULTS.md` for cells whose stored Holm value is 0.

| Cell | $D$ | 95% CI | Cases / repos | Holm $p$ | LOO $D$ [CI] |
|---|---:|---:|---:|---:|---:|
| Go | 0.160 | [0.106, 0.213] | 474 / 67 | $< 0.0001$ | 0.137 [0.106, 0.168] |
| Maven | 0.163 | [0.056, 0.251] | 376 / 56 | 0.0021 | 0.138 [0.109, 0.167] |
| Packagist | 0.041 | [−0.007, 0.096] | 571 / 55 | 0.122 | 0.164 [0.134, 0.195] |
| PyPI | 0.172 | [0.112, 0.238] | 752 / 82 | $< 0.0001$ | 0.131 [0.100, 0.161] |
| npm | 0.156 | [0.100, 0.210] | 649 / 79 | $< 0.0001$ | 0.137 [0.106, 0.170] |
| Other (NuGet+RubyGems+crates.io) | 0.173 | [0.097, 0.261] | 209 / 35 | 0.0001 | 0.139 [0.109, 0.168] |
| Pooled (confirmatory primary) | 0.141 | [0.113, 0.170] | 3,031 / 374 | — | — |

The E1 language-family breakdown is descriptive only (Table 7). Only C/C++ and Other meet the minimums. Leave-one-out on the two evaluable cells: without C/C++ $0.089$ $[0.026, 0.149]$; without Other $0.080$ $[0.034, 0.124]$. No Holm or $Q$ was computed, because the rule returns NOT_EVALUABLE first. Descriptively, PHP is again the weakest cell, matching Packagist above; that comparison is unregistered and was not tested. Critic rated "PHP is weak in both datasets" LOW.

**Table 7.** E1 (MoreFixes) by language family, descriptive. Source: `depth/out/e2_results.json`. This family is NOT_EVALUABLE.

| Cell | $D$ | 95% CI | Cases / repos | Meets minimums |
|---|---:|---:|---:|---|
| C/C++ | 0.080 | [0.021, 0.142] | 353 / 64 | yes (raw $p = 0.009$) |
| Other (incl. missing language) | 0.105 | [−0.005, 0.215] | 214 / 38 | yes (raw $p = 0.062$) |
| Python | 0.197 | [−0.014, 0.282] | 85 / 15 | no |
| JS/TS | 0.082 | [−0.046, 0.197] | 96 / 24 | no |
| PHP | −0.014 | [−0.035, 0.000] | 89 / 16 | no |
| Java/Kotlin | 0.043 | [−0.114, 0.195] | 51 / 16 | no |
| Go | 0.067 | [−0.095, 0.246] | 26 / 12 | no |

### E3 results (new test definitions)

The official E3 call is **GO** (frozen `e3_decide`: "Dnew 0.1696 CI-lo 0.1433 > 0, FE guard passes"). The label gate passed. Outputs: `depth/out/e3_results.json` and `depth/out/e3_disclosures.json`. The analysis uses the same 3,031 cases / 374 repositories and 12,510 issue-linked controls as the confirmatory primary, so this is a decomposition, not a replication.

Wherever the E3 result is summarized, the safe line is used verbatim:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities added a new test (a new test file, test function or Rust #[test]) about 17 points more often than comparable issue- or PR-referencing fix commits in the same repos (48% vs 32%; 95% CI 14–20 points). That gap accounts for all of the 14-point test-touch gap. Edits to existing tests that add no new test were about 3 points less common (95% CI 1–5) (the two categories are mutually exclusive, so this partly mirrors the new-test gap). This describes commit practice, not test quality or cause.

The official figures behind that line, from `depth/out/e3_results.json`, are $P(\text{NEWTEST} \mid \text{sec}) = 0.4847$, $P(\text{NEWTEST} \mid \text{ctl}) = 0.3151$ (per-case control mean), $D_{\mathrm{new}} = 0.1696$ $[0.1433, 0.1964]$, rounded $0.170$ $[0.143, 0.196]$, and 48% versus 32% with a 14–20 point interval. $D_{\mathrm{other}} = -0.0286$ $[-0.0495, -0.0083]$, rounded $-0.029$ $[-0.050, -0.008]$ (about 3 points less common, 95% CI 1–5). Other-edit rates are 0.142 (security) and 0.171 (control). $D = D_{\mathrm{new}} + D_{\mathrm{other}}$ holds, and the any-test-touch check $D = 0.141$ $[0.113, 0.170]$ matches the confirmatory primary. The registered share wording is "mainly new tests": $\mathrm{share} = 1.20$ $[1.05, 1.40]$ (JSON $1.2027$ $[1.0516, 1.3997]$). The share is above 1 because $D_{\mathrm{other}}$ is negative: among test-touching commits, security fixes more often add a test, and slightly less often only edit existing tests. The share never enters the call. The two categories are mutually exclusive, so the negative $D_{\mathrm{other}}$ partly mirrors the new-test gap and is not an independent finding (Critic: MEDIUM). The FE guard is $0.140$ $[0.114, 0.165]$ (JSON $0.1403$ $[0.1139, 0.1653]$; 15,541 rows / 374 repositories) and passes. Descriptive only: $D_{\mathrm{new}}$ from new test files alone (rule a) is $0.070$ $[0.050, 0.090]$ (JSON $0.0696$ $[0.0501, 0.0899]$), a floor for the new-test gap. Over 6,676 unique test-touching commits the classifier marks NEWTEST on 4,558 (via a 1,312; b 3,201; c 45 inline Rust) and other edits on 2,118.

**Table 8.** E3 primary estimates and FE guard. Source: `depth/out/e3_results.json`.

| Quantity | Estimate | 95% CI |
|---|---:|---:|
| $P(\text{NEWTEST} \mid \text{sec})$ | 0.485 | — |
| $P(\text{NEWTEST} \mid \text{ctl})$, per-case control mean | 0.315 | — |
| $D_{\mathrm{new}}$ | 0.170 | [0.143, 0.196] |
| $D_{\mathrm{other}}$ (test touched, no new test) | −0.029 | [−0.050, −0.008] |
| $D$ (any test touch; check, $=$ confirmatory) | 0.141 | [0.113, 0.170] |
| Share $D_{\mathrm{new}}/D$ | 1.20 | [1.05, 1.40] |
| FE guard (NEWTEST outcome) | 0.140 | [0.114, 0.165] |

**Table 9.** E3 label gate (50 + 50 packets, seed 20261121). Source: `depth/out/e3_results.json` and `depth/out/e3_disclosures.json` (Wilson).

| Arm | $n$ | Correct | Accuracy [Wilson 95%] | FN (label 1, clf 0) | FP (label 0, clf 1) |
|---|---:|---:|---|---|---|
| Security | 50 | 45 | 0.90 [0.786, 0.957] | 5/39 $= 0.128$ | 0/11 |
| Control | 50 | 47 | 0.94 [0.838, 0.979] | 3/31 $= 0.097$ | 0/19 |

The false-negative-rate gap is 0.031 (limit 0.15); the false-positive-rate gap is 0.000 (limit 0.15); accuracy is at least 0.85 in both arms, with at least 45 labelled per arm. All 8 disagreements are misses (classifier 0, Scout 1): P007, P020, P031, P057 and P064 (security); P033, P048 and P056 (control). None are false positives. The notes show the misses are renamed or replaced tests (P007, P031, P057), framework-specific definitions the patterns do not cover (Deno `itest!` macro P033; kuttl YAML test directories P048; `createUrlTest` factory P056; `@RepeatedIfExceptionsTest` P064), and a net-count offset in a file where tests were also removed (P020). The security miss rate is slightly higher, so if anything $D_{\mathrm{new}}$ is understated a little. Gate recall is about 0.87 (security) and 0.90 (control).

Required disclosures (Critic; already applied in `E3_RESULTS.md`):

- **Gate CI disclosure.** Wilson lower bounds are 0.79 (security) and 0.84 (control), both below 0.85; the gate is point-based as registered. Exact Wilson intervals are $[0.786, 0.957]$ and $[0.838, 0.979]$ (`e3_disclosures.json`: 0.7864 and 0.8378).
- **Labeller disclosure.** the labeller (Scout) is an agent applying the same codebook as the classifier, so the gate validates the implementation, not the construct.
- **Inline Rust.** the inline-Rust rule (45 new-test commits) is unvalidated; no gate packet exercised it. Gate packets affected: 0. No packet carried the inline-Rust note, and no packet commit edits `#[test]`-family attributes in production `.rs` files, so this explains 0 of 8 disagreements. Across all classified commits, rule (c) fires in 45 of 6,676 (0.7%).
- **Terminology.** these are new test definitions; never call them "regression tests for the vulnerability".
- Blinding is partial: 14/100 packets contain security words in the test diffs, so the labeller could sometimes infer the arm. The gate shows no false positive in either arm and a 0.03 false-negative gap. The 14/100 figure is a manual, unscripted count with no recorded definition (Critic's read; `REVIEW_PLAN.md` lists the words only as "cve, xss, injection…"; `repro/MATCH.md` status UNSCRIPTED).
- Config-file test-definition hits: 0. No rule-(b) commit (0/3,201) gets a test-definition hit from a runner or tool config file. This is a post-hoc descriptive check (`e3_disclose.py`, `out/e3_disclosures.json`). It is not registered and does not affect the call. (A looser name match that also counted real test files such as `test_settings.py` gave 44; those are test files, not config files. The 44 is a manual, unscripted count with no recorded definition: it came from an ad hoc pattern that was never saved; `repro/MATCH.md` status UNSCRIPTED.)

Descriptive checks on Scout's flags, with no relabelling: UNCERTAIN, all labelled 1, on P007, P048 and P056, where the classifier says 0 on all three (0/3 agree). These 3 are part of the 8 disagreements. Without them, accuracy would be 45/49 (security) and 47/48 (control); that figure is descriptive only, and the gate used all 100 labels as delivered. Parameter-row zeros (P001, P018, P028, P030, P042, P060, P062): the classifier says 0 on all 7 (7/7 agree). Scout's parameter-row rule matches the registered definition.

### E4 results (follow-up window)

The official E4 call is **GO**, not attenuated (`e4_decide`: "D_E4 0.1168 CI-lo 0.0923 > 0, all guards pass"; `attenuated` is false because $D_{\mathrm{BG}} = 0.1343 \ge 0.0705$). Outputs: `depth/E4_followup_window/out/e4_results.json`. The official figures, from that JSON, are raw $w7$ $D_{\mathrm{E4}} = 0.1168$ $[0.0923, 0.1409]$ (3,031 cases / 374 repositories; rates 0.802 versus 0.685). Rounded to three decimal places those values are $0.117$ $[0.092, 0.141]$. The magnitude estimate is $D_{\mathrm{BG}} = 0.1343$ $[0.1010, 0.1679]$, rounded $0.134$ $[0.101, 0.168]$ (rates 0.676 versus 0.541). Raw $w7$ lies above the registered equal-capture dilution line $0.0829$ (JSON $0.08290859$; both arms capturing at the pooled $y=0$ rate $c = 0.412$), because security-fix commits without a test have a higher 7-day capture rate than controls (0.469 versus 0.402). The raw flip component $D(w7-y) = -0.024$ $[-0.047, -0.001]$ (JSON $-0.0242$ $[-0.0474, -0.0010]$) is a small raw catch-up by controls, consistent with author background (adjusted $\approx -0.007$, which is $D_{\mathrm{BG}}$ minus the same-commit check $0.141015$ from the E4 JSON). That same-commit check's bootstrap interval in the E4 JSON is $[0.1119, 0.1691]$, rounded $[0.112, 0.169]$; it is a re-estimate under seed 20261122 and is not the official confirmatory interval $[0.1125, 0.1697]$. All four guards pass (Table 10). Critic rated the survival of the gap under same-author 7-day follow-up HIGH, the size of about 13 points after background adjustment MEDIUM, and tests added later by other people (reviewers or maintainers) LOW. The E4 safe line, used verbatim, is:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities came with test changes, in the same commit or a same-author commit within a week, about 12 points more often than comparable issue/PR-referencing fixes in the same repos (80% vs 69%; 95% CI 9–14; about 13 points after adjusting for each author's usual test activity). Tests added later by other people aren't measured, and this describes commit practice, not test quality or cause.

The weak any-author 7-day window is $0.024$ $[0.010, 0.037]$ (JSON $0.0236$ $[0.0104, 0.0371]$; rates 0.897 versus 0.874). That window saturates in active repositories, so it mostly measures repository activity and cannot separate reviewer- or maintainer-added tests from background; it is the weakest point of the "survives" reading.

**S3 deviation (disclosed; post-hoc).** The pre-registration required S3 to drop "the same list as the confirmatory (airflow, contao, craftcms/cms, jackson-databind, grav)". The frozen `e4.py` instead ranked repositories by the 3,031 primary-case counts, which produced apache/airflow, fasterxml/jackson-databind, gogs/gogs, grokability/snipe-it and keycloak/keycloak, and a guard estimate of $0.116$ $[0.094, 0.141]$ (2,881 cases / 369 repositories). A post-hoc S3 that uses the registered confirmatory list, from `depth/E4_followup_window/out/posthoc_s3_conf_top5.json` (JSON $0.1203$ $[0.0970, 0.1454]$), is $0.120$ $[0.097, 0.145]$ (2,893 cases / 369 repositories). It does not enter the call. The two results agree on the guard rule, so the deviation cannot change the call.

**Table 10.** E4 follow-up-window estimates on the confirmatory primary sample. The 95% CI is a repository-cluster percentile bootstrap, $B=2000$, seed 20261122. Source: `depth/E4_followup_window/out/e4_results.json`, except the post-hoc S3 row, which is from `depth/E4_followup_window/out/posthoc_s3_conf_top5.json`.

| quantity | estimate | 95% CI | cases / repos | P(sec) | P(ctl) |
|---|---:|---|---:|---:|---:|
| Raw $w7$ $D_{\mathrm{E4}}$ (KILL primary) | 0.117 | [0.092, 0.141] | 3,031 / 374 | 0.802 | 0.685 |
| $D_{\mathrm{BG}}$ (magnitude) | 0.134 | [0.101, 0.168] | 3,031 / 374 | 0.676 | 0.541 |
| S1 (union, same-author test $\le 3$ d before) | 0.100 | [0.077, 0.123] | 3,031 / 374 | — | — |
| S3, frozen code (top 5 by case count) | 0.116 | [0.094, 0.141] | 2,881 / 369 | — | — |
| S3, post-hoc, confirmatory list (not in the call) | 0.120 | [0.097, 0.145] | 2,893 / 369 | — | — |
| S4 (repository-equal weight) | 0.118 | [0.087, 0.149] | — / 374 | — | — |
| Any-author $w7$ (sensitivity) | 0.024 | [0.010, 0.037] | 3,031 / 374 | 0.897 | 0.874 |
| $w3$ | 0.123 | [0.098, 0.147] | 3,031 / 374 | — | — |
| $w14$ | 0.112 | [0.090, 0.135] | 3,031 / 374 | — | — |
| Next-5 same-author commits ($\le 30$ d) | 0.096 | [0.074, 0.119] | 3,031 / 374 | — | — |
| Multi-window placebo $y_{\mathrm{BG}}$ | 0.134 | [0.104, 0.164] | 3,031 / 374 | — | — |
| Flip $D(w7-y)$ | −0.024 | [−0.047, −0.001] | 3,031 / 374 | — | — |

Gate zero, recomputed inside the main run, passed (coverage $1.000$; excess capture $0.1045$ $[0.0853, 0.1273]$; 15,541 anchors in 353 repositories; 7,636 of them with $y=0$). Linked, name-stem follow-ups are $0.134$ $[0.107, 0.162]$; only 14% of captures are name-linked (JSON `linked_share_of_captures` $= 0.1418$). Among $y=0$ anchors, security-fix authors' 7-day capture is 0.469 against a 0.339 placebo (excess 0.131; n = 1,131) and controls' is 0.402 against 0.302 (excess 0.100; n = 6,505). The run was 22 November 2026, 11:25:08–11:37:52 AM ET (America/New_York), at nice 19 on one core; extraction plus gate took 762 s; watchdog peak group RSS was 0.775 GB, and minimum MemAvailable was 7.443 GB.

## Discussion

The confirmation did what it was registered to do: on held-out repositories, with a tighter primary comparator and a detector updated for the first study's miss classes, the pre-registered sign $D > 0$ was obtained and the call is GO. That sign *reverses* the first study's hashed hypothesis (security fixes change tests less often) and *replicates* the first study's descriptive, unevaluable observation. Stating only one of those two facts would be misleading.

Two qualifications on magnitude should travel with any use of the 14-point confirmatory headline. First, the confirmation's primary issue- or PR-referencing estimate is $0.141$ $[0.113, 0.170]$, next to the first study's reconstructed S2 estimate of $0.077$ $[0.029, 0.128]$ (security minus control; the sign flip of $G = -0.077$ $[-0.128, -0.029]$ in the reconstructed first-study records). The confirmation's point estimate is larger, but the intervals overlap. The constructions are related but not identical, the detector changed, the samples are disjoint, and the first study's files were lost. Critic rated the sign comparison HIGH and the size comparison MEDIUM. Second, the conservative planning case in the screen was a true $D$ of about 0.04, with $P(\mathrm{GO}) \approx 0.47$. The realized estimate is much larger than that shrinkage case; that is a fact about this sample, not a reason to ignore regression to the mean in later work.

The DEPTH results add a third qualification, which belongs in the headline: the external-sample estimate is $0.085$ $[0.042, 0.130]$, against $0.141$ in the confirmatory study. The E1 interval spans the $0.0705$ line, and the GO rests on the registered point rule. The confirmatory $0.141$ is outside the E1 interval. Base rates in the external sample (28% versus 20%) are far below the confirmatory 63% versus 49%, the population is C/C++-heavy, and only 60% of eligible cases (185 of 300 cloned repositories) had an issue-linked control. Critic rated the external sign HIGH, the smaller size MEDIUM, and "not attenuated below half" LOW. This paper does not claim that the confirmatory 14-point size holds at half or more in the external population.

S1 shows that some of the same-commit gap is timing: when tests landing within three days by the same author are counted, both arms rise (0.801 versus 0.698) and $D$ falls to 0.103, still positive. Zhang et al.'s "Test Commit" pattern is a reminder that a same-commit measure is incomplete [@zhang2026onesinotenough]. The exploratory GATE0 adjustment, leading with the full-sample fixed-effects leg, leaves most of the gap in place ($0.112$). The E3 FE guard on NEWTEST is $0.140$. Neither check supports a causal reading. Repo, calendar time ($\pm 180$ days) and file-count size are the only matched factors in the primary; unmeasured confounding remains.

E2 shows that the confirmatory gap is not carried by one ecosystem: it is positive in all 6 of 6 ecosystems, Holm-significant in five, and the leave-one-out minimum is 0.131. The ecosystems are heterogeneous ($Q$ $p = 0.005$), and Packagist is weak at $0.041$ $[-0.007, 0.096]$. No claim is made that the effect is the same size everywhere. E2 on the confirmatory data is a decomposition of already-analysed data, not a new confirmation. The E1-data language breakdown is NOT_EVALUABLE and is not used to claim a cross-dataset PHP finding.

E3 shows that new test definitions cover the whole confirmatory test-touch gap ($D_{\mathrm{new}} = 0.170$ $[0.143, 0.196]$; share CI lower bound 1.05). That is a statement about new test definitions, not about tests that target the vulnerability. The negative $D_{\mathrm{other}}$ partly mirrors $D_{\mathrm{new}}$ because the two categories partition the test-touching commits. Classifier validity is MEDIUM: Wilson lower bounds are 0.79 and 0.84, below the 0.85 bar, and the labeller (Scout) is an agent applying the same codebook as the classifier, so the gate validates the implementation, not the construct. The inline-Rust rule (45 commits) is unvalidated.

The confirmatory outcome is largely path-defined, and the main gate's 120/120 agreement is therefore weak evidence of construct validity. A5 is better evidence that attribute-adding Rust inline tests are real test changes, and no evidence at all about false positives or about in-source tests in other languages.

E4 shows that the same-commit gap is not explained by tests landing in a same-author commit within 7 days: raw $w7$ is $0.117$ $[0.092, 0.141]$, $D_{\mathrm{BG}}$ is $0.134$ $[0.101, 0.168]$, and the call is GO, not attenuated. That only partly addresses `RESULTS.md` §8 limitation (a). The any-author window is $0.024$ $[0.010, 0.037]$ and saturates, and tests added later by reviewers or maintainers are not measured.

A same-commit security-versus-non-security comparison of test-file changes was not found in 8 targeted searches (20 November 2026). This paper does not claim to be first.

## Limitations

The following limitations are those listed in `RESULTS.md` §8, plus the amendment-handling notes already given in Section 3.6, the notes-file and 1/120 inline-only corrections in Section 4.3, and the DEPTH limits recorded in `E1_RESULTS.md`, `E2_RESULTS.md`, `E3_RESULTS.md` and `depth/E4_followup_window/E4_RESULTS.md`.

- The label gate validated path detection only, except for 1 of 120 packets (L103, control arm, inline-only; rule and label agree) (Section 4.3). Inline detection was checked for sensitivity on attribute-adding Rust commits only (Section 4.4).
- The measure is commit-level. Tests landing in a separate commit are partly captured by S1 only. That limitation (`RESULTS.md` §8 limitation (a), "tests in a separate follow-up commit") is partly addressed by E4 (Section 4.9): the gap remains after same-author follow-up tests within 7 days (raw $w7$ $0.117$ $[0.092, 0.141]$; $D_{\mathrm{BG}}$ $0.134$ $[0.101, 0.168]$), but tests added later by other people are not measured, and the any-author window saturates in its rates ($0.897$ vs $0.874$; difference $0.024$ $[0.010, 0.037]$). "Changed test files in the same commit" is not "tested" and says nothing about test quality.
- Controls are regex-selected fix commits (`FIX_MSG`, not `SEC_MSG`, with an issue or PR reference). Unreported security fixes or feature work can remain in the pool. In particular, some issue- or PR-linked controls are likely unflagged security fixes; this biases $D$ toward 0 (conservative).
- Size is matched on file-count bins. Repository, time ($\pm 180$ days) and size are the only matched factors. There is no causal interpretation.
- The confirmatory frame is repositories with at least five OSV fix commits in eight ecosystems, from one OSV export dated 18 November 2026, using blobless shallow clones since 2016. E1 is a different population (MoreFixes reliable CVE fixes, C/C++-heavy, lower base rates) and does not cover repositories with more than 150,000 commits, or the 598 eligible cases and 115 of 300 cloned repositories that lacked an issue-linked control.
- The first study's original outputs were lost in a box restore; its comparison numbers are from relayed and Critic-reconstructed records.
- Novelty is "not found in 8 targeted searches (Nov 20, 2026)", never "first". This note is internal only; nothing has been published or sent outside the laboratory.
- OSV-recorded and MoreFixes-listed fixes may lean toward reviewed, well-maintained, tested fixes, so $D$ may not generalize to unrecorded or silent security fixes.
- E2 describes where the confirmatory gap is, not why; ecosystem is repository-level and confounded with repository size and practice. A non-significant $Q$ would not have been evidence of homogeneity; the observed $Q$ is significant, and uniformity is not claimed.
- The E3 classifier is pattern-based. Misses are framework-specific and renamed tests (gate recall about 0.87 security / 0.90 control). Parametrized rows count as 0 by design. Rule (b) counts moves across files as new. The new-file-only share of 0.070 is a floor for the new-test gap. E3 is a decomposition of the same 3,031-case sample, not a replication. The E3 gate's Wilson lower bounds are 0.79 and 0.84; the labeller (Scout) is an agent applying the same codebook as the classifier, so the gate validates the implementation, not the construct; inline Rust tests are unvalidated; blinding is partial (14/100 packets).

Additional documented limits that belong with those points: inline detection is Rust-only in the confirmatory $y$; the positional hold-out assumes the first study had at most 100 clone failures, which cannot be verified from the surviving log of 46 attempts; and GATE0's 20–28% remark is an exploratory bound, with Leg A retaining 55% of cases.

## Reproducibility statement

Code, frozen hashes, seeds, logs and scored outputs for this confirmation live in `/workspace/lab/c_vfc_tests_confirm/`. DEPTH code and outputs live in `/workspace/lab/c_vfc_tests_confirm/depth/`. E4 code and outputs live in `/workspace/lab/c_vfc_tests_confirm/depth/E4_followup_window/`; the official E4 estimates are in `depth/E4_followup_window/out/e4_results.json` (and the post-hoc S3 in `depth/E4_followup_window/out/posthoc_s3_conf_top5.json`). E4 is not one of the nine result JSONs reproduced by `repro/run_all.sh`. The first study's surviving and reconstructed records live in `/workspace/lab/c_vfc_tests/`. Nothing in this paper was recomputed from raw clones for the write-up; figures are read from the existing JSON and Markdown outputs. Version 1 of this paper is preserved, unchanged, in `paper/v1/`. This file is v2.

All nine result JSONs (the confirmatory `results.json`, `a5_results.json` and `gate0_results.json`, and the DEPTH `e1_results.json`, `e1_report.json`, `e1_headtree.json`, `e2_results.json`, `e3_results.json` and `e3_disclosures.json`) reproduce bit-identically from cached data with one command, in about four minutes under nice 19 on one core (`repro/out/run_all_20261122.log` reports TOTAL wall 247 s; per-stage wall and CPU times are in `repro/out/timings.jsonl`; that cached-path run finished between 11:06 and 11:10 AM ET on 22 November 2026):

```
cd /workspace/lab/c_vfc_tests_confirm/repro
./run_all.sh
```

`repro/MATCH.md` and `repro/match.json` report 545 MATCH out of 623 result tokens in `RESULTS.md` and the E1/E2/E3 RESULTS files (5 MISMATCH, all text errors in those RESULTS files, listed in the appendix; 71 NOT_REPRODUCED; 2 UNSCRIPTED). The project code licence is TBD (pending user approval).

The official confirmatory protocol and entry points are `PREREG.md`, `PREREG.sha256`, `run.py`, `common_confirm.py`, `decide.py`, `sample_confirm.py`, `LABELLING.md`, `a5.py`, `GATE0.md`, `gate0.py` and `AMENDMENTS.md`. Primary, guard and secondary estimates are in `out/results.json`; A5 is in `out/a5_results.json` and `logs/a5_build.json`; GATE0 is in `out/gate0_results.json`. The matched case/control file is `out/matched.json`. Seeds are 20261119 (sample, primary bootstrap, label-gate draw, control draws), 20261120 (A5 candidate sample and packet shuffle; E1 repository order) and 20261121 (E3 gate packets). The pre-registration body hash is `27abe3ecddbfa3e60c00f93969c6ff57a23a011e940a4f89ecdb0eb14ae30425`.

The official DEPTH protocol and entry points are `depth/DEPTH_PLAN.md`, `depth/DEPTH_PLAN.sha256`, `depth/E3_PLAN.md` (SHA256 `0e1a170a…29e8`), `depth/decide_depth.py`, `depth/e1.py`, `depth/e2.py`, `depth/e3.py`, `depth/e3_decide.py` (SHA256 `c2847751…bd921`), `depth/E3_LABEL_INSTRUCTIONS.md`, `depth/AMENDMENTS.md` and the E3 hash file `depth/E3.sha256`. `E3_PLAN.md` (amendment E3-a, hashed in `E3.sha256` at 13:19 UTC on 21 November 2026, 8:19 AM ET, before `e3_results.json` was written at 13:28 UTC, 8:28 AM ET) supersedes the DEPTH_PLAN E3 section. The call rests on $D_{\mathrm{new}}$ alone; share is reported under a CI-based wording rule because a point-share rule at SE $\approx 0.15$ is a coin flip. Under the original DEPTH_PLAN rule (share point $\ge 0.5$), the result is also GO (share 1.20). Estimates are in `depth/out/e1_results.json`, `depth/out/e1_report.json`, `depth/out/e2_results.json`, `depth/out/e3_results.json` and `depth/out/e3_disclosures.json`. MoreFixes v4 is used under CC BY 4.0 [@morefixesv4; @akhoundali2024morefixes].

Operational clones, extract, score, GATE0, E1, E2 and E3 were run at `nice -n 19` as documented in `AMENDMENTS.md` and `depth/AMENDMENTS.md`, with no paid services and no card-required trials. E1 chain wall time was 960 s (clone 10 min 15 s, HEAD-tree 2 s, extract 5 min 17 s, score 1 s); watchdog peaks were clone 0.19 GB RSS / 3.10 GB min MemAvailable, extract 0.647 GB / 4.35 GB, score 0.036 GB / 10.95 GB. E2 ran in about 2 s, peak RSS 0.035 GB, min MemAvailable 10.9 GB. E3 chain wall time was 144 s (classify 87 s, score 44 s), peak RSS 0.12 GB, min MemAvailable 8.89 GB during that run. Reproduction that would spend money is not required and is not authorized.

This document is internal only. It must not be posted, submitted, or shared outside the laboratory.

## Data statement

Advisory data for the confirmation are the OSV.dev ecosystem exports (`gs://osv-vulnerabilities/<Ecosystem>/all.zip`). The snapshot was taken on 18 November 2026 between about 2:45 PM ET (newest record inside the zips, npm) and about 6:16 PM ET; the file mtimes 6:16–6:19 PM ET reflect the box restore, not the download. No exact download log or fetch script exists (`repro/REPRO.md`; `repro/DATA_LICENSES.md`). GitHub Advisory Database, PyPI Advisory Database and Go Vulnerability Database data are CC BY 4.0. RustSec Advisory Database data are CC0 1.0, except the 27 RustSec records imported from GHSA, which are CC BY 4.0 (1 of this study's 37 RustSec cases). MoreFixes v4 (Zenodo 10.5281/zenodo.20776007) is CC BY 4.0; mined repositories keep their own licences. The repository clones (`repos/`, `depth/repos/`) and the labelling packets are not redistributable. Attribution for the CC BY 4.0 advisory sources and for MoreFixes is as given in `repro/DATA_LICENSES.md`.

## Appendix: Errata

These five text errata are in the laboratory RESULTS files. They are listed as MISMATCH and already resolved in `repro/MATCH.md`, and they are logged in `paper/NUMBER_CHECK.md`. The RESULTS files were not silently edited. This paper's body uses the corrected values.

1. `RESULTS.md` §3 said 0 of the 120 main-gate packets were inline-only. The correct count is 1 (L103, control arm; rule and label agree).
2. `RESULTS.md` §6 item 3 repeated "Main gate: 0 inline-only packets." The correct count is 1, the same L103 packet.
3. `RESULTS.md` §3 counted the labeller notes as 67 + 53 templates and said that none cites an inline test. The notes file has 67 + 51 of those templates and 2 other notes (L060, L103); L103 cites inline `#[actix_rt::test]` functions.
4. `RESULTS.md` §4 gave the A5 overall Clopper–Pearson lower bound as 0.908. The JSON value 0.907487… rounds half-up to 0.907.
5. `depth/E1_RESULTS.md` header quoted Critic's separate bootstrap as 0.129 for the E1 upper bound. The registered `e1_results.json` upper bound is 0.1303, which rounds to 0.130. This paper uses the official JSON interval $[0.0416, 0.1303]$.

## References
