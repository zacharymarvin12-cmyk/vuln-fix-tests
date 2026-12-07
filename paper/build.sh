#!/bin/bash
# Rebuild paper/PAPER.tex and paper/PAPER.pdf from paper/PAPER.md: pandoc 3.14 (same arguments as the reviewed paper's build)
# + postprocess.py + tectonic 0.17.0, all from your PATH (or PANDOC=/path TECTONIC=/path). Neither tool is shipped.
# The citation style is the frozen copy repro-bundle/lab/c_vfc_tests_confirm/paper/ieee.csl (CC BY-SA 3.0, see NOTICE).
# SOURCE_DATE_EPOCH is fixed (1796662800 = 2026-12-07 17:00:00 UTC), so builds are byte-identical.
# Offline: TECTONIC_ARGS=--only-cached with TECTONIC_CACHE_DIR pointing at a filled tectonic cache.
set -euo pipefail
cd "$(dirname "$0")"
PANDOC=${PANDOC:-$(command -v pandoc || true)}; TECTONIC=${TECTONIC:-$(command -v tectonic || true)}
[ -n "$PANDOC" ] || { echo "pandoc not found (pandoc 3.14 was used)" >&2; exit 1; }
[ -n "$TECTONIC" ] || { echo "tectonic not found (tectonic 0.17.0 was used)" >&2; exit 1; }
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
cp PAPER.md references.bib header-includes.tex postprocess.py ../repro-bundle/lab/c_vfc_tests_confirm/paper/ieee.csl "$W/"
(cd "$W" && env -u SOURCE_DATE_EPOCH -u FORCE_SOURCE_DATE "$PANDOC" PAPER.md --standalone --from markdown --to latex --output PAPER.tex --number-sections --shift-heading-level-by=-1 \
  --bibliography=references.bib --citeproc --csl=ieee.csl --variable=geometry:margin=1in --variable=fontsize=11pt \
  --variable=documentclass=article --include-in-header=header-includes.tex --metadata=link-citations:true \
  && python3 postprocess.py \
  && SOURCE_DATE_EPOCH=1796662800 FORCE_SOURCE_DATE=1 "$TECTONIC" -X compile ${TECTONIC_ARGS:-} PAPER.tex)
cp "$W/PAPER.tex" "$W/PAPER.pdf" .
sha256sum PAPER.tex PAPER.pdf
