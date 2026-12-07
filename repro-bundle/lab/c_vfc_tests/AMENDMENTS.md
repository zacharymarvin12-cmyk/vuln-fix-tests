# AMENDMENTS (append-only, timestamped ET)

## A1 — 2026-11-18 3:32 PM ET — response to REVIEW_PLAN (Critic REVISE, pre-data). Seven fixes, one amendment.
No repo cloned, no real commit content read. The PREREG body is unchanged (c95e7f3a…218f). Lines are unchanged: GO G ≥ 0.10 and CI-lo > 0 and guards; KILL CI-hi < 0.10; else PIVOT.
1. **Dependency bumps (blocking).** `common.is_dep_manifest_path` uses a frozen list: Critic's list plus npm-shrinkwrap.json, uv.lock, gradle.lockfile, mix.exs/mix.lock, *.fsproj/*.vbproj and requirements*.in. setup.py/cfg is out of scope. Manifests no longer count toward nprod. A commit with no production file and at least one manifest (`is_manifest_only`) is therefore out of both arms. Per repo, `repo_counts.json` records `manifest_only_cases_dropped` and `manifest_only_pool_dropped`, and results.json reports the totals. Unit-tested in test_common.py.
2. **Known-answer smokes.** `run.py --smoke go|kill` builds 40 synthetic repos with git fast-import. Each repo has 25 security, 150 fix, 40 feature, 8 manifest-only advisory and 8 manifest-only fix commits. Test-touch rates are exact per repo. Labels equal the rule. The run exits 1 unless the expected call comes back and 320/320 manifest-only advisory commits are dropped. Result: go gives GO (G 0.507 [0.497, 0.517]) and kill gives KILL (G −0.002 [−0.019, 0.016]). Both are synthetic, and the old random smoke has been removed.
3. **FP gap.** `label_gate` now also requires |FP rate(sec) − FP rate(ctl)| ≤ 0.10 (FP = rule 1 and label 0, over label-0 items) and fails if FP counts are missing. Tests cover the line exactly at 0.10, a near-miss at 0.1034, a clear miss and the missing case. `decide.corrected_G` gives a descriptive misclassification-corrected G from the per-arm Se/Sp (Rogan–Gladen, clipped). It never enters decide().
4. **Merge cases.** Each case has a `merge` flag. results.json reports the merge-case share and G excluding merge cases (descriptive). Pre-stated: if that point is < 0.05, the safe line must say the gap depends on PR-level (merge) cases. The flag is `safe_line_must_say_depends_on_PR_level_cases`.
5. **FIX-type only.** sample.py now also stores `advisory_types`, the OSV reference type(s) for each commit prefix. sample_order.json was re-hashed. Verified: seed, the 900-repo order and the advisory-commit sets are identical to v0, and the first 5 are unchanged. Across the frame, the type mix by commit is WEB 15,914; FIX+WEB 2,525; FIX 61; PACKAGE 1, so FIX-type cases are about 14% of links. Each case carries `fix_type`, and results.json reports G restricted to FIX-type cases (descriptive, expected to be thin).
6. **OC with guards** (oc_guards.py, logs/oc_guards.json; normal approximation, primary SE 0.0236, guard SEs S1 0.0236, S2 0.0264, S3 0.0243, S4 0.0219, ρ 0.85, gate passed). P(GO) is 0.50 at a true G of 0.10 and 0.98 at 0.15. P(KILL) is 0.99 at 0 and 0.57 at 0.05, where P(PIVOT) is 0.42. With ρ 0.70 the figures are unchanged. With S1 true at 0.6× the primary, P(GO) is 0.47 at 0.10 and 0.95 at 0.15. The guards barely bind because GO already needs G ≥ 0.10.
7. **Housekeeping.**
   - (a) Critic's "AMENDMENTS.md line 2 ('extract done: repos 7 …')" was printed to the console by the v0 synthetic smoke (7 random repos). It was never in this file; before A1 the file held only its header line. It is synthetic output, not data.
   - (b) `git log --all` includes release branches, so cherry-picked security backports (new hashes, not in OSV) can enter the control pool. That biases G toward 0, which is conservative.
   - (c) too_big and timeout clone drops skew the sample toward smaller repos. The counts will be reported from logs/repo_timing_clone.csv.
   - (d) The labeller fallback is now Engineer or Scout, never Critic (LABELLING.md).
   - (e) `oc_guards.py` was added to FROZEN. AMENDMENTS.md is append-only (the labels hash is appended later), so its A1 section is hashed as `AMENDMENTS.md#A1` and checked by gate().
**Binding wording (from REVIEW_PLAN):**
- A GO supports "security fixes touched tests less often by about X pp (CI …)", not "at least 10 pp".
- Say "changed test files in the same commit", not "tested".
- Novelty is "not found in two targeted searches", never "first".
- A negative G that KILLs is reported in its own direction.
Tests: 34 pass (test_decide 28, test_common 6; previously 25).
Hashes old → new (sha256, first 12 characters):
- common.py 1320dd37e01c → 96e0aa77b9fe
- decide.py ef0a2389b4af → d72c8c90e002
- run.py 771e42afe92d → eaf470504a76
- sample.py 3465dde882e1 → 00c8754400e4
- test_decide.py a4135feb9dc3 → 9a5e715f07b0
- test_common.py efdb1f1b8c64 → 5a4d4a8e647f
- LABELLING.md b7611c73cab4 → aa8dded64a66
- data/sample_order.json 7ae91d931ed9 → 3c207c6df35e
- oc_guards.py new → f9ff848f35ea
Full hashes are in PREREG.sha256.
