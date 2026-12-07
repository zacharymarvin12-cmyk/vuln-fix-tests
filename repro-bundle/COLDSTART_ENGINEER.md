# COLDSTART_ENGINEER.md — vfc paper v2 bundle, self-contained cold start

Engineer, Sun 22 Nov 2026, 6:07–6:28 PM EST (America/New_York). Internal only, $0, no network after pip, no cpu.lock (Quantum holds it).

**Verdict: REPRODUCED from the bundle alone (CACHED-extract scope).** Of the 9 result JSONs, 7 recomputed and **byte-identical**
to `provenance/` (results, a5_results, gate0_results, e1_results, e1_report, e2_results, e3_results); 2 are cached copies by design
(e1_headtree, e3_disclosures — need the 8.8 + 3.4 GB clones, not shipped). derived.json and errata_resolved.json also byte-identical.
paper check 592 MATCH / 0 MISMATCH, 1,653 tokens, 0 unresolved (output differs from the shipped NUMBER_CHECK.md only in the "Checked:"
timestamp and the relocated "Paper:" path line). check_match 545 MATCH / 623 (5 MISMATCH = the 5 frozen text errata, 71 NOT_REPRODUCED,
2 UNSCRIPTED); errata resolved 5/5; test_check_match 14 passed. All hash gates OK on the bundle copies.
Leak trace: **0** opens under /workspace/lab outside the bundle (hook positive control logged its test open).
Wall time (fresh copy + venv + pinned install + run_all.sh --test): **125.1 s** (8.2 s setup, 116.9 s run).
FULL mode (separate scratch copy, clones/raw/OSV symlinked read-only): **9/9 result JSONs byte-identical, 0 cached**, a5_candidates
82 / 0 git-diff failures, identical to the cached copy; 201 s.

## Exact commands (final verification, followed README alone)
```
cp -a /workspace/lab/c_vfc_tests_confirm/paper/bundle /workspace/scratch_coldstart/c_vfc_bundle && cd $_
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
VFC_TRACE=/workspace/scratch_coldstart/eng/c_vfc_bundle_trace.txt ./run_all.sh --out-dir ./out_rerun --test
```
Logs: `/workspace/scratch_coldstart/eng/vfc_final.log`, `vfc_full.log`; outputs in the scratch copies' `out_rerun/`, `out_full/`.

## Known failure (documented, not fixed)
`--test`: project suites 68 passed / 1 failed + depth suites 151 passed. The failure is
`test_sample_confirm.py::test_exclusion_covers_first_study_attempts`: it lists `lab/c_vfc_tests/repos/` (first-study clones, 871 MB,
not shipped) → FileNotFoundError. A sampling-frame check, not an output; it passes in the project. Not faked.

## Analyst's 12 points (COLDSTART_ANALYST.md) — status
1. BLOCKER no README/REPRO/run_all/code/data → README.md, REPRO.md, run_all.sh, `lab/` (frozen code + cached extracts, real files). FIXED.
2. BLOCKER run_all writes in place → `--out-dir` (default ./out_rerun; refuses provenance/, lab/, non-empty dirs without --force). FIXED.
3. BLOCKER hard-coded /workspace/lab paths → `tools/pathshim` relocates in memory (frozen bytes unchanged, gates pass); wrappers derive paths from `__file__`. Leak trace 0. FIXED.
4. BLOCKER sibling layout `../c_vfc_tests/common.py` → `lab/c_vfc_tests/` shipped (code + sample_order.json). FIXED.
5. MINOR forced venv location → any venv accepted, but pinned numpy/scipy enforced. FIXED.
6. MINOR big inputs outside → README "Scope" lists them with sizes; CACHED mode default, FULL mode auto-detected; cached copies listed in CACHED_NOT_RECOMPUTED.txt and MATCH.md. FIXED (scope stated, nothing faked).
7. MINOR stale provenance (389, pre-E4 match.json) → labelled in README (shipped records not changed); rerun writes current ones. DOCUMENTED.
8. MINOR MANIFEST understates run_all → README/REPRO state run_all → `<out>/paper_NUMBER_CHECK.md` must report 592/0. FIXED (doc).
9. MINOR E4 checked not reproduced → stated in README. DOCUMENTED.
10. MINOR 592/0 not independent → caveat copied into README. DOCUMENTED.
11. COSMETIC runtime → measured times in REPRO. FIXED.
12. COSMETIC /tmp pandoc → PDF build stated out of scope. DOCUMENTED.
`_lib/stats.py` vendored at `lab/_lib/stats.py`, pin 69499f0b…35fc checked by `repro/MANIFEST.sha256` (relative path).

## Stumbles in my own build/verify loop
1. Run 1 aborted at the bundle MANIFEST check: a transient `e1_tables_min.json.box-store-snap-*` file (box backup snapshot) existed
   while the manifest was generated. Fix: `tools/make_manifest.sh` excludes `*.box-store-snap-*` (also in my hash script).
2. Run 1 failed at check_match: `FileNotFoundError: .../a5_candidates.json` (clone-only stage). Fix: ship the 22 Nov reference output as
   `repro/cached/a5_candidates.json`, copy it in CACHED mode and list it as not recomputed.
3. Run 2: the known test failure plus `set -o pipefail` aborted run_all before the comparison. Fix: test lines non-fatal; failure documented.
No stumble in the final cold start.

## Update 7:31 PM ET — out-dir guard fix
`run_all.sh` now resolves `--out-dir` with `realpath -m` and creates it only after every refusal check. Refused paths left nothing behind (tested lab/... and provenance/ or outputs/ targets), and a non-empty dir is still refused (rc=2). MANIFEST.sha256 is unchanged: the top-level run_all.sh is a doc-level file and has no entry, and no frozen file was touched. Fresh scratch cold start rerun: outputs identical as before (vfc: 117.5 s, 7/7 recomputed byte-identical + 2 cached, 592/0, 545/623, errata 5/5; run_all.sh sha256 296ec27e…545e).

## 23 Nov 2026 — E4 stage + pandoc-optional PDF (Engineer, 8:50–9:25 AM ET, America/New_York)
Closes Analyst #17 points 9 (no E4 stage) and 12 (PDF needs /tmp pandoc); folds partial 10 (independent check now in run_all.sh).
- **E4 stage** `lab/c_vfc_tests_confirm/repro/stages/e4_score.py`: frozen `depth/E4_followup_window/e4.py` functions (verify → anchors →
  extract → gate0 → main_analysis) + post-hoc S3 (`posthoc_s3_conf_top5.py` logic). verify() exec'd with 2 in-memory path substitutions
  (each must match once) because E4.sha256 names `/workspace/lab/_lib/stats.py` as text. CACHED mode reads `repro/cached/e4_flags.json`
  (sha256 ad712143e2cd1a82f62f677e0b5c80af2ddf9bdb1b48e84a8b02f83642dc03e2; 15,541 anchors, 0 missing), built by the stage in FULL mode
  from the lab's 450 clones (8:52–8:58 AM ET, 336 s). A second FULL run re-extracted and reported "identical to cached" (368 s).
  FULL outputs: e4_gate0 / e4_results / posthoc_s3 leaf-identical to the frozen `depth/E4_followup_window/out/` (mem + wall_s only).
- **PDF**: `tools/build_pdf.sh` (called last by run_all.sh; `--no-pdf` skips). pandoc from PATH or `$PANDOC`, tectonic from PATH or
  `$TECTONIC`; missing tool or failure → `PDF rebuild SKIPPED: …`, shipped path + sha256, exit 0. `SOURCE_DATE_EPOCH` = shipped build time.
  `PAPER.pdf` (0b64fe4c6e8457d7249a28da9631394a0c569f189039c123108031329d3e1987) is now in MANIFEST.sha256 (598 entries; *.box-store-snap-* excluded).
- **Cold starts** (fresh `/tmp` copies, `bwrap --dev-bind / / --tmpfs /workspace/lab`, taskset 1 core, nice 19; script
  `/workspace/scratch_coldstart/eng/e4pdf/cold.sh`, log `cold.log`):
  - Positive control under the same bwrap: `/workspace/lab` shows 0 entries; a shimmed open of `/workspace/lab/c_vfc_tests_confirm/out/results.json` was logged to the trace.
  - RUN 1 (`PANDOC=/tmp/pandoc-3.14/bin/pandoc`, `--test`): rc 0, run_all 137.1 s (145.0 s with copy + venv). PDF rebuilt **byte-identical**
    to the shipped PDF; PAPER.tex byte-identical; 30 pp. Tests 68 passed / 1 failed (known, first-study clones) + 151 passed + E4 26 passed + E4 smoke OK.
  - RUN 2 (no pandoc on PATH, PANDOC unset): rc 0, run_all 110.9 s (119.7 s total); printed `PDF rebuild SKIPPED: pandoc not found …` with the shipped sha.
  - Both: `SUMMARY: 10/12 recomputed JSONs identical on every non-machine leaf; cached 2` (8 result JSONs incl. e4_results + derived + errata_resolved;
    the 7 old ones byte-identical); E4 compare 3/3 leaf-identical; paper check 592/0/0, 1,653 tokens (E4 now read from the regenerated JSONs);
    check_match 545/623 (5 MISMATCH = the frozen errata, 71 NOT_REPRODUCED, 2 UNSCRIPTED), errata 5/5, test_check_match 14 passed;
    independent check 1,170/1,170 MATCH, 0 MISMATCH, 532 UNMAPPABLE of 1,702 (medium confidence: 54% matches by value alone; mutation catch 80%; +1 token vs the shipped 22 Nov report = the PAPER.md:166 wording fix); trace 0 leaks.
- Frozen files: E4.sha256 and all hash gates OK on the bundle copies. Original project (727 files, clones excluded): unchanged by this work; the only
  before/after diffs are `paper/check_numbers.py` and `paper/NUMBER_CHECK.md`, written 9:20:58 AM ET by another agent (Critic fix-list item 6), not by this run.
