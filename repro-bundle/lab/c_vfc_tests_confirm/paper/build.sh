#!/bin/bash
# Build PAPER.pdf from PAPER.md. Free tools only.
# Invoke under nice -n 19; run pandoc and tectonic sequentially, never in parallel.
set -euo pipefail
cd "$(dirname "$0")"
PANDOC="${PANDOC:-/tmp/pandoc-3.14/bin/pandoc}"
TECTONIC="${TECTONIC:-/usr/local/bin/tectonic}"

"$PANDOC" PAPER.md \
  --standalone \
  --from markdown \
  --to latex \
  --output PAPER.tex \
  --number-sections \
  --shift-heading-level-by=-1 \
  --bibliography=references.bib \
  --citeproc \
  --csl=ieee.csl \
  --variable=geometry:margin=1in \
  --variable=fontsize=11pt \
  --variable=documentclass=article \
  --include-in-header=header-includes.tex \
  --metadata=link-citations:true

python3 postprocess.py
"$TECTONIC" -X compile --keep-logs --keep-intermediates PAPER.tex
