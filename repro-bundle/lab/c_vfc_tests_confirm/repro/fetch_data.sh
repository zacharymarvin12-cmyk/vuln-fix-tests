#!/bin/bash
# Re-fetch the third-party inputs that this package does NOT redistribute (see DATA_LICENSES.md):
#   1. OSV per-ecosystem exports (gs://osv-vulnerabilities/<Eco>/all.zip; 8 ecosystems) -> $DEST/osv/osv_<Eco>.zip
#   2. MoreFixes v4 PostgreSQL dump (Zenodo record 20776007, md5 bdff6120f1e65626c77d42656162316e) -> $DEST/morefixes/
#   3. the 750 repo clones (450 main + 300 depth), cloned exactly like run.clone()/e1.clone()
#      (git clone --bare --filter=blob:none --shallow-since=2016-01-01) and then pinned to the HEAD recorded in clone_heads.tsv.
#
# DEFAULT IS A DRY RUN: it only PRINTS the commands. Pass --run to execute (network; ~10+ GB; hours). Never writes into the
# project's own data/, repos/ or depth/repos/: everything goes under $DEST (default $HOME/vfc_refetch).
# Caveats: the OSV exports are LIVE (updated continuously), so re-downloaded zips will NOT hash-match the 2026-11-18 copies in
# out/provenance.json; the case frame must be taken from the frozen data/sample_order_confirm.json, not re-derived.
# A recorded HEAD that upstream has since rewritten or dropped cannot be restored (reported as PIN-FAIL, not hidden).
# Blobs: the original clones also hold blobs that later stages lazily fetched; a fresh clone fetches them on demand (network).
set -euo pipefail
cd "$(dirname "$0")"
RUN=0; [ "${1:-}" = "--run" ] && RUN=1
DEST="${DEST:-$HOME/vfc_refetch}"
TSV=clone_heads.tsv
do_() { if [ $RUN = 1 ]; then echo "+ $*"; "$@"; else printf '%q ' "$@"; echo; fi; }
[ $RUN = 1 ] || echo "# DRY RUN (pass --run to execute). DEST=$DEST"

echo "# 1. OSV exports (CC BY 4.0 / CC0 1.0 per source; see DATA_LICENSES.md)"
do_ mkdir -p "$DEST/osv"
for eco in Go Maven NuGet Packagist PyPI RubyGems crates.io npm; do
  do_ curl -fsSL --retry 3 -o "$DEST/osv/osv_$eco.zip" "https://storage.googleapis.com/osv-vulnerabilities/$eco/all.zip"
done

echo "# 2. MoreFixes v4 dump (CC BY 4.0; 3.5 GB)"
do_ mkdir -p "$DEST/morefixes"
do_ curl -fsSL --retry 3 -o "$DEST/morefixes/morefixes_dump-2026-06-20.sql.gz" "https://zenodo.org/records/20776007/files/dump-2026-06-20.sql.gz?download=1"
if [ $RUN = 1 ]; then echo "bdff6120f1e65626c77d42656162316e  $DEST/morefixes/morefixes_dump-2026-06-20.sql.gz" | md5sum -c -; \
else echo "echo 'bdff6120f1e65626c77d42656162316e  $DEST/morefixes/morefixes_dump-2026-06-20.sql.gz' | md5sum -c -"; fi

echo "# 3. repo clones pinned to the HEADs in $TSV ($(grep -vc -e '^#' -e '^study' $TSV) rows)"
grep -v -e '^#' -e '^study' "$TSV" | while IFS=$'\t' read -r study repo path sha date mtime; do
  dst="$DEST/$path"
  do_ git clone --bare --quiet --filter=blob:none --shallow-since=2016-01-01 "https://github.com/$repo.git" "$dst"
  if [ $RUN = 1 ]; then
    if git -C "$dst" cat-file -e "$sha^{commit}" 2>/dev/null || git -C "$dst" fetch --quiet --filter=blob:none origin "$sha" 2>/dev/null; then
      git -C "$dst" update-ref "$(git -C "$dst" symbolic-ref HEAD)" "$sha" && echo "PINNED $repo $sha"
    else echo "PIN-FAIL $repo $sha (not available upstream)"; fi
  else
    echo "git -C $(printf '%q' "$dst") cat-file -e $sha^{commit} || git -C $(printf '%q' "$dst") fetch --filter=blob:none origin $sha; git -C $(printf '%q' "$dst") update-ref \"\$(git -C $(printf '%q' "$dst") symbolic-ref HEAD)\" $sha"
  fi
done
