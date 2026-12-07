# Repro provenance notes from Computer Systems (Sat 21 Nov 2026, ~4:25 PM ET)
Evidence on disk only; read-only checks; nothing in out/, depth/out/, data/, labelling/, logs/ or any repo was changed. Box `ls` shows UTC; all times below converted to ET.

## 1. OSV zips: source and download time
- **Source pattern:** the only on-disk evidence is `../c_vfc_tests/SCREEN.md` §2 ("GCS bucket `osv-vulnerabilities`, free, no sign-up") and the saved OSV docs page `../c_vfc_tests/raw/osv_data_docs.html`, which gives `gcloud storage cp gs://osv-vulnerabilities/<ECOSYSTEM>/all.zip`. The equivalent anonymous HTTPS form is `https://osv-vulnerabilities.storage.googleapis.com/<eco>/all.zip`. **No fetch script and no download log was found** (rg over c_vfc_tests and c_vfc_tests_confirm for osv-vulnerabilities / all.zip / storage.googleapis / curl / gsutil). The exact URL and command used are therefore not proven.
- **Download time: no download log was found.** The zip mtimes (18 Nov 2026 6:16 PM ET, with npm at 6:19 PM ET) match the ~6:16 PM ET box snapshot restore (LESSONS 2026-11-18). Every file in c_vfc_tests (code, PREREG, cpu.lock, _lib/stats.py) carries the same 23:16 UTC mtime. So the mtimes are probably **restore times, not download times**, and REPRO.md §6 ("downloaded … 6:16–6:19 PM ET (file mtimes)") should say so.
- **Content bound (new, read-only):** the newest OSV `modified` field in each zip is npm 18 Nov 2:45 PM ET, Packagist 1:00 PM, Go 12:10 PM, RubyGems 11:45 AM, crates.io 11:30 AM, PyPI 9:30 AM, Maven 17 Nov 3:45 PM, NuGet 13 Nov 2:30 PM ET. The snapshot was therefore taken **no earlier than 18 Nov ~2:45 PM ET**. It was taken no later than the restore (~6:16 PM ET), and before `data/heads.json` (10:10 PM ET). Per-zip sha256s in `out/provenance.json` identify the snapshot. Suggested REPRO wording: "OSV all.zip exports (bucket osv-vulnerabilities), snapshot taken 18 Nov 2026 between ~2:45 PM ET (newest `modified`) and ~6:16 PM ET; identified by sha256; no download log".

## 2. Per-clone HEADs and dates
- **HEADs: recoverable.** Bare blobless clones; `git -C <repo> log -1 --format='%H %cI'` works (spot-checked repos/0xjacky__nginx-ui, 1panel-dev__1panel, 9001__copyparty, depth/repos/201206030__novel-plus, 3s3s__opentrade). `repro/clone_heads.tsv` already lists 450 main + 300 depth HEADs with none blank. Spot checks match it.
- **Clone timestamps: no reflog and no FETCH_HEAD.** Bare clones keep neither (no `logs/` dir, `git reflog` is empty). The best proxy is the mtime of `<repo>/HEAD` / `packed-refs`, written at clone time and untouched since. For example, 0xjacky HEAD shows 19 Nov 7:22 AM ET (run 1), 1panel 19 Nov 7:16 PM ET (run 2), and the depth repos 20 Nov 8:34–8:41 PM ET. These agree with the run windows in REPRO §6. Caveats: mtimes are not tamper-proof and would be reset by another snapshot restore. HEAD commit date is an upper bound on remote state, not the clone time. Record them now, labelled "HEAD/packed-refs mtime (clone-time proxy)", alongside dir_mtime.

## 3. Hash-pin _lib/stats.py: yes
`/workspace/lab/_lib/stats.py` sha256 **69499f0bc63043e1b205ecfe8dfcd2613df1e0decc8a44e43c033cc2fc0735fc** (1,808 B; matches REPRO §5's 69499f0b…35fc). No project hash file covers it, so add it to the repro manifest and check it in run_all.sh before any stage.

## 4. What to re-derive
Recommend re-deriving only (a) the A5 count "13,384 yp=0 commits scanned; 82 inline-only candidates; 30 selected" (`logs/a5_build.json`, AMENDMENTS A5) and (b) the GATE0 line counts (`out/gate0_lines.json`). Both are cheap reads over cached clones. Full re-extraction (blob fetches over 8.8 + 3.4 GB of clones) is not worth it unless MATCH.md shows a mismatch. Matched tables are already pinned by sha256 in out/provenance.json.

## Data / licence caveats
- OSV data: CC BY 4.0 per OSV.dev docs (GHSA, PYSEC, Go); RustSec CC0 1.0. Attribution required.
- MoreFixes v4: CC BY 4.0, DOI 10.5281/zenodo.20776007 (`dump-2026-06-20.sql.gz`).
- `depth/out/e1_report.json` still carries the **pre-W1 safe line**. **`depth/E1_RESULTS.md` (Critic-accepted with W1–W4) is authoritative.** Do not quote the JSON's safe_line.
- The E3 share rule written in DEPTH_PLAN.md / decide_depth.py is **superseded by the hashed `e3_decide.py`** (amendment E3-a).

## backup.sh change
`../backup.sh` now also excludes `c_vfc_tests_confirm/repro/.venv` (182 MB, regenerable from `repro/requirements.lock` with uv). `sh -n` passes. The slim/part fallbacks never included repro/. No other change.
