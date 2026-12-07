#!/bin/bash
# OPTIONAL PDF rebuild for the vfc paper v2 bundle. Never fails the reproduction: every problem prints a message and exits 0.
#   tools/build_pdf.sh OUTDIR
# Builds <bundle>/PAPER.md -> OUTDIR/pdf/PAPER.tex -> OUTDIR/pdf/PAPER.pdf with the same pandoc arguments and postprocess.py as
# the project's paper/build.sh (shipped as lab/c_vfc_tests_confirm/paper/build.sh; not run directly because it writes into lab/).
# Tools: pandoc from $PANDOC or PATH (the shipped PDF used pandoc 3.14), tectonic from $TECTONIC or PATH (shipped: 0.17.0;
# tectonic may download TeX support files on first use). The shipped PAPER.pdf is the reference copy; its sha256 is in MANIFEST.sha256.
B=$(cd "$(dirname "$0")/.." && pwd); OUT=${1:?usage: build_pdf.sh OUTDIR}; D="$OUT/pdf"; SRC="$B/lab/c_vfc_tests_confirm/paper"
SHIP=$(sha256sum "$B/PAPER.pdf" | cut -d' ' -f1)
skip() { echo "   PDF rebuild SKIPPED: $1"; echo "   The paper is shipped pre-built: $B/PAPER.pdf  sha256 $SHIP (30 pages; listed in MANIFEST.sha256)."
         echo "   To rebuild: install pandoc (3.14 used) + tectonic, put them on PATH or set PANDOC=/path/to/pandoc TECTONIC=/path/to/tectonic."; exit 0; }
PANDOC=${PANDOC:-$(command -v pandoc || true)}; TECTONIC=${TECTONIC:-$(command -v tectonic || true)}
[ -n "$PANDOC" ] && [ -x "$PANDOC" ] || skip "pandoc not found (not on PATH and \$PANDOC not set)"
[ -n "$TECTONIC" ] && [ -x "$TECTONIC" ] || skip "tectonic not found (not on PATH and \$TECTONIC not set)"
PY=${PYTHON:-python3}
mkdir -p "$D" && cp "$B/PAPER.md" "$B/references.bib" "$SRC/ieee.csl" "$SRC/header-includes.tex" "$SRC/postprocess.py" "$D/" || skip "could not stage the sources in $D"
cd "$D"
echo "   pandoc: $("$PANDOC" --version | head -1) ($PANDOC); tectonic: $("$TECTONIC" --version 2>&1 | head -1)"
nice -n 19 "$PANDOC" PAPER.md --standalone --from markdown --to latex --output PAPER.tex --number-sections --shift-heading-level-by=-1 \
  --bibliography=references.bib --citeproc --csl=ieee.csl --variable=geometry:margin=1in --variable=fontsize=11pt \
  --variable=documentclass=article --include-in-header=header-includes.tex --metadata=link-citations:true > build.log 2>&1 || skip "pandoc failed (see $D/build.log)"
nice -n 19 "$PY" postprocess.py >> build.log 2>&1 || skip "postprocess.py failed (see $D/build.log)"
cmp -s PAPER.tex "$B/PAPER.tex" && echo "   PAPER.tex: byte-identical to the shipped PAPER.tex" || echo "   PAPER.tex: DIFFERS from the shipped PAPER.tex (check pandoc version)"
# SOURCE_DATE_EPOCH pins the PDF dates to the shipped build (22 Nov 2026 10:19:21 PM ET = 03:19:21 UTC); with pandoc 3.14 +
# tectonic 0.17.0 this gave a byte-identical PDF on 23 Nov 2026. Override SOURCE_DATE_EPOCH to stamp a new date.
SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1795403961} nice -n 19 "$TECTONIC" -X compile --keep-logs PAPER.tex >> build.log 2>&1 || skip "tectonic failed (see $D/build.log)"
R=$(sha256sum PAPER.pdf | cut -d' ' -f1)
[ "$R" = "$SHIP" ] && echo "   rebuilt $D/PAPER.pdf sha256 $R: BYTE-IDENTICAL to the shipped PAPER.pdf" || echo "   rebuilt $D/PAPER.pdf sha256 $R: differs in bytes from the shipped PDF (other tool versions or SOURCE_DATE_EPOCH); text check below"
if command -v pdftotext >/dev/null; then pdftotext -layout PAPER.pdf rebuilt.txt && pdftotext -layout "$B/PAPER.pdf" shipped.txt
  cmp -s rebuilt.txt shipped.txt && echo "   PDF text: identical to the shipped PAPER.pdf (pdftotext -layout)" || echo "   PDF text: DIFFERS from the shipped PAPER.pdf (diff $D/rebuilt.txt $D/shipped.txt)"
  echo "   pages: rebuilt $(pdfinfo PAPER.pdf | awk '/^Pages/{print $2}'), shipped $(pdfinfo "$B/PAPER.pdf" | awk '/^Pages/{print $2}')"; fi
echo "   shipped reference: $B/PAPER.pdf sha256 $SHIP"
exit 0
