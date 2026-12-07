# c_vfc_tests_confirm DEPTH — E3 PLAN v2 (Computer Systems, Fri Nov 20 2026 ~8:25 PM ET). INTERNAL ONLY. NOT hashed.
Supersedes the E3 section of the frozen DEPTH_PLAN.md (left untouched). Awaiting Critic E3 code check; E3.sha256 is written only
after e3.py (classifier) + e3_decide.py + their tests are checked. Shared definitions: DEPTH_PLAN.md. Changes vs DEPTH_PLAN E3:
decision rests on D_new only (KILL / GO / PIVOT below); share is reported under a CI-based wording rule; code in e3_decide.py
(test_e3_decide.py, 18 tests). E2 note (Critic): E2 is a registered decomposition of already-analysed data, not a new confirmation.

## E3 — mechanism: new regression tests vs other test-file edits (E3_PLAN v2, Critic E3-a applied)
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
**Decision (`e3_decide.e3_decide`; E3-a, supersedes decide_depth.e3_decide for E3).** NOT_EVALUABLE: D_new missing or the
classifier gate failed / not run. **KILL:** D_new CI-lo ≤ 0. **GO:** D_new CI-lo > 0 and the FE guard has point ≥ 0.015 and CI-lo > 0.
**PIVOT:** D_new CI-lo > 0 but the FE guard is missing or fails. The share never enters the call (a point-share rule at
SE(share) ≈ 0.15 is a coin flip; Critic E3-a).
**Share wording (`e3_decide.share_wording`).** share = D_new / D with its repo-cluster bootstrap CI: "mainly new tests" only if
CI-lo ≥ 0.5; "not mainly new tests" only if CI-hi < 0.5; otherwise "share unresolved (point x, CI [lo, hi])".
**Power.** SE(D_new) ≈ 0.0146 (same design and sample as the primary) → MDE 0.041; the call needs only D_new CI-lo > 0.
SE(share) ≈ 0.15 (CI half-width ≈ 0.29): expect "share unresolved" unless the true share is ≳ 0.8 or ≲ 0.2 (`out/power_depth.json`).
**Data / compute.** Confirmatory clones (`../repos`, 450 blobless, on disk). ~8,000 y = 1 commits (≈ 0.63 × 3,031 cases + 0.49 ×
12,510 controls); `--name-status` is tree-only; (b)/(c) need lazy blob fetches. Est. 1–2 h wall (GATE0's per-commit diff pass:
13,888 commits in ~1.5 h, peak RSS 0.26 GB) → off-lock, nice 19, same watchdog. Labelling: 100 packets (~1–2 h of labeller time).
**Wrong-reason risks.** Moved/renamed tests counted as new (count-based rule (b) nets out moves within a file, not across files;
reported: share of NEWTEST from (a) alone); test-generating frameworks (parametrized tables) under-detected — symmetric by arm.

---------------------------------------------------------------------------------------------------------------------------

## Implementation notes (e3.py, Sat Nov 21 2026 ~8:15 AM ET; for Critic's E3 code check; not hashed yet)
- Diffs are first-parent with **rename detection on** (`diff-tree -r -M`, `diff -U0 -M`, git default 50% similarity): a renamed
  or moved test file has status R (not A), so it is NEWTEST only if rule (b) finds more added than removed test definitions in
  the R pair. (The confirmatory y used `--no-renames`; that only affects which paths are listed, not y.) Copies (C) are treated like R.
- Rust test files under test paths (e.g. `tests/*.rs`) use the `#[test]`-family attribute count (same as rule (c)) as their
  test-definition pattern; `#[cfg(test)]` and `#[cfg_attr(...)]` never count. Perl `.t` and `.pl` count by (a) only.
- Test-code files are the frozen rule v2 test paths, so config files under it (e.g. `jest.config.js`) are test-code files; a
  test-definition line added there would count (fixture-tested as a known edge).
- y = 0 commits have NEWTEST = 0 by construction; only y = 1 primary cases and issue-linked controls are classified.
- Blobs are batch-prefetched per repo (as GATE0) before diffs. Classification is resumable (out/e3_classified.json per repo).
- share and D_new/D/D_other use one joint repo-cluster bootstrap with the exact resampling of `_lib/stats.bootstrap_ci`
  (B 2000, seed 20261119); the D_new CI used in the call is from `stats.bootstrap_ci` and is identical (tested).
- FE guard = `gate0.fe_rows` + `gate0.boot_fe` with y replaced by NEWTEST (repo + lines-bin + file-bin FE, ../out/gate0_lines.json).
- Label gate: truth = Scout's label, prediction = classifier; `decide_depth.e3_gate`. Descriptive: D_new from new test files (a) alone.
- Packets (`e3.py --packets`, built ~8:13 AM ET): 50 y=1 primary cases + 50 y=1 issue-linked controls, unique commits, sorted then
  `random.Random(20261121)`; each shows only test-path files (FILES list + full diff, 800-line cap; none hit it). Key with arm,
  commit and classifier output sealed in out/e3_key.SEALED.json (+ .sha256). The classifier ran only to write the key; no output
  or agreement was viewed.
- Run gate: `--classify` / `--score` refuse unless CRITIC_CLEARED_E3 exists and E3.sha256 verifies E3_FROZEN (E3_PLAN.md, e3.py,
  test_e3.py, e3_decide.py, test_e3_decide.py, E3_LABEL_INSTRUCTIONS.md, out/e3_key.SEALED.json, decide_depth.py).
