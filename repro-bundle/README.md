# vfc paper v2 — self-contained source + reproduction bundle

Internal only. Licence: **TBD (pending user approval)**. Do not publish. Built by Engineer, 22 Nov 2026 (America/New_York).

## What is here
| Path | What |
|---|---|
| `PAPER.md`, `PAPER.tex`, `PAPER.pdf`, `references.bib` | the paper (unchanged; covered by `MANIFEST.md`, incl. its self-hash) |
| `NUMBER_CHECK.md`, `ERRATA.md`, `REFERENCES_CHECK.md` | claim check (594 MATCH / 0 MISMATCH; includes two logged independent-check confidence rows), the 5 text errata, reference check |
| `provenance/` | the SHIPPED outputs of the 22 Nov reference run (never written by `run_all.sh`) |
| `lab/` | everything the rerun reads, copied as real files (no symlinks): `lab/c_vfc_tests_confirm/` (frozen code, hash registers, cached extracts, labels, paper source, the `repro/` package), `lab/c_vfc_tests/` (first-study code + `sample_order.json`, needed by the hash gates), `lab/_lib/stats.py` (vendored, sha256 69499f0b…35fc) |
| `tools/pathshim/` | relocates the frozen code's hard-coded `/workspace/lab` paths to `lab/` in memory (see REPRO.md §3) |
| `tools/compare_outputs.py` | leaf-by-leaf JSON comparison of a rerun with `provenance/` |
| `tools/build_pdf.sh` | OPTIONAL PDF rebuild (pandoc + tectonic); skips with a message and exit 0 if either is missing (added 23 Nov 2026) |
| `run_all.sh` | one command: venv check, hash checks, all stages (incl. `e4_score`), MATCH table, errata check, comparisons, independent number check, optional PDF rebuild |
| `requirements.lock` | hash-pinned Python environment (numpy 2.5.5, scipy 1.18.1, pytest 8.3.4) |
| `MANIFEST.sha256` | sha256 of every file in `lab/`, `tools/`, `provenance/`, `requirements.lock` and the shipped `PAPER.pdf`; checked by `run_all.sh` |
| `COLDSTART_ANALYST.md`, `COLDSTART_ENGINEER.md` | independent cold-start reports (before / after this bundle was made self-contained) |

## Quick start (Linux, Python 3.13, git; no network after the pip install)
```bash
cd <this bundle>
python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock
./run_all.sh --out-dir ./out_rerun          # ~2 min; add --test for the project test suites, --no-pdf / --no-indep to skip those steps
```
Everything goes to `--out-dir` (default `./out_rerun`); a non-empty dir is refused unless `--force`; `provenance/` and `lab/` are refused.
Expected end of the log: check_match `545 MATCH / 623`, `errata resolved 5/5`, paper check `592 MATCH / 0 MISMATCH`, and
`SUMMARY: 10/12 recomputed JSONs identical on every non-machine leaf; cached (not recomputed): 2` (provenance/), then
`SUMMARY: 3/3 ...` for the E4 JSONs against the frozen `depth/E4_followup_window/out/`, the independent check line, and the PDF step.

**PDF.** `PAPER.pdf` is shipped pre-built: sha256 `0b64fe4c6e8457d7249a28da9631394a0c569f189039c123108031329d3e1987`, 30 pages, in
`MANIFEST.sha256`. pandoc is NOT required: the run's last step calls `tools/build_pdf.sh`, which rebuilds into `<out-dir>/pdf/` only if
pandoc and tectonic are found (PATH, or `PANDOC=` / `TECTONIC=`); otherwise it prints `PDF rebuild SKIPPED: ...` with the shipped
PDF's path and sha256 and the run still exits 0. With pandoc 3.14 + tectonic 0.17.0 the rebuild is byte-identical to the shipped PDF
(SOURCE_DATE_EPOCH pinned to the 22 Nov 10:19:21 PM ET build; checked 23 Nov 2026).

## Scope — read this (what the bundle does and does NOT reproduce)
The bundle reproduces from the **cached extracts** shipped in `lab/` (`out/matched.json`, sealed keys, labels, `out/gate0_lines.json`,
`depth/out/e1_matched.json`, `depth/out/e3_classified.json`, `depth/out/eco_map.json`, `depth/data/*.json`, ...). It does NOT re-clone
or re-extract from git. The inputs below are **not shipped** because of size:

| Not shipped | Size | Needed only for |
|---|---|---|
| `lab/c_vfc_tests_confirm/repos/` (450 bare blobless clones) | 8.8 GB | `a5_candidates` (the "82 inline-only candidates"), `e3_disclose`, the E4 git-log flag extraction, re-extraction |
| `lab/c_vfc_tests_confirm/depth/repos/` (300 clones) | 3.4 GB | E1-b HEAD-tree recompute (`e1_headtree.json`) |
| `lab/c_vfc_tests_confirm/depth/data/raw/` (MoreFixes dump) | 3.3 GB | `provenance` stage (size/mtime/md5 facts only) |
| `lab/c_vfc_tests/data/osv_*.zip` (OSV snapshot, 18 Nov 2026) | 294 MB | `provenance` stage, `eco_map` rebuild |
| `lab/c_vfc_tests/repos/` (first-study clones) | 871 MB | one sampling-frame test (`test_sample_confirm.py::test_exclusion_covers_first_study_attempts`) |

So, of the **9 result JSONs**: **7 are recomputed** (results, a5_results, gate0_results, e1_results, e1_report, e2_results, e3_results)
and were byte-identical to `provenance/` in the cold start; **2 are copied from the cached extracts, not recomputed**
(`e1_headtree.json`, `e3_disclosures.json`), and `a5_candidates.json` is likewise copied. `run_all.sh` lists every copied file in
`<out-dir>/CACHED_NOT_RECOMPUTED.txt` and appends that list to `<out-dir>/MATCH.md`; `compare_outputs.py` tags them `CACHED`.
check_match's own "json_files_identical 9/9" therefore includes the 2 cached files trivially. No substitute data is faked.
FULL mode: if you place the clones at the paths above (real dirs or symlinks), `run_all.sh` detects them and also runs
`a5_candidates`, the HEAD-tree recompute, `e3_disclose` and (with raw + OSV zips) `provenance`.
Verified 22 Nov 2026 on a scratch copy with the clones symlinked in read-only: FULL mode gave **9/9 result JSONs + derived +
errata_resolved byte-identical** to `provenance/`, `a5_candidates.json` byte-identical to the cached copy (82 candidates, 0 failed git diffs), 201 s.

**E4 (stage `e4_score`, added 23 Nov 2026).** Runs the frozen `depth/E4_followup_window/e4.py` functions (E4.sha256 gate,
anchors → gate0 → main_analysis) plus the post-hoc S3 of `posthoc_s3_conf_top5.py`, writing `e4_gate0.json`, `e4_results.json`,
`posthoc_s3_conf_top5.json`; `paper_check` now reads E4 from these regenerated files. The per-anchor git-log flags (15,541 anchors) need
`repos/`, so in CACHED mode they come from the **cached extract** `lab/c_vfc_tests_confirm/repro/cached/e4_flags.json` (3.8 MB, sha256
ad712143…dc03e2, written by `e4_score` in FULL mode on 23 Nov 2026 from the lab's 450 clones); everything after the extraction
(gate0, all bootstrap estimates, guards, decision, post-hoc S3) is recomputed. That FULL run gave all three E4 JSONs leaf-identical to
the frozen ones (only mem/wall_s differ). In FULL mode the stage re-extracts (~6 min, one core) and refuses if the flags differ from the cache.

Other limits (unchanged from the project): The 594/0 in `NUMBER_CHECK.md` is **not an independent check**:
`paper/check_numbers.py` hard-codes most claim statuses as MATCH; only its asserts and token whitelist compute. Run-time fields
(`cpu_s`, `wall_s`, timings) are machine-dependent and excluded from comparisons. The independent check (`independent_check/`, Analyst #18) now runs at the end of
`run_all.sh` (`--no-indep` skips it); it still reads E4 from the frozen E4 JSONs, which the E4 compare shows leaf-identical to the regenerated ones.

## Known stale items (labelled, not changed — shipped records)
- `provenance/paper_NUMBER_CHECK.md` (389 MATCH) and `provenance/match.json` predate the E4 section; superseded by
  `NUMBER_CHECK.md` (594/0). A rerun writes the current versions to `<out-dir>/paper_NUMBER_CHECK.md` and `<out-dir>/match.json`.
- `provenance/e1_report.json` carries the stale pre-W1 safe line (see repro REPRO.md).
- The 5 text errata stay MISMATCH in check_match (frozen RESULTS records); `errata_resolved` confirms all 5 corrected values.

See `REPRO.md` for the stage list, the path relocation, the exact verification and the environment.

## Canonical paper copy

The **canonical** paper is at the bundle root: `PAPER.md`, `PAPER.tex`, `PAPER.pdf` (plus `NUMBER_CHECK.md`, `references.bib`). Root `PAPER.md` sha256 is `12ece74fe7156d987f9a992ccec4b9f1d66e41246374d9987863f945d9dd46fe`. That is the packaging tree Critic spot-checked, including the :166 wording fix. The copy under `lab/c_vfc_tests_confirm/paper/` is a **frozen pre-fix snapshot**, hashed in `MANIFEST.sha256`; it was not deleted, so that manifest still verifies. It still has the old “to the reported precision” wording at PAPER.md:166. See `LAB_PAPER_SNAPSHOT.md`.
