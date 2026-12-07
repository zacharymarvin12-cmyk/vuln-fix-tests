# MANIFEST.md — c_vfc_tests_confirm paper v2 source bundle

Internal only. Nothing in this bundle is for public release.
Code licence: **TBD (pending user approval)**. This bundle does not carry an MIT (or any other) code licence.

## Build

- **Commands** (from `paper/`, one job at a time, under `nice -n 19`):
  1. `python3 check_numbers.py`  (writes `NUMBER_CHECK.md`; required result: 0 MISMATCH)
  2. `./build.sh`
- `build.sh` runs, sequentially:
  - `/tmp/pandoc-3.14/bin/pandoc` on `PAPER.md` → `PAPER.tex` (`--bibliography=references.bib --citeproc --csl=ieee.csl`, plus `header-includes.tex`)
  - `python3 postprocess.py` (moves the INTERNAL ONLY banner; wraps long paths in `\path{}`)
  - `/usr/local/bin/tectonic -X compile --keep-logs --keep-intermediates PAPER.tex`
- **Tool versions:** pandoc 3.14 (`/tmp/pandoc-3.14/bin/pandoc`); Tectonic 0.17.0 (`/usr/local/bin/tectonic`).
- **PDF build time (Critic wording-fix pass, PAPER.md:166):** 22 November 2026, 10:19:21 PM ET (America/New_York). PDF CreationDate is 03:19:21 UTC, which is that ET time. **30 pages.** The paper source was not edited in the 23 November 2026 doc-only pass, so the PDF was not rebuilt.
- **NUMBER_CHECK (this bundle's `NUMBER_CHECK.md`):** 594 MATCH / 0 MISMATCH / 0 unresolved extracted tokens. Two new logged rows (54% R6 bare-value share; 80% mutation catch) qualify the 1,170/1,170 independent-check figure; no paper-body number changed.
- Unified diff of the E4 `PAPER.md` edits, including Critic's 3 wording fixes: `paper/E4_SECTION.diff`.
- `repro/run_all.sh` was **not** run as part of this packaging or the E4 passes. E4 is **not** one of the nine result JSONs that script reproduces.
- **Figures / tables:** none were copied from `repro/run_all.sh` outputs. Table 10 is a markdown table in `PAPER.md`.
- **Canonical paper (23 November 2026):** bundle-root `PAPER.md` / `PAPER.tex` / `PAPER.pdf` (PAPER.md sha256 `12ece74fe7156d987f9a992ccec4b9f1d66e41246374d9987863f945d9dd46fe`). The copy under `lab/c_vfc_tests_confirm/paper/` is the frozen pre-wording-fix snapshot, hashed in `MANIFEST.sha256` and not deleted. See `LAB_PAPER_SNAPSHOT.md` and the bundle README. The two `PAPER.md` copies differ only at line 166.
- **NOTICE (24 November 2026, 10:14 AM ET):** bundle-root `NOTICE` records third-party data terms and repeats the DATA_LICENSES.md §1 attribution statement. It is **not** listed in `MANIFEST.sha256` (that file hashes `lab/`, `tools/`, `provenance/`, `requirements.lock`, and `PAPER.pdf` only; docs are excluded). Adding it does not change any hashed file. The hashed `repro/DATA_LICENSES.md` was not edited.
- **Independent check (re-run 23 November 2026, 9:19 AM ET) on the current PAPER.md:** 1,170/1,170 MATCH, 0 MISMATCH, 532 UNMAPPABLE of 1,702 tokens (medium confidence: 54% matches by value alone; mutation catch 80%).

## E4 provenance

- Official E4 estimates: `depth/E4_followup_window/out/e4_results.json`, copied to `provenance/e4_results.json`.
- SHA256 of the official file (also recorded in `E4_RESULTS.md`): `a0f67b69be9559687efe92369fde83d67fe838f17b2f08eb92a1a5eeeccde5e6`.

## Files

| file | sha256 | size (bytes) | source |
|---|---|---:|---|
| `PAPER.md` | `12ece74fe7156d987f9a992ccec4b9f1d66e41246374d9987863f945d9dd46fe` | 87371 | paper/PAPER.md — Canonical paper source (v2). Critic-approved wording fix at Results (PAPER.md:166): Critic's interval/SE described as close to the official figures (different seed and B = 1000), not as matching them to the reported precision. No number changes. sha256 unchanged in the 23 November 2026 doc-only pass. |
| `PAPER.tex` | `029e54fc32117b062be9dc6233d41c6bd9679bced6f1a1a366d66b999af190ff` | 112054 | paper/PAPER.tex — Pandoc-generated LaTeX after postprocess.py. Canonical copy. Unchanged in the 23 November 2026 doc-only pass. |
| `PAPER.pdf` | `0b64fe4c6e8457d7249a28da9631394a0c569f189039c123108031329d3e1987` | 175961 | paper/PAPER.pdf — Built 22 November 2026, 10:19:21 PM ET (America/New_York). 30 pages. Canonical copy. Not rebuilt (paper text unchanged this pass). |
| `references.bib` | `a47dab37c90134bfae320450d5f79ef1977fd2b1e457d43fb0d86cd7c059a0e5` | 7691 | paper/references.bib — Bibliography (unchanged in the E4 passes). Identical to the lab/ snapshot copy. |
| `NUMBER_CHECK.md` | `bfaea16863c1e74a0f150f74c50affa49c0bb0bd6d234067549cb5125197d23a` | 91664 | paper/NUMBER_CHECK.md — Re-run 23 November 2026, 9:20 AM ET: 594 MATCH / 0 MISMATCH / 0 unresolved tokens. Two logged rows added for the 54% and 80% independent-check confidence figures; no paper-body number changed. |
| `REFERENCES_CHECK.md` | `65f0430af413ab1bdb19f1efb1d98ae34f2b6f6198e621a9cacfc873bca546d8` | 3224 | written in the packaging turns — Written in the 22 November 2026 packaging turn; bib URL/DOI check not re-run in the E4 or 23 November doc-only passes (no new bib entries). |
| `ERRATA.md` | `f44476c760cb5888f89ac906ddec4b02a77dc9f8ef5926c1babe38ecd590e486` | 4461 | written in the packaging turns — Five RESULTS-file text errata, the E4 same-commit check interval note, and a log of the 22 November 2026 PAPER.md:166 wording fix (Critic-approved; no number changes). |
| `LAB_PAPER_SNAPSHOT.md` | `1b2f400941994abf80b5d208cea562dba91505990cc5e8b109ea2bcba1c84b96` | 1373 | written 23 November 2026 — Marks lab/c_vfc_tests_confirm/paper/ as the frozen pre-wording-fix snapshot (hashed in MANIFEST.sha256). Canonical paper is the bundle-root PAPER.*. Placed outside lab/ so MANIFEST.sha256 still verifies. |
| `independent_check/INDEP_NUMBER_CHECK.md` | `1490194ce5074a54c5994cf8c516f7a06897ed02b91bab59f5060da9c4a63466` | 4892 | Re-run of indep_number_check.py, 23 November 2026, 9:19 AM ET, on canonical PAPER.md sha 12ece74f…. 1,170/1,170 MATCH, 0 MISMATCH, 532 UNMAPPABLE of 1,702 tokens (medium confidence: 54% bare-value R6; mutation catch 80%). |
| `independent_check/indep_number_check.csv` | `3054492218db375beaf894968e3f2bec492f957133909d044faf617eec27239c` | 416794 | CSV from the same 23 November 2026, 9:19 AM ET re-run (1,702 token rows + header). |
| `independent_check/README.md` | `4ae17687598c419a65d3a34d082614b4d91dd42c9fc62a6ca914d2e5e1eef669` | 1702 | Updated 23 November 2026 with the re-run counts (1,702 / 532) and the medium-confidence qualifier. |
| `independent_check/WRITER_TOKEN_AUDIT.md` | `f1034dcfcaa3239ad4a709e91fdfa8226a66ff6b81330b93bed05a75b9186cee` | 5548 | Writer audit of the seven 'no source value' tokens, plus a 23 November 2026 consistency note after the re-run (same seven tokens; extra token is the second B = 1000 on line 166). |

## Provenance (Engineer repro outputs, plus E4 official JSON)

| file | sha256 | size (bytes) | source |
|---|---|---:|---|
| `provenance/paper_NUMBER_CHECK.md` | `670763375ec5139c8e33e27f898b153aaab9edc90d778d869c4b718f786b483c` | 59206 | repro/out/paper_NUMBER_CHECK.md — Engineer paper_check at 11:10 AM ET 22 November 2026: 389 MATCH / 0 MISMATCH (pre-E4 paper text). |
| `provenance/derived.json` | `9dacac5bea4980acb8afcedf4219f5a65885ee20a2993c8f8cfbfb249851aa91` | 3237 | repro/out/derived.json — Engineer derived quantities from the 22 November cached-path run. |
| `provenance/errata_resolved.json` | `b991e471c1f68378b8954064e8af9e300826400b0d45714490f489bdad495443` | 1317 | repro/out/errata_resolved.json — Engineer errata check: 5 of 5 resolved. |
| `provenance/match.json` | `58c7b1398522cb686ba4dcb141911740938c7bdefbc69c1681787bf32f230d06` | 255685 | repro/match.json — Engineer match table: 545 MATCH / 623 result tokens; 9/9 JSONs identical. Does not include E4. |
| `provenance/results.json` | `864a316ad588cf7046733234aa815badef7d04ed1a51dd336bfddc79afacdded` | 2710 | repro/out/results.json — Reproduced confirmatory results JSON. |
| `provenance/gate0_results.json` | `7ed653e511e2d418d93e98e82d7fd2c188771c61e8ca1aa31910c2200934ec91` | 777 | repro/out/gate0_results.json — Reproduced GATE0 results JSON. |
| `provenance/a5_results.json` | `b9e2b3f254d31c57eeac890e67db959364fe761483501bf1eb04e6c8d28ed1df` | 786 | repro/out/a5_results.json — Reproduced A5 results JSON. |
| `provenance/e1_results.json` | `5ac01cfcdd7231feb5cefb0583f78f8803a1f34a833047a7a1d93a53bd27d638` | 2362 | repro/out/e1_results.json — Reproduced E1 results JSON. |
| `provenance/e1_report.json` | `5a8e5a1dd2f9417efc35e09ac6db36f2cfc69d78c2bd790e391c79d792f50360` | 839 | repro/out/e1_report.json — Reproduced E1 report JSON. |
| `provenance/e1_headtree.json` | `1cb27121334eae8eedba6cbe5d7dc647713142401b444d9d0c04cc09d3a4feb3` | 26981 | repro/out/e1_headtree.json — Reproduced E1 head-tree JSON. |
| `provenance/e2_results.json` | `f85ad2f9984ffd7eae46268c4bb107dbfc13413d1a4f1215c9f5212907474647` | 3969 | repro/out/e2_results.json — Reproduced E2 results JSON. |
| `provenance/e3_results.json` | `7471ec2d7a20ae4f08a672518cf330f6845cb04db1b511385f23f499e9fc3f46` | 1109 | repro/out/e3_results.json — Reproduced E3 results JSON. |
| `provenance/e3_disclosures.json` | `40e7aa7835b91c2b7b712d8b8613b83b9a364728abb69d506eb825c4f1d4dcb8` | 3478 | repro/out/e3_disclosures.json — Reproduced E3 disclosures JSON. |
| `provenance/timings.jsonl` | `1ea2ce2c4171a53eafd637e9ac9a61d84f728defb0722e99575bd2f8224f75cc` | 2230 | repro/out/timings.jsonl — Per-stage wall/CPU for the 22 November cached-path run. |
| `provenance/run_all_20261122.log` | `40cb7ed98dea136db34abeb1a4eeb564d71c8211bf2362b82549d4e122a930c3` | 2572 | repro/out/run_all_20261122.log — Log of the 22 November cached-path run. TOTAL wall 247 s. |
| `provenance/e4_results.json` | `a0f67b69be9559687efe92369fde83d67fe838f17b2f08eb92a1a5eeeccde5e6` | 4614 | depth/E4_followup_window/out/e4_results.json — Official E4 results JSON. sha256 a0f67b69be9559687efe92369fde83d67fe838f17b2f08eb92a1a5eeeccde5e6. |

## This manifest

| file | sha256 | size (bytes) | source |
|---|---|---:|---|
The `MANIFEST.md` sha256 and size in the next row are of this file through the previous line (lines 1–72): everything except its own row. The earlier wording that the self-hash excludes “this section” was incorrect. Recompute `sha256sum MANIFEST.md` on the bundled file if a hash of the complete file is required.
| `MANIFEST.md` | `c045c35415d85e0c642e91969ece291e957894bdcaa61aab0cf0a903b12671e9` | 10183 | written in the packaging turns — Self-hash is of lines 1–72, everything except this row. Updated 24 November 2026, 10:14 AM ET to note that bundle-root NOTICE is unhashed. |
