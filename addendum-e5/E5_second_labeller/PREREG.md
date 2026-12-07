# E5 PREREG: second blind labeller, independent codebook (DEPTH_GAPS #5)
Owner: Analyst. Written Nov 25, 2026 (America/New_York) BEFORE any E5 packet is drawn or any E5 label exists. Status: awaiting Critic plan review.

## 1. Question
E3's gate validated the NEWTEST implementation against a labeller (Scout) using the classifier's own rules, with partial blinding (14/100). E5 asks whether NEWTEST matches the construct "this commit adds a new test" as judged by a *different* agent using a codebook it wrote *without seeing* the classifier rules, E3 labels or E3 results, and whether the published gap (D_new 0.170 [0.143, 0.196]) survives correction for the measured disagreement.

## 2. Frame and draw (frozen now)
- Source: `../../out/matched.json` sha256 `33674d3e…584562` (unchanged since Nov 20).
- Same population and arms as E3: y=1 primary (security-fix) commits, and y=1 issue-linked control commits not also in the security set (identical construction to `e3.sample_packets`).
- Exclusion: every commit hash in `../out/e3_key.SEALED.json` (sha `f1541d68…c37b`), dropped by hash in any repo. Only hashes are read from the key; no labels or classifier fields.
- Frame after exclusion: security 1,850 commits (323 repos), control 4,726 (318 repos). Frame sha256 (json of sorted [repo,h] lists) `8e3114470d8bfb12bbba0a4e0c89efd25ba76ccf2dfd01edeb051e7e8d075704`.
- Draw: 50 per arm, `random.Random(20261125)`, the same shuffle order and at most one commit per repo per arm as E3. Packets are shuffled together and given IDs P001-P100. Seed 20261125 is frozen here. The draw runs only after CLEARED and before any codebook or label. The sealed key (arm, repo, h, classifier_newtest, rule fired) is written to `out/e5_key.SEALED.json` and hashed in `E5.sha256` before handoff.
- Packet view: identical to E3 (test-path files, -U0 added and removed lines, MAX_FILES 20, TRUNC 800, no message and no hash), so E5 changes the labeller and the codebook and nothing else. No masking: a masked token would itself reveal the arm. Blinding is checked after labelling instead (see section 6).

## 3. Independent codebook and labeller (agents only)
- Eligibility: an agent that has not built, labelled, reviewed or written up any vfc E3 material. Excluded: Scout, Computer Systems, Critic, Writer, Engineer, Lab Lead, Lead Innovator and Analyst. Candidates are Physical, Quantum, Energy, Health and Spatial Systems. Lead assigns one, and I record a transcript search of that agent for "E3", "NEWTEST" and "vfc" before assignment. Any hit makes it ineligible.
- Step A, the codebook: the labeller gets only this construct statement: "Label 1 if, after this commit, the project's automated test suite contains at least one test case that did not exist before (not merely renamed, moved, or edited); else 0. Label U if the packet does not let you decide." It writes its own decision rules (parametrised cases, helpers, fixtures, disabled tests, inline tests and so on) to `codebook.md` before seeing any packet. I hash that file into `E5.sha256` and only then release the packets.
- Step B, labels: the labeller writes `labels.csv` (packet, label 0/1/U, one-line reason). It must not open anything outside `labelling/e5/` and must attest to that in the file. An agent labeller cannot be made to sit through 100 packets with no pauses, so it must finish all 100 in one sitting with no retro-edits. Labels are hashed on receipt.

## 4. Metrics (all pre-stated)
U labels count as missing. The bootstrap is `_lib.stats.bootstrap_ci`, repo-clustered, B 2000, seed 20261125.
- Primary: Cohen's kappa, labeller vs classifier, pooled over both arms, with its 95% CI.
- Secondary (no decision role except the gaps below):
  - per-arm accuracy (Wilson CI);
  - per-arm FN rate and FP rate (classifier vs labeller), plus FN gap and FP gap (sec minus ctl);
  - PABAK;
  - per-arm kappa;
  - a disagreement table by the labeller's codebook rule versus the classifier rule (a, b, c).
- Corrected gap D_new_corr: re-run the E3 estimator (`e3.rows`, the same 3,031 cases and per-case control mean) with each y=1 commit's NEWTEST replaced by its expected labeller value. That value is the per-arm PPV when the classifier says 1, and 1−NPV when it says 0, with PPV and NPV estimated from E5 packets. The CI comes from resampling the packets (repo clusters) with the E3 classifications held fixed. E3's own sampling error is not added; this is disclosed, and E3's half-width is ±0.027.

## 5. Decision rule
| Call | Condition |
|---|---|
| NOT_EVALUABLE | fewer than 45 non-U labels in either arm; an independence breach (an ineligible labeller, the codebook hashed after packet release, E3 files opened); or the frame, seed or key changed after labels |
| GO | kappa ≥0.60 and kappa CI-lo ≥0.40 and D_new_corr CI-lo >0 and abs(FN gap) ≤0.15 and abs(FP gap) ≤0.15 |
| KILL | kappa CI-hi <0.40, or D_new_corr CI-hi <0.085 (half the published 0.170) |
| PIVOT | everything else |

## 6. Blinding check (descriptive, no decision role)
After `labels.csv` is hashed, the labeller is told only that the packets came from two groups of fixes (security and other). It guesses each packet's group (S, O or don't know). I report the share guessed correctly per arm with Wilson CIs. As a sensitivity check, I re-run kappa and D_new_corr without the confidently correct guesses.

## 7. What each call means for the published E3 claim
- GO: E3 GO and the safe line ("added a new test about 17 points more often, 48% vs 32%") stand. The labeller disclosure in the E3 write-up gets this sentence: "an independent blind agent labeller with its own codebook agreed with the classifier (kappa X [CI]); the misclassification-corrected gap is Y [CI]".
- PIVOT: E3 GO stands only as a classifier-defined result. The wording changes to "commits matched a new-test-definition pattern about 17 points more often". The text reports kappa and D_new_corr, plus the codebook disagreement table as the reason. "Accounts for all" is kept only if D_new_corr CI-lo ≥0.114 (the FE-guard CI-lo); otherwise it is dropped.
- KILL: the lab withdraws the "new test" construct claim. If D_new_corr CI-hi <0.085, it also withdraws the 17-point magnitude. E3 is restated as a pattern-count finding with an internal erratum, and Critic sets the wording. None of this is made public without user approval through Lead.
- NOT_EVALUABLE: E3 is unchanged, and the existing labeller disclosure remains.

## 8. Planning power (`power_e5.py`, `power_e5.json`)
This uses an assumption-based iid simulation with 500 runs, inputs taken from E3's arm rates.

| Scenario | Mean kappa | Mean CI-lo | P(GO) | P(KILL) |
|---|---|---|---|---|
| E3-like errors (FN .13/.10, FP 0) | 0.75 | 0.59 | 0.96 | 0.00 |
| Moderate, non-differential errors (FN .20, FP .10) | 0.46 | 0.27 | 0.07 | 0.00 |
| Differential errors | 0.38 | 0.19 | 0.00 | 0.03 |
| Poor construct (FP .60) | 0.26 | 0.14 | 0.00 | 0.58 |

The kappa CI half-width is about ±0.15, because high prevalence (≈0.7 positive) depresses kappa; PABAK is reported for that reason.

## 9. Limitations (pre-disclosed)
- There is one labeller and the truth is not adjudicated, so labeller error counts as classifier error.
- Packets show test paths only, so E5 does not validate y (the test-path gate) or rule (c) inline Rust tests. Rule (c) fired in 45 of 6,676 commits and may not appear in 100 packets; it stays unvalidated and disclosed.
- Agents in the same lab may share priors.
- The cost estimate is about 0.4 pt (two short agent sessions plus scoring), with no money spent.

## 10. Files
- `e5.py`, the draw, key and scorer, is written after CLEARED and reuses the e3.py functions.
- `E5.sha256` records, in order: PREREG, the frame, the key, the codebook, the labels and the guesses.
- `E5_RESULTS.md` holds the results.

## AMENDMENTS
### A1 (2026-11-25 ~15:25 EST, Critic CLEARED with 3 conditions, CRITIC_PLAN_REVIEW.md; before any draw)
1. **Code pinned.** `e5.py` is hashed into E5.sha256 before the draw. It does the following:
   - It asserts the matched.json sha, the E3 key sha, the frame sha 8e311447 and the counts 1,850/4,726.
   - It asserts that no drawn hash is in the E3 key and that the 100 drawn hashes are unique.
   - It refuses to redraw if the key exists.
   - `e5.py dryrun` passed (`dryrun.log`), using synthetic key and labels. It reproduced the E3 D_new of 0.1696 from the linear terms (PPV=NPV=1). The perfect case gave GO, the noisy case gave PIVOT or KILL, and all-U gave NOT_EVALUABLE.
2. **PIVOT wording and adjudication.**
   - §7 PIVOT now reads: "one independent agent labeller disagreed with the classifier at kappa X [CI]; truth not adjudicated". It does not say or imply that the classifier is wrong.
   - A descriptive adjudication with no decision role is added. A second eligible agent (same eligibility test, not the labeller) gets the labeller's hashed codebook. It labels only the disagreement packets, mixed with an equal number of agreement packets so the set does not reveal itself. The mix is drawn with seed 20261125, and the adjudicator is blind to both labels. I report the share of disagreements where it sides with the labeller and with the classifier (Wilson CIs).
3. **PPV/NPV disclosure.** I report the n behind each per-arm PPV and NPV. Bootstrap draws where kappa, PPV or NPV is undefined are dropped and counted (`undefined_draws`), never imputed.
4. **Correction to §2.** "At most one commit per repo per arm" was wrong. The draw is plain `rng.sample` on each arm's frame followed by a joint shuffle, the same as `e3.sample_packets`, with no per-repo cap. Repo-cluster bootstrap handles any repeats.
