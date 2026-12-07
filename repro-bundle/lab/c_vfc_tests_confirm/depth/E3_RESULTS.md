# E3 RESULTS: mechanism (new tests vs other test-file edits). INTERNAL ONLY. Critic ACCEPT (GO) 8:37 AM ET Nov 21 (REVIEW_RESULT_E3.md); fixes 1–3 applied.
Run Sat Nov 21 2026, 8:26–8:29 AM ET. Frozen code: e3.py / e3_decide.py / decide_depth.e3_gate (E3.sha256, 108 entries; e3.gate() OK).
Labels: labelling/e3/labels.csv sha256 f883d922…ee725 (verified; AMENDMENTS LABELS-E3). Output: out/e3_results.json (sha256 7471ec2d…3f46).

## 1. Call: **GO**
Frozen e3_decide: "Dnew 0.1696 CI-lo 0.1433 > 0, FE guard passes".

## 2. Label gate (decide_depth.e3_gate): **PASS**
| arm | n | correct | accuracy [Wilson 95%] | FN (label 1, clf 0) | FP (label 0, clf 1) |
|---|---|---|---|---|---|
| security | 50 | 45 | 0.90 [0.786, 0.957] | 5/39 = 0.128 | 0/11 |
| control  | 50 | 47 | 0.94 [0.838, 0.979] | 3/31 = 0.097 | 0/19 |
FN-rate gap 0.031 (limit 0.15); FP-rate gap 0.000 (limit 0.15); accuracy ≥ 0.85 in both arms; ≥ 45 per arm.
All 8 disagreements are misses (classifier 0, Scout 1): P007, P020, P031, P057, P064 (sec); P033, P048, P056 (ctl). None are false positives.
Notes show the misses are renamed or replaced tests (P007, P031, P057), framework-specific definitions the patterns do not cover
(Deno itest! macro P033; kuttl YAML test dirs P048; createUrlTest factory P056; @RepeatedIfExceptionsTest P064), and a
net-count offset in a file where tests were also removed (P020). The sec miss rate is slightly higher, so if anything D_new is understated a little.

## 3. Primary estimates (3,031 cases / 374 repos; 12,510 issue-linked controls; repo-cluster bootstrap B=2000, seed 20261119)
| quantity | estimate | 95% CI |
|---|---|---|
| P(NEWTEST \| sec) | 0.485 | |
| P(NEWTEST \| ctl), per-case control mean | 0.315 | |
| **D_new** | **0.170** | **[0.143, 0.196]** |
| D_other (test touched, no new test) | −0.029 | [−0.050, −0.008] |
| D (any test touch; check, = confirmatory) | 0.141 | [0.113, 0.170] |
Other-edit rates: sec 0.142, ctl 0.171. D = D_new + D_other holds.
Descriptive: D_new from new test files alone (rule a) 0.070 [0.050, 0.090].
Classifier over 6,676 unique test-touching commits: NEWTEST 4,558 (via a 1,312; b 3,201; c 45 inline Rust); 2,118 other edits.

## 4. FE guard (GATE0 Leg B code, NEWTEST as outcome; repo + lines-bin + file-bin FE)
0.140 [0.114, 0.165], 15,541 rows / 374 repos. Passes (point ≥ 0.015, CI-lo > 0).

## 5. Share (registered wording, e3_decide.share_wording)
share = D_new / D = 1.20 [1.05, 1.40] → **"mainly new tests"**. The share is above 1 because D_other is negative: among
test-touching commits, security fixes more often add a test, and slightly less often only edit existing tests. The share never enters the call.

## 6. Safe line
"In 374 open-source repos, commits fixing OSV-recorded vulnerabilities added a new test (a new test file, test function or Rust
#[test]) about 17 points more often than comparable issue- or PR-referencing fix commits in the same repos (48% vs 32%; 95% CI
14–20 points). That gap accounts for all of the 14-point test-touch gap. Edits to existing tests that add no new test were about
3 points less common (95% CI 1–5) (the two categories are mutually exclusive, so this partly mirrors the new-test gap). This describes commit practice, not test quality or cause."

## 7. Required disclosures (Critic)
- (i) Blinding is partial: 14/100 packets contain security words in the test diffs, so the labeller could sometimes infer the arm.
  The gate shows no FP in either arm and a 0.03 FN gap.
- (ii) Inline Rust: packets show production .rs files only when a commit has no test-directory files. Gate packets affected: **0**.
  No packet carried the inline-Rust note, and no packet commit edits #[test]-family attributes in production .rs files, so this
  explains **0 of 8** disagreements. Across all classified commits, rule (c) fires in 45/6,676 (0.7%). The gate does not validate rule (c).
- Config-file test-definition hits: **0**. No rule-(b) commit (0/3,201) gets a test-definition hit from a runner or tool config file
  (`*.config.[cm]?[jt]s`, `*.conf.js`, conftest.py, setup.py/cfg, jest/vitest/karma/playwright/cypress/webpack/babel/mocha/ava config,
  `*rc.js(on)`). This is a post-hoc descriptive check (e3_disclose.py, out/e3_disclosures.json). It is not registered and does not affect the call.
  (A looser name match that also counted real test files such as `test_settings.py` gave 44; those are test files, not config files.)

- **Gate CI disclosure:** Wilson lower bounds are 0.79 (security) and 0.84 (control), both below 0.85; the gate is point-based as registered.
- **Labeller disclosure:** the labeller (Scout) is an agent applying the same codebook as the classifier, so the gate validates the implementation, not the construct.
- **Inline Rust:** the inline-Rust rule (45 new-test commits) is unvalidated; no gate packet exercised it.
- **Terminology:** these are new test definitions; never call them 'regression tests for the vulnerability'.

## 8. Descriptive checks on Scout's flags (no relabelling)
- UNCERTAIN, all labelled 1: P007, P048 and P056. The classifier says 0 on all three (0/3 agree). These 3 are part of the 8 disagreements.
  Without them, accuracy would be sec 45/49 and ctl 47/48 (descriptive only; the gate used all 100 labels as delivered).
- Parameter-row zeros (P001, P018, P028, P030, P042, P060, P062): the classifier says 0 on all 7 (7/7 agree).
- Scout's parameter-row rule **matches the registered definition**. E3_LABEL_INSTRUCTIONS.md says: "adding a new row to an existing
  parameter table without a new test function counts as 0." E3_PLAN notes that parametrized tables are under-detected in both arms.

## 9. Run facts
Off-lock, nice 19, OMP_NUM_THREADS=1, in-process watchdog (group RSS > 2 GB or MemAvailable < 1.5 GB → abort). No abort.
Wall time: classify 87 s and score 44 s, 144 s for the whole chain (it resumed onto blobs already fetched by GATE0). The disclosure pass took about 45 s.
Peak RSS 0.12 GB. Min MemAvailable 8.89 GB during this run (9.11 GB classify; 7.78 GB in the earlier packets phase).
The watchdog logs sample sparsely, so treat these as lower bounds on peak use. B3 / HamLib / cpu.lock were not touched.
Backups: _backups/c_vfc_tests_confirm_20261121-0827.tgz and -0828.tgz (verified), plus the post-results backup.

## 10. Limits
Pattern-based classifier; misses are framework-specific and renamed tests (recall about 0.87 sec / 0.90 ctl on the gate). Parametrized
rows count as 0 by design. Rule (b) counts moves across files as new. A new-file share of 0.070 is a floor for the new-test gap. The
results come from the same 3,031-case sample as the confirmatory study, so this is a decomposition, not a replication.
