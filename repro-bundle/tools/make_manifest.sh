#!/bin/bash
# Regenerate MANIFEST.sha256 (every shipped code/data/output file + the shipped PAPER.pdf; docs excluded). Run from the bundle root.
cd "$(dirname "$0")/.." && find lab tools provenance requirements.lock PAPER.pdf -type f ! -path '*/__pycache__/*' ! -name '*.box-store-snap-*' -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > MANIFEST.sha256 && wc -l MANIFEST.sha256
