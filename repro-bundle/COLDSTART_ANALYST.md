# COLDSTART_ANALYST.md — independent reproducibility cold-start, c_vfc_tests_confirm paper v2 bundle

Analyst, Sun 22 Nov 2026, 3:06–3:25 PM ET (America/New_York). Internal only. I did not build this bundle.
Docs followed: this bundle's `MANIFEST.md`. The bundle has **no README and no REPRO.md** (see stumble 1), so as the minimal fix I followed
`/workspace/lab/c_vfc_tests_confirm/repro/REPRO.md` (§1 Rerun, §5 Environment) and nothing else in the project. No project build
scripts, RESULTS files or chat were read for hints. Apart from creating this file, nothing in the bundle or project was edited.

**Verdict: REPRODUCED WITH FIXES.** All 9 JSONs are byte-identical to `provenance/`. NUMBER_CHECK is 592 MATCH / 0 MISMATCH / 0 unresolved.
It took 3 path fixes in a scratch copy and no changes to code logic.

## Environment
- OS: Debian GNU/Linux 13 (trixie), kernel 6.12.113+, x86_64, 8 vCPU (one core used), git 2.47.3.
- Python: CPython 3.13.5 (`/usr/bin/python3.13`). It sits in a **fresh** venv made by uv 0.13.8 from `repro/requirements.lock` (hash-pinned).
- Packages: numpy 2.5.5, scipy 1.18.1, pytest 8.3.4, iniconfig 2.3.1, packaging 26.3, pluggy 1.7.0. uv resolved them in 146 ms and installed them in 1.2 s. No paid resources were used.
- Pinned dependency: `/workspace/lab/_lib/stats.py` sha256 69499f0b…35fc. `MANIFEST.sha256 OK` passed at the start of the run.

## MANIFEST hash check
All 23 files listed (7 top-level + 16 `provenance/`) match on sha256 and size. The `MANIFEST.md` self-hash over its first 7,250 bytes
(the part before "This manifest") is 1a842aa8…6afd46, which matches.

## Exact commands
```
# 0. snapshot the original project (796 files; repos/, depth/repos, depth/data, repro/.venv excluded) -> /workspace/scratch_coldstart/c_vfc_orig_before.sha256
# 1. scratch copy (run_all.sh writes in place over shipped repro/out, repro/work, MATCH.md, match.json; see stumble 2)
C=/workspace/scratch_coldstart/c_vfc_tests_confirm_copy
cd /workspace/lab/c_vfc_tests_confirm && tar --exclude=./repos --exclude=./depth/repos --exclude=./depth/data/raw \
   --exclude=./repro/.venv --exclude=./repro/work --exclude='__pycache__' -cf - . | (cd $C && tar xf -)
ln -s /workspace/lab/c_vfc_tests_confirm/repos $C/repos            # 8.8 GB clones, read-only use
ln -s /workspace/lab/c_vfc_tests_confirm/depth/repos $C/depth/repos
ln -s /workspace/lab/c_vfc_tests_confirm/depth/data/raw $C/depth/data/raw
cp -a $C/repro/out/. $C/repro/shipped_out/                          # keep shipped copies for diffing
# 2. fix the hard-coded PROJ so outputs go into the copy (stumble 3), one line:
sed -i "s|^PROJ = '/workspace/lab/c_vfc_tests_confirm'|PROJ = '$C'  # COLDSTART: ...|" $C/repro/stages/_common.py
# 3. fresh venv, exactly as REPRO.md §1
cd $C/repro && uv venv --python 3.13.5 .venv && uv pip install --python .venv/bin/python -r requirements.lock
# 4. first run failed: FileNotFoundError '../c_vfc_tests/common.py' (stumble 4). Fix:
ln -s /workspace/lab/c_vfc_tests /workspace/scratch_coldstart/c_vfc_tests
# 5. run (background; no cpu.lock: REPRO says 1 core, RSS < 0.2 GB)
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ./run_all.sh > /workspace/scratch_coldstart/c_vfc_run_all.log 2>&1
# 6. verify: cmp + json equality vs bundle provenance/ and frozen out/, depth/out; diff NUMBER_CHECK; re-hash original project
```

## Wall time
The successful run took **207 s**, from 3:09:11 to 3:12:38 PM ET; its own TOTAL line also says 207 s. REPRO.md says "~2 min" and the bundle log says 247 s.
Stage times: a5_candidates 74.8 s, gate0 46.1 s, e3_score 42.4 s, e3_disclose 27.4 s, and everything else under 7 s.
The first attempt failed in under 1 s at main_score (stumble 4).

## Results
- **JSON count: 9 of 9 reproduced.** They are `results`, `a5_results`, `gate0_results`, `e1_results`, `e1_report`, `e1_headtree`, `e2_results`, `e3_results` and `e3_disclosures`.
  Each is **byte-identical** to `bundle/provenance/<name>.json` and equal as JSON to the frozen originals (`out/`, `depth/out/`).
  `derived.json` and `errata_resolved.json` are also byte-identical to `provenance/`.
- **Calls:** main GO (D = 0.1410, CI-lo 0.1125); GATE0 PASS; E1 GO (D 0.0854 [0.0416, 0.1303]); E2 GO / NOT_EVALUABLE; E3 GO (Dnew 0.1696, CI-lo 0.1433).
- **NUMBER_CHECK: 592 MATCH / 0 MISMATCH / 0 other; 1,653 tokens, 0 unresolved** (`paper/check_numbers.py` via the paper_check stage, against the reproduced JSONs).
  The regenerated `repro/out/paper_NUMBER_CHECK.md` differs from `bundle/NUMBER_CHECK.md` **only in the "Checked:" timestamp line**.
- **check_match:** 545 MATCH / 623 result tokens, 5 MISMATCH (the 5 known RESULTS text errata), 71 NOT_REPRODUCED, 2 UNSCRIPTED; json_files_identical 9/9. errata_resolved 5/5. test_check_match: 14 passed.
- **Original project untouched:** sha256 of all 796 files was identical before and after (repos/data excluded; those were only read through symlinks).
- **Diffs against the shipped files:** `MATCH.md` and `match.json` differ from the shipped copies only in the timestamp and the paper sweep
  (the shipped files predate the E4 section: 389 vs 592 paper claims and 985/1,149 vs 1,108/1,367 sweep tokens). Stumble 7 covers this.

## Stumbles (12: 4 blocker, 6 minor, 2 cosmetic)
1. **BLOCKER. The bundle has no README, no REPRO.md, no `repro/run_all.sh`, no `check_numbers.py`, no code and no data.** `MANIFEST.md` names
   `repro/run_all.sh` and `paper/check_numbers.py` only by project-relative path and never says where the project is. A stranger holding
   only the bundle cannot rerun anything. *Fix used:* I inferred the project root from the bundle's location (`paper/bundle/` → `../../repro/REPRO.md`).
   *Doc fix:* ship `REPRO.md` (or a README with a pointer) in the bundle, with the absolute project path and the one-command rerun.
2. **BLOCKER (for a safe rerun). `run_all.sh` writes in place** to `repro/out/`, `repro/work/`, `repro/MATCH.md` and `repro/match.json`,
   which are the shipped outputs the bundle's provenance was copied from, and it has no output-dir option. *Fix used:* I ran it in a scratch copy.
   *Doc fix:* add an `OUT=` / `--out` option, or warn about this in REPRO §1.
3. **BLOCKER (in a copy). Hard-coded absolute paths.** `repro/stages/_common.py` sets `PROJ = '/workspace/lab/c_vfc_tests_confirm'`,
   so a copied package still writes into the original `repro/out`. The frozen code does the same: `run.py`, `a5.py`, `common_confirm.py`,
   `decide.py`, `paper/check_numbers.py` (ROOT) and `stages/provenance.py`. *Fix used:* I changed one line, PROJ in the copy's `_common.py`.
   The frozen modules still read the originals, read-only, and the before/after hash check proves nothing was written.
   *Doc fix:* derive PROJ from `__file__` or an env var, and state in REPRO that the package is not relocatable.
4. **BLOCKER (in a copy). Undocumented sibling-layout dependency.** `run.gate()` hashes `../c_vfc_tests/common.py` by relative path,
   so the project must sit next to `c_vfc_tests/`. REPRO §5 names the files but not this requirement. *Fix used:* I symlinked
   `/workspace/scratch_coldstart/c_vfc_tests` to the original. *Doc fix:* state the required directory layout.
5. **MINOR. The venv location is forced.** `check_venv()` refuses any interpreter outside `repro/.venv`, so a fresh venv at a path of my
   choosing is impossible. *Fix used:* I made the fresh venv at `<copy>/repro/.venv`. *Doc fix:* say this in REPRO §1.
6. **MINOR. The required cached inputs are large and outside the bundle.** They are `repos/` (8.8 GB), `depth/repos/` (3.4 GB) and
   `depth/data/raw/` (3.3 GB MoreFixes dump); a5_candidates and e3_disclose read the clones offline. Fresh blobless clones would need
   network (REPRO §8). *Fix used:* read-only symlinks. *Doc fix:* list the required inputs with sizes and hashes in the bundle MANIFEST.
7. **MINOR. Stale provenance.** `provenance/paper_NUMBER_CHECK.md` (389 MATCH) and `provenance/match.json` predate the E4 section, so a
   fresh run does not match them, while the bundle's top-level `NUMBER_CHECK.md` says 592. *Doc fix:* refresh them, or label them "pre-E4, superseded".
8. **MINOR. The MANIFEST understates what `run_all.sh` does.** It says run_all.sh "was not run" and that "E4 is not one of the nine
   JSONs", but never says that run_all's paper_check stage regenerates the 592/0 NUMBER_CHECK. A stranger would not know which
   command gives 592. *Doc fix:* "`repro/run_all.sh` → `repro/out/paper_NUMBER_CHECK.md` must report 592/0".
9. **MINOR. E4 is checked, not reproduced.** E4 numbers in the 592 are checked against the frozen
   `depth/E4_followup_window/out/e4_results.json` (sha a0f67b69…, matches) and `posthoc_s3_conf_top5.json`; no stage regenerates them.
   *Doc fix:* state this, or add an e4 stage.
10. **MINOR. The 592/0 is not an independent check.** `check_numbers.py` hard-codes most claim statuses as MATCH (REPRO §3 caveat); only its
    asserts and token whitelist compute. The bundle MANIFEST does not carry this caveat. *Doc fix:* copy the caveat into the MANIFEST.
11. **COSMETIC. The runtime in the docs is out of date.** REPRO §1 says "~2 min"; this run took 207 s and the shipped log 247 s.
    *Doc fix:* update it to "~3.5–4 min".
12. **COSMETIC. Fragile toolchain path.** The PDF build path is `/tmp/pandoc-3.14/bin/pandoc`, which a reboot or tmp cleanup would lose
    (it is present today). I did not rebuild the PDF; it is outside the repro scope. *Doc fix:* install pandoc to a persistent path, or document how to fetch it.

## Scratch artefacts
`/workspace/scratch_coldstart/c_vfc_tests_confirm_copy/` (copy, venv, outputs, `repro/shipped_out/`), `/workspace/scratch_coldstart/c_vfc_run_all.log`,
`c_vfc_orig_{before,after}.sha256`, and the `c_vfc_tests` symlink.

---

## Re-run #17 — Sun 22 Nov 2026, 7:06–7:25 PM ET (America/New_York): from the bundle ALONE, after Engineer's fixes

Analyst. Fresh copy `/workspace/scratch_coldstart/rerun2/vfc/` of the bundle, made with `cp -a` (1 s; 0 symlinks).
I followed only the bundle's README.md, REPRO.md, run_all.sh and requirements.lock. Rules: no frozen file changed, $0, nothing left the lab,
nice 19, single-thread BLAS, no cpu.lock.

**Verdict: REPRODUCED (bundle alone, CACHED scope).** No fixes were needed.
- 7 of the 9 result JSONs were recomputed and are byte-identical to `provenance/`. The other 2 (e1_headtree, e3_disclosures) are cached copies by design.
- derived.json and errata_resolved.json are byte-identical.
- `COMPARE.txt`: "SUMMARY: 9/11 recomputed JSONs identical on every non-machine leaf; cached (not recomputed): 2".

**Commands, exactly as in the README:**
```
cp -a /workspace/lab/c_vfc_tests_confirm/paper/bundle /workspace/scratch_coldstart/rerun2/vfc && cd $_
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock        # 7 s; numpy 2.5.5, scipy 1.18.1
VFC_TRACE=../vfc_trace.txt OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ./run_all.sh --out-dir ./out_rerun --test
```
- **Stronger stranger test (mine).** I ran the same thing on a second fresh copy with **`/workspace/lab` hidden** behind an empty tmpfs:
  `bwrap --dev-bind / / --tmpfs /workspace/lab …`. It gave the same results in 111 s. So the bundle does not read the lab tree at all, not just from Python.
- **FULL mode check.** A third fresh copy, with the clones symlinked read-only as README "Scope" describes, gave **11/11 identical, 0 cached** in 219 s.

**Results**
- **Wall time:** 109 s for run_all, from 7:07:19 to 7:09:08 PM ET. Adding the copy and the venv gives about 117 s in total.
- **Calls:** main GO, GATE0 PASS, E1 GO, E2 GO / NOT_EVALUABLE, E3 GO.
- **JSONs:** 9 result JSONs in out_rerun; 14 JSONs in total, including the work files.
- **NUMBER_CHECK:** 592 MATCH / 0 MISMATCH, 1,653 tokens, 0 unresolved. The regenerated file differs from the shipped NUMBER_CHECK.md only in the
  "Checked:" timestamp and the relocated "Paper:" path line.
- **check_match:** 545 / 623. Errata 5/5. test_check_match 14 passed. Project tests: 68 passed / 1 failed (known and documented) + 151 passed.
- **Leak trace:** no trace file was written, which means 0 opens outside the bundle.
- **Bundle integrity:** bundle MANIFEST.sha256 OK. The 23 MANIFEST.md hashes match, and the MANIFEST.md self-hash over its first 7,250 bytes is unchanged.
- **Independent number check (#18):** 1,170/1,170 MATCH over checkable tokens, 0 MISMATCH, 531 UNMAPPABLE (`independent_check/`; medium confidence: 54% matches by value alone; mutation catch 80%). See the "#18" section below.

**My 12 earlier stumbles, scored (7 FIXED, 3 PARTIAL, 2 STILL OPEN)**
1. FIXED. The bundle now ships README.md, REPRO.md, run_all.sh and `lab/` (code, cached extracts, hash registers). It ran with `/workspace/lab` hidden.
2. FIXED. `--out-dir` writes only to `out_rerun/`, and run_all refuses `provenance/`, `lab/` and non-empty directories.
3. FIXED. `tools/pathshim` relocates `/workspace/lab` in memory. All hash gates passed on unchanged frozen bytes, with the lab tree hidden.
4. FIXED. `lab/c_vfc_tests/` is shipped, and the PREREG gate read `../c_vfc_tests/common.py` inside the bundle (PREREG hash gate OK).
5. FIXED. `.venv` at the bundle root is accepted, with the pinned numpy/scipy enforced. REPRO says any venv path works.
6. PARTIAL. The clones are not shipped (documented in README "Scope"). The default CACHED run copies e1_headtree, e3_disclosures and a5_candidates
   instead of recomputing them; FULL mode recomputes all 11 only if you supply the 12+ GB of clones.
7. PARTIAL. README labels `provenance/paper_NUMBER_CHECK.md` (389) and `provenance/match.json` as stale and superseded, but the files are still pre-E4.
8. FIXED. README and REPRO state that run_all must end with paper check 592/0, and it does.
9. STILL OPEN. There is still no E4 stage: E4 numbers are checked against the frozen `e4_results.json`, a documented limit.
10. PARTIAL. The README caveat says 592/0 is not independent. An independent check now exists (#18: 1,170/1,170; medium confidence: 54% matches by value alone; mutation catch 80%), but it is not wired into run_all.sh.
11. FIXED. README/REPRO give "~2 min" and measured stage times; this run took 109 s.
12. STILL OPEN. The PDF build still depends on `/tmp/pandoc-3.14`; it is declared out of scope and was not rebuilt.

**New stumbles (4: 2 minor, 2 cosmetic)**
- N1 MINOR. In CACHED mode `--test` always reports "1 failed" (`test_sample_confirm::test_exclusion_covers_first_study_attempts` needs the un-shipped
  first-study clones). It is documented, but a stranger sees a red line. *Doc fix:* mark it skip/xfail in CACHED mode inside the wrapper (not in the frozen test).
- N2 MINOR. check_match's headline says `json_files_identical 9/9`, which counts the 2 cached copies as trivially identical. Only COMPARE.txt
  (9/11, 2 cached) gives the honest split. *Fix:* make check_match report "7 recomputed + 2 cached" in CACHED mode.
- N3 COSMETIC. The bundle `MANIFEST.md` is stale. It still says "`repro/run_all.sh` was not run as part of this packaging", and its table omits
  README, REPRO, run_all.sh, `lab/` and `tools/` (they are covered by MANIFEST.sha256 instead). *Fix:* add a pointer line saying MANIFEST.sha256 covers the rest.
- N4 COSMETIC. With `VFC_TRACE`, the trace file is created only on a leak, so "no file" means 0 leaks. That is undocumented, and the hook sees only Python opens.
  *Fix:* write a header line on start. The bwrap hidden-lab run above closes the gap.

## #18 — independent number check
Folder: `independent_check/` in this bundle, added 22 Nov 2026 at 7:19 PM ET.
- **Why there:** COLDSTART_ENGINEER/README say `MANIFEST.sha256` covers `lab/`, `tools/`, `provenance/` and `requirements.lock`. A new top-level folder
  changes no shipped file, and `sha256sum -c MANIFEST.sha256` was still OK afterwards.
- **Files:** `indep_number_check.py`, `mutation_test.py`, `indep_number_check.csv`, `INDEP_NUMBER_CHECK.md`, `MUTATION_TEST.md`.
- **Result** against `/workspace/scratch_coldstart/rerun2/vfc/out_rerun`: **1,170/1,170 MATCH over checkable tokens, 0 MISMATCH, 531 UNMAPPABLE**, out of 1,701 numeric tokens (this 22 Nov 7:19 PM ET run was on the pre-wording-fix PAPER.md; medium confidence: 54% matches by value alone; mutation catch 80%). A 23 Nov 2026, 9:19 AM ET re-run on the current canonical PAPER.md (sha256 12ece74f…) is 1,170/1,170 MATCH, 0 MISMATCH, 532 UNMAPPABLE of 1,702 tokens; the MATCH count is unchanged.
  Against the FULL-mode outputs the result is the same, with 0 cached sources.
- **Positive control:** I perturbed 242 previously matched decimals. **80% were flagged** (94 MISMATCH + 100 no-source), and 48 were missed, mostly bare scalars that collide with another leaf.
