# Vulnerability-Fix Commits Change Test Files More Often than Matched Issue- or PR-Referencing Fixes

A pre-registered confirmation (paper v2, 21 November 2026, America/New_York) with external replication on MoreFixes (E1), an
ecosystem breakdown (E2), a new-test decomposition (E3), a follow-up-window check (E4), and addendum E5 (second labeller).

Public release. Copyright and authorship: Zachary Marvin. The public repository is [https://github.com/zacharymarvin12-cmyk/vuln-fix-tests](https://github.com/zacharymarvin12-cmyk/vuln-fix-tests).

## Licences

- **Code** (analysis, tests and reproduction scripts): MIT. See `LICENSE`.
- **Paper text** (`paper/PAPER.md`, `paper/PAPER.tex`, `paper/PAPER.pdf`) and **addendum** (`addendum-e5/ADDENDUM_E5.md`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See `LICENSE-paper`.
- **Copyright holder and author:** Zachary Marvin.
- **Data:** advisory data from the GitHub, PyPI, Go and RustSec advisory databases (CC BY 4.0 / CC0, via OSV.dev) and MoreFixes v4 (CC BY 4.0) are used under attribution (`NOTICE`). Only derived tables are shipped (repository names, commit hashes, advisory ids, dates, flags). Raw exports, repository clones and labelling packets (third-party source code) are **not** redistributed.

## Headline results

Confirmatory call **GO**:

> In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause.

Official estimate $D = 0.141$, repo-cluster bootstrap 95% CI [0.1125, 0.1697] (B = 2000; 3,031 cases in 374 repositories).

- **E1, external replication (GO):** in 185 repos outside the original sample, MoreFixes CVE-fix commits changed test files about 9 points more often (28% vs 20%; 95% CI 4–13 points).
- **E2, ecosystems (GO):** positive in all 6 of 6 ecosystems; leave-one-out minimum 0.131; heterogeneous (Cochran Q p = 0.005).
- **E3, new tests (GO):** a new test was added about 17 points more often (48% vs 32%; 95% CI 14–20 points), $D_{\mathrm{new}} = 0.170$ [0.143, 0.196].
- **E4, follow-up window (GO):** the gap remains after counting same-author follow-up tests within 7 days.
- **Addendum E5, second labeller (GO):** kappa 0.74 (95% CI 0.56–0.90) between an independent agent labeller and the E3 classifier; corrected gap 19 points (95% CI 15–24, holding E3's classifications fixed). Arm blinding was weak (arm guessed correctly in 88 of 100 packets).

## What is in this package

| Path | Role |
|---|---|
| `paper/PAPER.pdf`, `paper/PAPER.tex`, `paper/PAPER.md`, `paper/references.bib` | Public paper: a licence-cleaned rebuild of the reviewed paper v2 (29 pages). |
| `paper/RELEASE_EDITS.diff` | Every change from the reviewed paper (author, licence line, internal banners and sentences, repo-relative paths in place of lab-machine paths, neutral wording in place of internal role names). No number changed. |
| `paper/build.sh`, `paper/header-includes.tex`, `paper/postprocess.py` | PDF rebuild with pandoc 3.14 and tectonic 0.17.0 from your `PATH` (neither is shipped). |
| `addendum-e5/ADDENDUM_E5.md` | Addendum E5 (second labeller), reviewed text with the licence line; `ADDENDUM_E5.reviewed.md` and `RELEASE_EDITS.diff` show the one change. |
| `addendum-e5/E5_second_labeller/` | E5 pre-registration, code, codebook, labels, sealed keys, rebuilt/recomputed results, hash list `E5.sha256` (packets not shipped). In two `INSTRUCTIONS.md` files one internal agent id is redacted; `REDACTIONS.tsv` gives their registered and release sha256. |
| `addendum-e5/rescore_e5.py` | Re-scores E5 offline from the shipped key and labels and the frozen bundle. |
| `ERRATA.md` | Errata and status notes (none changes a number). |
| `repro-bundle/` | The frozen, reviewed reproduction bundle (code, hash registers, pre-registrations, cached extracts, frozen outputs, tests, independent number check), minus the files in `repro-bundle/NOT_SHIPPED.tsv`. |
| `scripts/reproduce.sh` | One-command offline reproduction (below). |
| `scripts/number_check/` | Scripted number check of the E5 addendum. |
| `scripts/check_release_paper.py`, `scripts/verify_bundle_split.py` | Public paper and addendum vs reviewed versions; frozen-manifest split check. |
| `scripts/PATH_REWRITES.md`, `scripts/run_all.sh.diff`, `scripts/E1_TABLES_MIN.md` | The one change to the frozen bundle, path handling, and how to rebuild the one large file left out. |
| `NOTICE`, `CITATION.cff`, `MANIFEST.md`, `SHA256SUMS` | Third-party terms and attributions, citation, inventory and checksums. |

## Reproduce (Linux, CPython 3.13, one core, about 3 minutes, offline after the package install)

```bash
git clone <this repository> && cd <repository>
./scripts/reproduce.sh                               # creates .venv from repro-bundle/requirements.lock (needs PyPI once)
WHEELHOUSE=/path/to/wheels ./scripts/reproduce.sh    # fully offline, from a local directory of the pinned wheels
```

This runs the bundle in CACHED mode: from the shipped extracts, without the 8.8 GB of clones. Expected: every hash gate OK;
confirmatory GO, GATE0 PASS, E1 GO, E2 GO (E1-data NOT_EVALUABLE), E3 GO, E4 GO; the bundle's paper check 592 MATCH / 0
MISMATCH; check_match 545 / 623 (the 5 MISMATCH are the RESULTS-file errata); errata 5/5; project tests 68 passed + 1 known
CACHED-mode failure (it needs the first study's clones), 151 + 26 passed, E4 smoke OK; comparison with the frozen outputs 10/12
identical + 2 cached, E4 3/3; independent number check 1170/1170 MATCH (0 MISMATCH) on the reviewed paper and 1172/1172 on the
public paper; E5 re-score identical (GO, kappa 0.742 [0.556, 0.896], D_corr 0.192 [0.147, 0.241]) and both E5 supplements
byte-identical; E5 addendum number check 0 MISMATCH; `check_release_paper.py` prints `RESULT: OK`.

The clone-reading stages (`a5_candidates`, the E1 HEAD-tree recompute, E3 disclosures, provenance) need the repository clones
and raw exports; `repro-bundle/lab/c_vfc_tests_confirm/repro/fetch_data.sh` re-creates them (network, several GB). Their cached
outputs are used otherwise, and the run labels them as cached.

Run it with `PYTHONUNBUFFERED` unset (`env -u PYTHONUNBUFFERED ./scripts/reproduce.sh`): the frozen `repro-bundle/run_all.sh` pipes `check_match.py | head -1`, which fails with `BrokenPipeError` when Python stdout is unbuffered.

## Rebuild the public PDF

```bash
cd paper && ./build.sh     # pandoc 3.14 + tectonic 0.17.0; SOURCE_DATE_EPOCH=1796662800
```

Two offline builds were byte-identical (sha256 in `MANIFEST.md`).

pandoc 3.14 is required: download `pandoc-3.14-linux-amd64.tar.gz` from https://github.com/jgm/pandoc/releases/tag/3.14 (sha256 c5f4720cdefb3f7bdc5d07202ef579feef0d1370773c873804dd8fdaa8c4f1b8), put `pandoc-3.14/bin` on PATH; with pandoc 3.14 and tectonic 0.17.0 the PDF rebuilds byte for byte (sha256 c4c074ce...692a).

## Historical labels inside repro-bundle/

`repro-bundle/` is kept byte-identical apart from the manifest gate in `run_all.sh` (`scripts/run_all.sh.diff`), so its hash gates
still pass. Its old "internal only", "draft" and "licence TBD" wording is historical and is superseded by this package's
`LICENSE`, `LICENSE-paper` and `NOTICE`. The bundle names the lab's AI agents by internal role labels (an independent reviewer, a second analyst, and the lab agents
that built, labelled and wrote); the public paper and this README use neutral wording. Absolute lab-machine path literals in
the bundle are rewritten in memory at run time (`scripts/PATH_REWRITES.md`).

**Provenance note.** Internal lab identifiers remain in the frozen record under `repro-bundle/` for hash integrity: internal
agent role labels, absolute lab-machine paths, and one lab backup-storage id (prefix `3718c71f`, inside backup paths) in 6
files: `lab/c_vfc_tests_confirm/backup.sh`, `lab/c_vfc_tests_confirm/logs/backup_after_extract.log`,
`lab/c_vfc_tests_confirm/logs/backup_after_score.log`, `lab/c_vfc_tests_confirm/depth/logs/e1_backup.log`,
`lab/c_vfc_tests_confirm/depth/logs/e3_backup.log` and `lab/c_vfc_tests_confirm/depth/E4_followup_window/logs/e4_main.stdout`.
No internal id appears in any other shipped file.

## Limitations

See the paper's limitations section. In short: the measure is commit-level, and tests landing in a separate commit are only
partly captured (E4 addresses this); controls are regex-selected fix commits and may include unflagged security fixes
(biasing $D$ toward 0); matching is on repository, time and size only, and there is no causal interpretation; the frame is one
OSV export and repositories with at least five OSV fix commits; recorded fixes may lean toward well-maintained, tested code;
E2 says where the gap is, not why; the E3 classifier is pattern-based; and in E5 arm blinding was weak.
