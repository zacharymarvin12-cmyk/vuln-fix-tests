# REPRO — vfc paper v2 (c_vfc_tests_confirm + DEPTH E1/E2/E3) reproducibility package

INTERNAL ONLY. Built by Engineer, Sat 21 Nov 2026 (3:08–~3:45 PM ET; follow-up 4:17–~4:45 PM ET: clone HEADs, stats.py pin,
A5 candidate count scripted, UNSCRIPTED status, draft licences, fetch script). Nothing in `out/`, `depth/out/`, `logs/`, `labelling/`,
`data/`, `paper/` or any frozen/hashed file was changed: the package only imports the frozen code and writes under `repro/`.

## 1. Rerun (one command)
```
cd /workspace/lab/c_vfc_tests_confirm/repro
./run_all.sh            # cached data -> repro/out/*.json, MATCH.md, match.json  (~2 min)
./run_all.sh full       # + E3 classifier re-derived from local clones, + main/E1 extract on the first 15 repos (~5.5 min)
FULL_N=all ./run_all.sh full   # whole re-extraction from local clones (projected ~10 min more; not run, see §4)
./run_all.sh test       # project test suites + known-answer smoke runs in the pinned venv
./run_all.sh heads      # re-record per-clone HEADs -> clone_heads.tsv (not part of the default run)
./fetch_data.sh         # DRY RUN: prints the commands that re-download OSV + MoreFixes and re-clone at the recorded HEADs
```
Every mode first verifies `MANIFEST.sha256` (hash-pin of `/workspace/lab/_lib/stats.py`, sha256
`69499f0bc63043e1b205ecfe8dfcd2613df1e0decc8a44e43c033cc2fc0735fc`) and aborts with exit 2 and a loud message on mismatch.
`check_match.py` re-checks it independently (exit 1, `MANIFEST HASH MISMATCH`); tested in `test_check_match.py`.
If `.venv` is missing: `uv venv --python 3.13.5 .venv && uv pip install --python .venv/bin/python -r requirements.lock`.
A `Makefile` mirrors these targets, but GNU make is not installed on this box, so `run_all.sh` is the entry point.
Every stage runs at nice 19, `OMP_NUM_THREADS=1`, one core, peak RSS < 0.2 GB (no `cpu.lock` needed), with
`GIT_NO_LAZY_FETCH=1` so the blobless clones can never fetch from GitHub. Each stage refuses to run outside `repro/.venv`.
Each frozen phase's own hash gate runs first (PREREG.sha256 via `run.gate()`, GATE0.sha256, DEPTH_PLAN.sha256, E3.sha256): all OK.

## 2. What is recomputed, from what
| stage (`repro/stages/`) | frozen code called | cached input (copied to `repro/work/`) | output `repro/out/` |
|---|---|---|---|
| main_score | `run.score(out, lab)` | `out/matched.json`, `out/label_key.SEALED.json`, `labelling/labels.csv` | results.json |
| a5_score | `a5.score()` with `a5.HERE` → work dir | `out/a5_key.SEALED.json`, `labelling/a5_labels.csv` | a5_results.json |
| a5_candidates | `a5.select_inline` + `a5.added_rs_test_lines(a5.rs_diff(...))` over the arm-blind yp = 0 pool (same as `a5.build()`, which is NOT called); failed `git diff` calls counted | `out/matched.json`, local clones (offline), sealed A5 key for comparison | a5_candidates.json |
| gate0_score | `gate0` pure functions, same order as `gate0.main()` | `out/matched.json`, `out/gate0_lines.json` (lines-changed cache) | gate0_results.json |
| e1_score | `e1.score(out=…)`, `e1_report.headtree()` (git ls-tree, trees only) + `report()` | `depth/out/e1_matched.json`, `depth/data/e1_frame.json`, `depth/repos` | e1_results.json, e1_report.json, e1_headtree.json |
| e2_score | `e2.run()` as in `e2.py __main__` | both matched tables, `depth/out/eco_map.json`, E1 languages | e2_results.json |
| e3_score | `e3.score_core()` as in `e3.score()`; then `depth/e3_disclose.py` unchanged, cwd = work dir | `depth/out/e3_classified.json`, E3 key + labels, gate0 lines; local clones (offline) | e3_results.json, e3_disclosures.json |
| derived | new code (counts/ratios quoted in the RESULTS text but not in any result JSON) | same inputs + reproduced JSONs | derived.json |
| paper_check | `paper/check_numbers.py`, JSON paths pointed at `repro/out/` in memory | reproduced JSONs | paper_check.json, paper_NUMBER_CHECK.md |
| provenance | new code (file dates, hashes, OSV sources of the cases) | OSV zips, heads, clones metadata | provenance.json |
| full_e3_classify (optional) | `e3.classify_all()`; prefetch replaced by an offline missing-blob counter | local clones | full_e3_classify.json |
| full_main_extract_subset (optional) | `run.extract()` and `e1.extract()` on the first `FULL_N` repos | local clones | full_extract_N15.json |

Not recomputed (need network or long git walks; their outputs are the cached inputs above): `--clone` phases (GitHub), A5 packet
packet build (`a5.py --build`; its candidate count is now re-derived by `a5_candidates`, but packets are not rebuilt), GATE0 lines-changed table (blob fetches from
GitHub during the original run), E1 frame build from the 3.3 GB MoreFixes dump (`e1_frame.py`), packet building for the blind labels.
Seeds are the frozen ones (20261119 bootstrap/sampling, 20261120 A5/E1 frame, 20261121 E3 packets); B = 2000 everywhere.

## 3. Result
- **All 9 reproduced JSONs are identical to the originals** (every numeric leaf; whole-JSON equality): results, a5_results,
  gate0_results, e1_results, e1_report, e1_headtree, e2_results, e3_results, e3_disclosures.
- **MATCH table** (`MATCH.md`, `match.json`, built by `check_match.py`): 545 MATCH / 623 result tokens in RESULTS.md and
  E1/E2/E3_RESULTS.md; 5 MISMATCH, all text errors in the RESULTS files (no estimate differs); 71 NOT_REPRODUCED
  (run-log facts, first-study values, planning-screen values, frame/provenance parameters); 2 UNSCRIPTED; 91 further tokens are
  constants, dates or identifiers.
- **Unscripted counts.** A5 "82 inline-only candidates" is now scripted (`stages/a5_candidates.py`, 66 s, offline). It finds
  82 of 13,384 commits with 0 failed git diffs, and the 30 it selects equal the sealed A5 key's inline-only set, so it is a MATCH.
  Two counts stay **UNSCRIPTED** because no script or definition was ever recorded, and writing one now would be a new
  definition, not a reproduction:
  - E3 "14/100 packets contain security words" was Critic's read. REVIEW_PLAN.md lists the words only as "cve, xss, injection…".
  - E3 "44" looser config-name matches came from an ad hoc pattern that was never saved.
  The 5 MISMATCHES: RESULTS.md §3 "0 of the 120 gate packets were inline-only" (it is 1: L103) and §6.3 "0 inline-only packets";
  RESULTS.md §3 "53" production-only notes (it is 51 + 2 other notes); RESULTS.md §4 CP lower bound "0.908" (0.90749 → 0.907);
  E1_RESULTS.md header "0.129", Critic's separate recompute (registered 0.1303 → 0.130). All five are already logged in
  `paper/NUMBER_CHECK.md` (C1, C6, C7 and errata), and PAPER.md uses the corrected values.
- **Optional full checks:** E3 classifier re-derived offline for all 6,676 commits: identical (2 blobs missing locally in 1 repo; no
  effect), and E3 re-scored on it: identical. Main and E1 re-extraction of the first 15 repos each: cases, issue controls and all-fix
  controls identical (103/299/419 and 58/184/274 rows).
- **Paper:** `paper/check_numbers.py` run against the reproduced JSONs: exit 0, all its rounding asserts pass, "373 MATCH / 0 MISMATCH".
  Caveat: most of its 373 rows are written with a hard-coded `status="MATCH"` (default of `add()`); only its ~40 `assert` lines and
  the token whitelist actually compute. Independent weak sweep: 956 of 1,113 PAPER.md numeric tokens (integers ≥ 10 and all decimals)
  equal some reproduced value at printed precision; the 157 others are dates, run facts, first-study and prior-art numbers (listed in match.json).
- **Tests in the pinned venv:** project suites 69 passed (main: test_a5, test_common_confirm, test_decide, test_gate0,
  test_sample_confirm) + 151 passed (depth: test_decide_depth, test_e1_report, test_e3, test_e3_decide); `test_check_match.py` 11 passed;
  (14 after the follow-up: + manifest pin, tamper/missing failure, UNSCRIPTED count); smoke known-answer runs `run.py --smoke go/kill` → GO/KILL as expected, `e1.py --smoke go/kill` → expected calls.

## 4. Runtime on this box (measured Sat 21 Nov 2026, 3:27–3:33 PM ET, `./run_all.sh full`)
Hardware: 8 vCPU Intel Xeon (KVM guest), 15 GiB RAM, Debian 13, kernel 6.12.113+; everything single-core at nice 19 while other lab
jobs shared the box.

| stage | wall s | CPU s | peak RSS MB |
|---|---|---|---|
| main_score | 1.7 | 1.6 | 56 |
| a5_score | 0.6 | 0.5 | 92 |
| gate0_score (2 × B=2000 bootstraps incl. FE-LPM) | 44.3 | 43.9 | 60 |
| a5_candidates (13,384 git diffs, offline; in the default run since the follow-up) | 43.2 (65.7 on first, cold-cache run) | 40.0 | 40 |
| clone_heads (750 × rev-parse + log, follow-up) | 9.5 | 2.2 | 13 |
| e1_score + headtree/report | 3.5 | 2.9 | 95 |
| e2_score | 1.8 | 1.8 | 76 |
| e3_score (joint bootstrap + FE guard) | 42.2 | 41.9 | 69 |
| e3_disclose (git, offline) | 21.6 | 20.6 | 69 |
| derived + paper_check + provenance + check_match | ~3.5 | ~3.3 | 192 |
| **`./run_all.sh` total (cached path)** | **≈ 120** before the follow-up; **167** with a5_candidates (re-run 4:24–4:27 PM ET) | | < 200 |
| full_e3_classify (6,676 commits from clones) | 63.3 | 63.6 | 158 |
| full_e3_rescore (+ restore of the cached-input E3 outputs) | 125.1 | 123.0 | 158 |
| full main extract, 15 repos | 9.6 | 9.6 | 166 |
| full E1 extract, 15 repos | 8.5 | 8.7 | 176 |
| **`./run_all.sh full` total** | **326** | | |

Full re-extraction (`FULL_N=all`) projected from the 15-repo subset against the original per-repo timings: main ~416 s
(original 929 s), E1 ~152 s (original 308 s); not run. Venv size 182 MB; work + out < 10 MB.

## 5. Environment (pinned: `requirements.lock`, with hashes)
CPython 3.13.5 (`/usr/bin/python3.13`), venv by uv 0.13.8; numpy 2.5.5, scipy 1.18.1 (same versions as the system python3 that
produced the original outputs), pytest 8.3.4 (+ iniconfig 2.3.1, packaging 26.3, pluggy 1.7.0). git 2.47.3. The code imports only
numpy, scipy (`scipy.stats.beta`, A5) and the standard library, plus three files outside this project:
`/workspace/lab/_lib/stats.py` (sha256 69499f0b…35fc, not covered by any project hash file; pinned in `repro/MANIFEST.sha256` and verified on every run), `../c_vfc_tests/common.py` (96e0aa77…3772)
and `../c_vfc_tests/decide.py` (d72c8c90…dbbdb); the last two are pinned in PREREG.sha256 and checked by `run.gate()`.

## 6. Data provenance
| data | source | access / snapshot | used for |
|---|---|---|---|
| OSV ecosystem exports `osv_{PyPI,npm,Go,Maven,crates.io,Packagist,RubyGems,NuGet}.zip` (306 MB, in `../c_vfc_tests/data/`) | OSV.dev GCS bucket `osv-vulnerabilities` (free, no sign-up) | snapshot taken 18 Nov 2026 between ~2:45 PM ET (newest record inside the zips, npm) and ~6:16 PM ET; the file mtimes (6:16–6:19 PM ET) reflect the box restore, not the download. No fetch log or script exists; the URL pattern `gs://osv-vulnerabilities/<ECO>/all.zip` comes from SCREEN.md and the saved docs (Computer Systems, repro/NOTES_from_CS.md). sha256 per zip in `out/provenance.json` | sampling frame (repos with ≥ 5 OSV fix commits), case commit identities, FIX type |
| advisory sources behind the 3,752 cases | GHSA 3,707 cases, PYSEC 647, GO 529, RUSTSEC 37 (a case can have several); 45 cases have no GHSA reference; no MAL/DRUPAL | as above | case identities |
| `data/heads.json` | `git ls-remote HEAD` of the 900 frame repos | 18 Nov 2026 10:10 PM ET (2026-11-19T03:10:47Z) | outcome-blind de-duplication only |
| `data/sample_order_confirm.json` | `sample_confirm.py`: 592 held-out candidates, shuffled with seed 20261119 | 18 Nov 2026 | clone order |
| `repos/` (8.8 GB) | GitHub, `git clone --bare --filter=blob:none --shallow-since=2016-01-01` of the first 451 in order: 450 OK, 1 failed (apache/tomcat55) | 19 Nov 2026: run 1 to 7:51 AM ET (404 repos, crashed, AMENDMENTS A2), run 2 completed ~7:16 PM ET. Blobs later fetched on demand by extract (20 Nov 7:13–7:29 AM ET), A5 build (20 Nov ~7:45 AM ET), GATE0 (20 Nov 8:20–9:41 AM ET) and E3 (21 Nov ~8:26 AM ET) | main study, A5, GATE0, E3 |
| MoreFixes v4 `dump-2026-06-20.sql.gz` (3,472,298,400 B, md5 bdff6120…316e, verified) | Zenodo record 20776007, DOI 10.5281/zenodo.20776007, anonymous download | file dated 20 Nov 2026 8:02 PM ET; CVEs to 2026-06-02 | E1 frame: repos with ≥ 3 reliable fixes (score ≥ 65), seed 20261120, outside the OSV frame |
| `depth/repos/` (3.4 GB) | GitHub, same clone flags; 303 attempted → 300 OK (2 HEAD aliases of OSV-frame repos, 1 failed) | 20 Nov 2026 8:32–8:42 PM ET | E1, E1-b |
| labels | `labelling/labels.csv` (Scout), `labelling/a5_labels.csv` (Engineer), `depth/labelling/e3/labels.csv` (Scout) | 20–21 Nov 2026 | label gates, A5, E3 gate |
**Per-clone HEADs** (`clone_heads.tsv`, 750 rows: study, repo, path, HEAD sha, HEAD commit date, dir mtime). These were
**recorded on 2026-11-21 at 4:17 PM ET from the cached clones, after all runs, not at clone time**. The clones were never
fetched or re-pointed after cloning (later stages fetched blobs only), so each HEAD is almost certainly the clone-time HEAD,
but that is not proven. The dir mtime is labelled "dir mtime, not clone date": it moves whenever git writes into the
directory. Compared with `data/heads.json` (the `git ls-remote` snapshot of 2026-11-19T03:10:47Z = 18 Nov 10:10 PM ET):
- **Main clones:** all 450 are in heads.json. 317 agree and 133 differ.
  - In 132 of the differing repos, the heads.json sha is an ancestor of the clone HEAD: the repo gained commits between the
    snapshot and cloning (19 Nov).
  - In 1, silverpeas/silverpeas-core, the heads.json sha is not in the clone at all (history rewritten, default branch changed,
    or outside the shallow window).
- **Depth (E1) clones:** none of the 300 are in heads.json, by design (E1 excludes the OSV frame).
- Details are in `out/clone_heads.json`, from `stages/clone_heads.py`.

Cached-input sha256s (matched tables, keys, labels, caches) are in `repro/out/provenance.json` so a later rerun can prove it used the same inputs.

## 7. Licences and redistribution
Full terms, the attribution statement and what was verified are in **[DATA_LICENSES.md](DATA_LICENSES.md)**. All licences are
**drafts**: `LICENSE` (MIT, holder "the lab", headed "DRAFT — INTERNAL, not released; release requires user approval") is at
`repro/LICENSE` and at the project root. Nothing is released.

| item | licence / terms | redistributable? |
|---|---|---|
| project + `repro/` code | draft MIT (`LICENSE`), not yet approved; also needs `_lib/stats.py` and `../c_vfc_tests/{common,decide}.py` covered | only after user approval |
| OSV data: GHSA, PYSEC, GO | CC BY 4.0, verified 21 Nov in the upstream LICENSE/README files | yes, with the attribution in DATA_LICENSES.md |
| OSV data: RUSTSEC | CC0 1.0, **except GHSA-derived RustSec advisories, which are CC BY 4.0** (1 of our 37 RustSec cases) | yes, with attribution for that 1 |
| other sources in the zips (MAL Apache 2.0, DRUPAL MIT, OSS-Fuzz/EEF CC BY, GSD CC0) | not used by any case | zips not redistributed; `fetch_data.sh` re-downloads |
| MoreFixes v4 | CC BY 4.0 (Zenodo API `cc-by-4.0`, md5 verified) | dump not redistributed; derived identities with attribution |
| clones, label packets | each repo's own licence | **no**: `clone_heads.tsv` + `fetch_data.sh` instead |
| labels, notes, result JSONs, matched tables | lab-generated | yes once the licence is approved |

## 8. Known limitations
- The reproduction is from cached extracts. Clone and blob-fetch steps cannot be re-run offline, and GitHub history can change
  (force-pushes, deleted repos), so a fresh re-clone may not give identical tables. Per-clone HEADs were recorded only afterwards (21 Nov, `clone_heads.tsv`);
  `fetch_data.sh` pins re-clones to them, but cannot restore a HEAD upstream has rewritten (it reports PIN-FAIL). Re-downloaded OSV
  zips are live and will not hash-match the 18 Nov copies.
- The clones now hold blobs fetched by later stages, so "offline" succeeded here; a fresh blobless clone would need network for
  inline-Rust, GATE0, E3 and disclosure steps.
- Full re-extraction was timed on 15 + 15 repos only; A5 packets, GATE0 line counts and the E1 frame were not re-derived (the A5
  candidate count is).
- `_lib/stats.py` sits outside the project; it is now hash-pinned in `repro/MANIFEST.sha256` (not in the frozen project hash files).
- Two RESULTS counts (E3 14/100, 44) are UNSCRIPTED: their definitions were never recorded.
- `check_match.py` matches each token against named JSON subtrees at printed precision; whole-point % tokens may match sign-free
  (e.g. "3 points less" for −0.029). E2 "every LOO CI-lo ≥ 0.100" is 0.0999 at 4 dp (equal at the printed 3 dp).
- MATCH counts depend on the line rules in `check_match.SPEC`; any edit to the RESULTS files needs the rules re-checked (unmatched lines
  are reported as UNSPECIFIED rather than silently passing).


**Notes (2026-11-21):** `backup.sh` was changed by Computer Systems (data owner) at 4:19 PM ET to exclude `repro/.venv`; rebuild it from `requirements.lock`. `depth/out/e1_report.json` still carries the pre-W1 safe line; `depth/E1_RESULTS.md` is authoritative.

## Errata resolution (added 2026-11-22)

`run_all.sh` now also runs `repro/errata_resolved.py` after `check_match`. It appends section 5 to `MATCH.md` and writes `out/errata_resolved.json`. It checks that each of the 5 MISMATCH tokens in the frozen `RESULTS.md` and `depth/E1_RESULTS.md` has its reproduced value equal to the corrected value, and that `paper/PAPER.md` prints the corrected value. The frozen records are not edited. 2026-11-22 run: 5/5 resolved, 9/9 JSONs identical, 247 s wall.
