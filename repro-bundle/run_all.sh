#!/bin/bash
# vfc paper v2 bundle — one-command reproduction from the CACHED extracts shipped in lab/ (no network, no clones needed).
#   ./run_all.sh [--out-dir DIR] [--python PY] [--force] [--test] [--no-pdf] [--no-indep]
#     --out-dir DIR  where every output goes (default ./out_rerun). Never the shipped provenance/ or anything under lab/.
#                    Refuses a non-empty DIR unless --force.
#     --python PY    interpreter of a venv built from requirements.lock (default ./.venv/bin/python)
#     --test         also run the project's own test suites + known-answer smoke runs
#     --no-pdf       skip the optional PDF rebuild (it is skipped anyway, with a message and exit 0, if pandoc/tectonic are missing)
#     --no-indep     skip Analyst's independent number check (independent_check/indep_number_check.py)
# Paths: everything is relative to this bundle. The frozen project code hard-codes /workspace/lab/...; tools/pathshim rewrites
# that prefix to <bundle>/lab IN MEMORY at import time (files on disk stay byte-identical, so every hash gate still passes).
# Optional big inputs (not shipped, see README "Scope"): lab/c_vfc_tests_confirm/repos + depth/repos (+ depth/data/raw and
# lab/c_vfc_tests/data/osv_*.zip for the provenance stage). If both repo dirs exist, the clone-reading stages run too.
# nice 19, OMP_NUM_THREADS=1, one core, peak RSS < 0.2 GB.
set -euo pipefail
B=$(cd "$(dirname "$0")" && pwd)
OUT="$B/out_rerun"; PY="$B/.venv/bin/python"; FORCE=0; TEST=0; PDF=1; INDEP=1
while [ $# -gt 0 ]; do case "$1" in
  --out-dir) OUT="$2"; shift 2;; --out-dir=*) OUT="${1#*=}"; shift;;
  --python) PY="$2"; shift 2;; --force) FORCE=1; shift;; --test) TEST=1; shift;;
  --no-pdf) PDF=0; shift;; --no-indep) INDEP=0; shift;;
  -h|--help) sed -n 2,14p "$0"; exit 0;; *) echo "unknown argument: $1" >&2; exit 64;; esac; done
OUT=$(realpath -m "$OUT")   # resolve WITHOUT creating, so a refused path leaves nothing behind
case "$OUT/" in "$B/provenance/"*|"$B/lab/"*|"$B/") echo "REFUSED: --out-dir $OUT is inside the shipped bundle content (provenance/ or lab/)" >&2; exit 2;; esac
if [ -d "$OUT" ] && [ -n "$(ls -A "$OUT")" ] && [ $FORCE = 0 ]; then echo "REFUSED: $OUT is not empty (use a new --out-dir, or --force to overwrite files there)" >&2; exit 2; fi
mkdir -p "$OUT"
[ -x "$PY" ] || { echo "missing $PY -- create it: python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock" >&2; exit 1; }
LAB="$B/lab"; P="$LAB/c_vfc_tests_confirm"; R="$P/repro"
export VFC_OUT="$OUT" VFC_LAB_ROOT="$LAB" PYTHONPATH="$B/tools/pathshim${PYTHONPATH:+:$PYTHONPATH}"
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 GIT_NO_LAZY_FETCH=1 GIT_TERMINAL_PROMPT=0 PYTHONDONTWRITEBYTECODE=1
cd "$R"
sha256sum --quiet -c MANIFEST.sha256 || { echo "!!! MANIFEST HASH MISMATCH: vendored lab/_lib/stats.py changed. ABORTING." >&2; exit 2; }
echo "== MANIFEST.sha256 OK (vendored lab/_lib/stats.py pinned 69499f0b…35fc)"
(cd "$B" && sha256sum --quiet -c MANIFEST.release.sha256) || { echo "!!! bundle MANIFEST.release.sha256 mismatch (shipped data/code changed). ABORTING." >&2; exit 2; }
echo "== bundle MANIFEST.release.sha256 OK"
CLONES=0; [ -d "$P/repos" ] && [ -d "$P/depth/repos" ] && CLONES=1
echo "== mode: $([ $CLONES = 1 ] && echo 'FULL (clones present)' || echo 'CACHED (no clones: a5_candidates, e1 HEAD-tree recompute, e3_disclose, provenance skipped)')"
echo "== out-dir: $OUT"
: > "$OUT/timings.jsonl"; rm -f "$OUT/CACHED_NOT_RECOMPUTED.txt"
T0=$(date +%s)
run() { echo "== $1  $(TZ=America/New_York date '+%H:%M:%S ET')"; nice -n 19 "$PY" "stages/$1.py" > "$OUT/$1.log" 2>&1 || { echo "FAILED at $1 (see $OUT/$1.log)"; tail -5 "$OUT/$1.log"; exit 1; }
       grep -E "call|OK|identical|wrote|rc|SKIPPED|CACHED" "$OUT/$1.log" | grep -v '^ ' | sed 's/^/   /' || true; }
STAGES="main_score a5_score gate0_score e1_score e2_score e3_score e4_score derived paper_check"   # e4_score: CACHED mode reads repro/cached/e4_flags.json
[ $CLONES = 1 ] && STAGES="main_score a5_score a5_candidates gate0_score e1_score e2_score e3_score e4_score derived paper_check"
for s in $STAGES; do run $s; done
if [ $CLONES = 0 ]; then   # a5_candidates re-derivation reads repos/ (8.8 GB); use the cached output of the 22 Nov reference run
  cp "$R/cached/a5_candidates.json" "$OUT/a5_candidates.json"
  echo "a5_candidates.json: copied from cached repro/out/a5_candidates.json of the 2026-11-22 reference run (needs repos/)" >> "$OUT/CACHED_NOT_RECOMPUTED.txt"
  echo "== a5_candidates: SKIPPED (repos/ not present); cached a5_candidates.json copied, NOT recomputed"
fi
if [ $CLONES = 1 ] && [ -d "$P/depth/data/raw" ] && ls "$LAB"/c_vfc_tests/data/osv_*.zip >/dev/null 2>&1; then run provenance; fi
echo "== check_match"; nice -n 19 "$PY" check_match.py | head -1
[ -f "$OUT/CACHED_NOT_RECOMPUTED.txt" ] && { printf '\n## CACHED mode (bundle run_all.sh)\n\nThese inputs were COPIED from cached outputs, not recomputed (they need the un-shipped clones), so MATCH rows that draw on them are checks against cached values only:\n\n'; sed 's/^/- /' "$OUT/CACHED_NOT_RECOMPUTED.txt"; } >> "$OUT/MATCH.md"
echo "== errata_resolved"; nice -n 19 "$PY" errata_resolved.py || { echo "ERRATA CHECK FAILED (see $OUT/errata_resolved.json)"; exit 1; }
echo "== test_check_match"; nice -n 19 "$PY" -m pytest -q -p no:cacheprovider --assert=plain test_check_match.py 2>&1 | tail -1 || true
if [ $TEST = 1 ]; then
  echo "== project tests"
  (cd "$P" && nice -n 19 "$PY" -m pytest -q -p no:cacheprovider --assert=plain test_a5.py test_common_confirm.py test_decide.py test_gate0.py test_sample_confirm.py 2>&1 | tail -1) || true   # see README: 1 known failure in CACHED mode
  (cd "$P/depth" && nice -n 19 "$PY" -m pytest -q -p no:cacheprovider --assert=plain test_decide_depth.py test_e1_report.py test_e3.py test_e3_decide.py 2>&1 | tail -1) || true
  (cd "$P/depth/E4_followup_window" && nice -n 19 "$PY" -m pytest -q -p no:cacheprovider --assert=plain test_e4.py test_e4_decide.py 2>&1 | tail -1 && nice -n 19 "$PY" -c "import e4; e4.smoke()" 2>&1 | tail -1) || true   # E4 suites + known-answer smoke (writes nothing; imported, not run as a script, so the path shim applies)
fi
echo "== compare with shipped provenance/"; nice -n 19 "$PY" "$B/tools/compare_outputs.py" "$B/provenance" "$OUT" results.json a5_results.json gate0_results.json e1_results.json e1_report.json e1_headtree.json e2_results.json e3_results.json e3_disclosures.json e4_results.json derived.json errata_resolved.json | tee "$OUT/COMPARE.txt" | tail -15
echo "== compare E4 side outputs with the frozen depth/E4_followup_window/out/"; nice -n 19 "$PY" "$B/tools/compare_outputs.py" "$P/depth/E4_followup_window/out" "$OUT" e4_gate0.json e4_results.json posthoc_s3_conf_top5.json | tee "$OUT/COMPARE_E4.txt"
if [ $INDEP = 1 ]; then echo "== independent number check (Analyst #18; reads E4 from the frozen E4 JSONs, shown identical above)"
  nice -n 19 "$PY" "$B/independent_check/indep_number_check.py" --bundle "$B" --outputs "$OUT" --report-dir "$OUT/independent_check" > "$OUT/indep_number_check.log" 2>&1 \
    && grep -m1 "Independent result" "$OUT/independent_check/INDEP_NUMBER_CHECK.md" | sed "s/^/   /" || echo "   independent check FAILED (see $OUT/indep_number_check.log)"; fi
if [ $PDF = 1 ]; then echo "== PDF rebuild (optional; never fails the run)"; PYTHON="$PY" "$B/tools/build_pdf.sh" "$OUT" || true
else echo "== PDF rebuild: skipped (--no-pdf); shipped $B/PAPER.pdf sha256 $(sha256sum "$B/PAPER.pdf" | cut -d" " -f1)"; fi
echo "TOTAL wall $(( $(date +%s) - T0 )) s; per-stage wall/CPU in $OUT/timings.jsonl"
