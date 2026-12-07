# DATA_LICENSES — vfc paper v2 (DRAFT — INTERNAL, not released; release requires user approval)

Licence terms were checked on 2026-11-21 (about 4:30 PM ET) against the upstream sources listed below and against the
`license` fields inside the cached OSV records. Code licence: see `LICENSE` (draft MIT). This file covers **data** only.

## 1. Advisory data (OSV exports, `gs://osv-vulnerabilities/<Ecosystem>/all.zip`, downloaded 2026-11-18 6:16–6:19 PM ET)

| OSV source (ID prefix) | Licence | Verified at | Used for cases? |
|---|---|---|---|
| GitHub Advisory Database (GHSA) | CC BY 4.0 | github.com/github/advisory-database `LICENSE.md` (CC BY 4.0 text); osv.dev data-sources page | yes: 3,707 of 3,752 cases |
| PyPI Advisory Database (PYSEC) | CC BY 4.0 | github.com/pypa/advisory-database `LICENSE` (CC BY 4.0 text); osv.dev | yes: 647 cases |
| Go Vulnerability Database (GO) | CC BY 4.0 (database entries; the vulndb *code* is BSD-3) | github.com/golang/vulndb `README.md` §License; osv.dev | yes: 529 cases |
| RustSec Advisory Database (RUSTSEC) | CC0 1.0, **except** advisories imported from GHSA, which are CC BY 4.0 and say so in `database_specific.license` | github.com/rustsec/advisory-db `LICENSE.txt` (exception clause); osv.dev | yes: 37 cases (36 from CC0 records, **1 from a CC-BY-4.0 record**) |
| OpenSSF Malicious Packages (MAL) | Apache 2.0 | osv.dev | no (in the zips, never matched to a case) |
| Drupal (DRUPAL) | MIT | osv.dev | no (in the Packagist zip only) |
| OSS-Fuzz (OSV-) / Erlang EEF (EEF) | CC BY 4.0 | osv.dev | no |
| Global Security Database (GSD) | CC0 1.0 | osv.dev | no |

Case counts by source are from `repro/out/provenance.json` (a case can carry several IDs; 45 cases have no GHSA reference).
In the cached zips, 1,487 RUSTSEC records say `CC0-1.0` and 27 say `CC-BY-4.0`. No GHSA, PYSEC or GO record has a `license` field,
so for those the repository-level licence applies.

**Differences from the brief/earlier notes (flagged):**
1. RustSec is not uniformly CC0: GHSA-derived RustSec advisories are CC BY 4.0. One of our 37 RustSec-referenced cases comes
   from such a record, so it falls under the CC BY 4.0 attribution below (it is also a GHSA-attributed advisory).
2. The raw OSV zips also contain MAL (Apache 2.0), DRUPAL (MIT), OSS-Fuzz/EEF (CC BY 4.0) and GSD (CC0) records that the study
   never uses. Redistributing the zips would need those notices too. **We do not redistribute the zips.** `fetch_data.sh`
   re-downloads them instead.
3. SCREEN.md recorded the GHSA/OSV licence as "*not verified this session*". It is now verified as above.

**Attribution statement (CC BY 4.0 sources):**
> This work uses vulnerability advisory data from the GitHub Advisory Database (https://github.com/github/advisory-database),
> the Python Packaging Advisory Database (https://github.com/pypa/advisory-database), the Go Vulnerability Database
> (https://vuln.go.dev) and the RustSec Advisory Database (https://github.com/rustsec/advisory-db; CC0 1.0 except
> GHSA-derived entries, CC BY 4.0). The data were obtained through the OSV.dev exports (gs://osv-vulnerabilities) on 2026-11-18.
> The CC BY 4.0 data are licensed under https://creativecommons.org/licenses/by/4.0/. We modified the data: we extracted the
> referenced GitHub fix commits and matched them to repositories. No endorsement by the data providers is implied.

## 2. MoreFixes (E1/E2 frame)

`depth/data/raw/morefixes_dump-2026-06-20.sql.gz` is MoreFixes v4, Zenodo record 20776007
(https://zenodo.org/records/20776007, published 2026-06-20). The Zenodo API reports licence `cc-by-4.0`. The file's md5
`bdff6120f1e65626c77d42656162316e` and its size of 3,472,298,400 bytes match the local copy. The record notes that the mined
repositories carry their own licences. Attribution: *Akhoundali, J., Rahim Nouri, S., Rietveld, K. F. D., Gadyatskaya, O.:
MoreFixes: Largest CVE dataset with fixes (v4), Zenodo, 2026, CC BY 4.0. Paper: PROMISE 2024.* The dump also includes
NVD-derived fields ("uses the NVD API but is not endorsed or certified by the NVD"). The dump is **not redistributed**.
`fetch_data.sh` downloads it and checks its md5.

## 3. Repository clones and label packets: NOT redistributed

`repos/` (450 main clones), `depth/repos/` (300 E1 clones), `labelling/packet/`, `labelling/a5_packet/` and `depth/labelling/e3/packet/`
contain third-party source code and diffs. Each is under the licence of its own repository, and those licences vary and were not
audited. They are **not** redistributed. Instead we ship:
- `repro/clone_heads.tsv`: the repo and HEAD sha of every clone. It was recorded on 2026-11-21 from the cached clones, after
  the runs (not at clone time).
- `repro/fetch_data.sh`: re-clones each repo exactly like `run.clone()`/`e1.clone()` and pins it to the recorded HEAD. Its
  default mode is a dry run that only prints the commands.

The label files contain no third-party code. `labelling/labels.csv` and `labelling/a5_labels.csv` hold only ids and labels.
`depth/labelling/e3/labels.csv` and the `labeller_notes.md` files also hold short free-text notes that name third-party file
paths and test names. All of these can be released under the project licence (the notes should get a quick review first).
Packets must be regenerated from the clones.

## 4. Derived outputs

`out/`, `depth/out/` and `repro/out/` JSONs hold counts, estimates and (repo, commit-hash) identifiers derived from the
sources above. If any per-commit table is released (e.g. `out/matched.json`), include the CC BY 4.0 attribution statement from §1.
