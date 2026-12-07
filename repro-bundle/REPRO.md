# REPRO.md — vfc paper v2 bundle

Internal only. Licence TBD (pending user approval). Engineer, 22 Nov 2026 (America/New_York).
Reference package: `c_vfc_tests_confirm/repro/` in the lab project (its REPRO.md is copied to `lab/c_vfc_tests_confirm/repro/REPRO.md`).
This bundle is that package made relocatable and self-contained for the CACHED-extract path. Read README.md "Scope" first.

## 1. Rerun
```bash
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock    # or: uv venv --python 3.13 .venv && uv pip install --python .venv/bin/python -r requirements.lock
./run_all.sh --out-dir ./out_rerun [--test] [--python PATH] [--force] [--no-pdf] [--no-indep]
```
One core, `nice -n 19`, `OMP_NUM_THREADS=1`, peak RSS < 0.2 GB. Cold start measured 22 Nov 2026: venv + install 8 s, run ~2 min
(gate0 ~50 s, e3_score ~50 s, the rest seconds). 23 Nov 2026 with `e4_score` (~3 s cached), the independent check and the PDF step: 111 s (no pandoc) / 137 s (`--test`, PDF rebuilt). Any venv path is accepted, but the run refuses a non-venv interpreter or numpy/scipy
other than 2.5.5 / 1.18.1.

## 2. What run_all.sh does (in order)
1. `lab/c_vfc_tests_confirm/repro/MANIFEST.sha256`: pin of the vendored `lab/_lib/stats.py` (69499f0b…35fc), path relative to `repro/`.
2. `MANIFEST.sha256` (bundle root): every shipped code/data/output file; any change aborts.
3. Stages (frozen project code, imported unchanged; outputs to `--out-dir`, scratch copies of inputs to `<out-dir>/work/`):
   `main_score` (PREREG gate) → `a5_score` → [`a5_candidates`, FULL only] → `gate0_score` (GATE0 gate) → `e1_score` (DEPTH_PLAN gate;
   HEAD-tree recompute FULL only, else cached) → `e2_score` → `e3_score` (E3 gate; `e3_disclose` FULL only, else cached) → `e4_score` (E4.sha256 gate; git-log flags re-extracted
   from `repos/` in FULL mode, else read from `repro/cached/e4_flags.json`; gate0/estimates/decision/post-hoc S3 always recomputed) → `derived`
   → `paper_check` (paper/check_numbers.py against the reproduced JSONs → `<out-dir>/paper_NUMBER_CHECK.md`) → [`provenance`, FULL + raw + OSV].
4. `check_match.py` → `<out-dir>/MATCH.md`, `<out-dir>/match.json`; `errata_resolved.py` → `<out-dir>/errata_resolved.json` (+ MATCH.md §5);
   `test_check_match.py` (14 tests); optional `--test`: the project suites (`test_*.py`, `depth/test_*.py`).
5. `tools/compare_outputs.py provenance/ <out-dir>` → `<out-dir>/COMPARE.txt` (now incl. e4_results.json); the same tool against the frozen
   `depth/E4_followup_window/out/` → `<out-dir>/COMPARE_E4.txt` (e4_gate0, e4_results, posthoc_s3_conf_top5).
6. `independent_check/indep_number_check.py --outputs <out-dir>` → `<out-dir>/independent_check/` (skip: `--no-indep`).
7. `tools/build_pdf.sh <out-dir>` → `<out-dir>/pdf/` (skip: `--no-pdf`). Optional: if pandoc or tectonic is missing it prints
   `PDF rebuild SKIPPED`, the shipped `PAPER.pdf` path and sha256 (0b64fe4c…1987), and returns 0; a failed rebuild never fails the run.
Hash gates PREREG / GATE0 / A5 / DEPTH_PLAN / E3 / E4 all run on the bundle copies of the frozen files (byte-identical to the project).

## 3. Path relocation (why no frozen file was edited)
The frozen modules hard-code `/workspace/lab/...` (e.g. `a5.py` HERE, `common_confirm.py`, `decide.py`, `gate0.py`,
`paper/check_numbers.py` ROOT). They are hash-registered, so editing them would break the gates. `run_all.sh` puts
`tools/pathshim` on PYTHONPATH; its `sitecustomize.py` rewrites the string `/workspace/lab` → `<bundle>/lab` **in memory** when a
Python source file under `<bundle>/lab` is imported (no bytecode cache). `paper_check.py` does the same for the source it execs.
Leak test: with `VFC_TRACE=<file>`, every file open under `/workspace/lab` outside the bundle is logged. The cold start from
`/workspace/scratch_coldstart/c_vfc_bundle/` logged **0** such opens.
The repro wrappers (not frozen) were changed, all marked `# BUNDLE:` — `stages/_common.py` (PROJ from `__file__`, OUT/WORK from
`$VFC_OUT`, any pinned venv, CLONES detection), `stages/e1_score.py` + `stages/e3_score.py` (cached fallbacks), `stages/paper_check.py`,
`stages/provenance.py` (OSV glob), `check_match.py` + `errata_resolved.py` (write to `$VFC_OUT`), `test_check_match.py` (relative pin),
`MANIFEST.sha256` (relative path). Added: `repro/cached/a5_candidates.json` (the 22 Nov reference output).
23 Nov 2026: added `stages/e4_score.py` and `repro/cached/e4_flags.json`; `stages/paper_check.py` points its two E4 paths at the
regenerated files. The frozen `e4.verify()` reads `/workspace/lab/_lib/stats.py` from the TEXT of E4.sha256, which the import shim cannot
reach, so `e4_score` execs the frozen verify() source with two in-memory substitutions (each asserted to match exactly once) that map that
prefix to `<bundle>/lab`; E4.sha256 itself and every hashed file stay byte-identical. `tools/compare_outputs.py` also treats `peak_rss_gb`
and `min_avail_gb` (E4 memory samples) as machine fields.

## 4. Verification result (cold start, 22 Nov 2026)
See `COLDSTART_ENGINEER.md`. All numeric leaves of the 7 recomputed result JSONs + derived.json + errata_resolved.json are
byte-identical to `provenance/`; 2 of the 9 result JSONs are cached copies (not recomputed); paper check 592/0; check_match 545/623.
FULL mode (clones symlinked into a scratch copy): all 9 result JSONs byte-identical, 0 cached; 201 s.

23 Nov 2026 (Engineer; E4 stage + optional PDF), fresh /tmp copies under `bwrap --tmpfs /workspace/lab`, one core, nice 19:
8 recomputed result JSONs (the 7 above + e4_results) + derived + errata_resolved identical to `provenance/` on every non-machine leaf
(`SUMMARY: 10/12 ...; cached 2`); e4_gate0 / e4_results / posthoc_s3_conf_top5 leaf-identical to the frozen `depth/E4_followup_window/out/`
(only mem/wall_s differ); paper check 592/0 (now against the regenerated E4); check_match 545/623, errata 5/5; independent check
1,170/1,170 MATCH, 0 MISMATCH, 532 UNMAPPABLE of 1,702 tokens (medium confidence: 54% matches by value alone; mutation catch 80%); PDF rebuild byte-identical (0b64fe4c…1987) with pandoc 3.14, and
`PDF rebuild SKIPPED` + exit 0 with no pandoc. Leak trace 0 (positive control logged). Details: `COLDSTART_ENGINEER.md` §23 Nov.

## 5. Environment
Debian 13, x86_64, CPython 3.13.5, git 2.47.3 (only for FULL mode), numpy 2.5.5, scipy 1.18.1, pytest 8.3.4 (+ iniconfig 2.3.1,
packaging 26.3, pluggy 1.7.0), all hash-pinned in `requirements.lock`. No paid resources, no network after install.
