# `depth/data/e1_tables_min.json` (not shipped)

The frozen bundle holds an 81 MB column extract of the MoreFixes v4 dump, `lab/c_vfc_tests_confirm/depth/data/e1_tables_min.json`
(sha256 in `repro-bundle/NOT_SHIPPED.tsv`). It is left out because of its size. No stage of `repro-bundle/run_all.sh` reads it:
only `depth/e1.py prepare()`, the outcome-blind step that wrote `data/e1_order.json` before E1 was run, does. `e1_order.json` and the
derived frame `e1_frame.json` are shipped.

To rebuild it (not exercised in this release's cold start):
1. Download `dump-2026-06-20.sql.gz` (3,472,298,400 bytes, md5 `bdff6120f1e65626c77d42656162316e`) from
   https://zenodo.org/records/20776007 to `repro-bundle/lab/c_vfc_tests_confirm/depth/data/raw/morefixes_dump-2026-06-20.sql.gz`.
   (`repro-bundle/lab/c_vfc_tests_confirm/repro/fetch_data.sh` has the same step.)
2. Run the frozen `depth/e1_frame.py` with the bundle's path shim, for example from `repro-bundle/lab/c_vfc_tests_confirm/depth`:
   `VFC_LAB_ROOT=$PWD/../.. PYTHONPATH=$PWD/../../../tools/pathshim ../../../../.venv/bin/python e1_frame.py`.
   It streams the dump and writes `data/e1_tables_min.json` (and rewrites `data/e1_frame.json`); compare both with the frozen
   sha256 values in `repro-bundle/MANIFEST.sha256`.
MoreFixes is CC BY 4.0; see `NOTICE` item 2 for the attribution.
