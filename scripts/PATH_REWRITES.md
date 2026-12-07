# Path handling and the one change to the frozen bundle

All paths in this package's own files (README, scripts, number-check config, E5 re-score) are relative to the repository root.

The frozen project code under `repro-bundle/lab/` hard-codes `/workspace/lab/...` (the lab machine's layout). The files are
hash-registered (PREREG, GATE0, A5, DEPTH_PLAN, E3, E4 hash lists), so they are not edited. `repro-bundle/run_all.sh` puts
`repro-bundle/tools/pathshim` on `PYTHONPATH`; its `sitecustomize.py` rewrites `/workspace/lab` to `repro-bundle/lab` **in memory at
import time**, only for Python sources inside the bundle. With `VFC_TRACE` set, any open of a `/workspace/lab` path outside the
bundle is logged; the cold start of this package ran with `/workspace/lab` hidden and no network and logged 0 such opens.

`addendum-e5/rescore_e5.py` does the same for the hashed E5 scripts: in memory, `e5.py`'s DEPTH folder becomes
`repro-bundle/lab/c_vfc_tests_confirm/depth`, `/workspace/lab/_lib` becomes `repro-bundle/lab/_lib`, and the output folder of
`recompute_supplements.py` becomes the run's out-dir. The E5 files on disk stay byte-identical to `E5.sha256`.

The addendum text refers to lab paths such as `depth/E5_second_labeller/...` and `paper/...`. In this package those are
`addendum-e5/E5_second_labeller/...` and `paper/` (public paper) or `repro-bundle/` (frozen bundle).

## The one edit inside repro-bundle/

`repro-bundle/run_all.sh` checked the full frozen manifest `MANIFEST.sha256` (598 files). 277 of those files are not shipped
(`repro-bundle/NOT_SHIPPED.tsv`). The gate now checks `repro-bundle/MANIFEST.release.sha256`, the frozen manifest minus exactly those
lines. The two-line change is in `scripts/run_all.sh.diff`. `scripts/verify_bundle_split.py` checks the split (321 + 277 = 598).
`MANIFEST.sha256` itself is shipped unchanged.
