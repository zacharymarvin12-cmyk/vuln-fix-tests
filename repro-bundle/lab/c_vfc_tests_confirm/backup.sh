#!/bin/sh
# Backup of c_vfc_tests_confirm (everything except repos/ clones and caches): tarball in /workspace/lab/_backups/
# plus a copy in this bot's persistent agent store (outside /workspace; survives box snapshot restores). Not part of the frozen set.
# The store may reject big files: after copying, sizes are verified; on mismatch/0 bytes a slim tar (code, prereg, data/*.json,
# out/*.json, labelling/, logs/*.json|*.txt) is stored instead, and if that also fails it is stored as 8 MB parts.
set -e
cd /workspace/lab
TS=$(TZ=America/New_York date +%Y%m%d-%H%M)
T=_backups/c_vfc_tests_confirm_$TS.tgz
tar czf "$T" --exclude='c_vfc_tests_confirm/repos' --exclude='c_vfc_tests_confirm/depth/repos' --exclude='c_vfc_tests_confirm/depth/data/raw' --exclude='c_vfc_tests_confirm/repro/.venv' --exclude='__pycache__' --exclude='.pytest_cache' c_vfc_tests_confirm
sha256sum "$T" > "$T.sha256"
S=/cursor/stores/store-3718c71f-3e72-406e-9c44-024465397ec5/backups
mkdir -p "$S"
ok() { [ -s "$S/$(basename "$1")" ] && [ "$(stat -c %s "$1")" = "$(stat -c %s "$S/$(basename "$1")")" ]; }
cp "$T" "$T.sha256" "$S/" 2>/dev/null || true
if ok "$T"; then echo "backup $T -> $S ($(du -h "$T" | cut -f1)) verified"; exit 0; fi
rm -f "$S/$(basename "$T")"
SL=_backups/c_vfc_tests_confirm_${TS}_slim.tgz
( cd /workspace/lab && tar czf "$SL" --exclude='__pycache__' c_vfc_tests_confirm/*.py c_vfc_tests_confirm/*.md c_vfc_tests_confirm/*.sha256 \
    c_vfc_tests_confirm/*.sh c_vfc_tests_confirm/data/*.json $(ls -d c_vfc_tests_confirm/out/*.json c_vfc_tests_confirm/labelling \
    c_vfc_tests_confirm/logs/*.json c_vfc_tests_confirm/logs/*.txt c_vfc_tests_confirm/logs/*.csv c_vfc_tests_confirm/logs/*.stdout \
    c_vfc_tests_confirm/depth/*.py c_vfc_tests_confirm/depth/*.md c_vfc_tests_confirm/depth/*.sha256 c_vfc_tests_confirm/depth/CRITIC_CLEARED_E1 \
    c_vfc_tests_confirm/depth/data/e1_order.json c_vfc_tests_confirm/depth/out/*.json c_vfc_tests_confirm/depth/logs 2>/dev/null) )
sha256sum "$SL" > "$SL.sha256"; cp "$SL" "$SL.sha256" "$S/" 2>/dev/null || true
if ok "$SL"; then echo "full tar too big for store; slim $SL -> $S ($(du -h "$SL" | cut -f1)) verified; full kept at $T"; exit 0; fi
rm -f "$S/$(basename "$SL")"; split -b 8M -d "$SL" "$SL.part"
for p in "$SL".part*; do cp "$p" "$S/" && ok "$p" || { echo "STORE COPY FAILED for $p"; exit 1; }; rm -f "$p"; done
echo "slim $SL stored in 8 MB parts in $S (cat parts to rebuild; sha256 in $SL.sha256); full kept at $T"
