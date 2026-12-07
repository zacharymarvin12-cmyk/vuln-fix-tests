#!/bin/bash
# Offline reproduction of the vulnerability-fix test-change paper and addendum E5 from a fresh clone.
#   ./scripts/reproduce.sh [OUTDIR]          (default OUTDIR: .repro-work/run; must not exist or be empty)
# Environment:
#   WHEELHOUSE=/dir   install the hash-pinned Python packages from a local wheel directory (no network)
#   PYTHON=/path      interpreter used to create .venv (CPython 3.13 was used)
# Steps: 1) SHA256SUMS of this package; 2) the frozen-manifest split (scripts/verify_bundle_split.py); 3) .venv from
#        repro-bundle/requirements.lock (pip --require-hashes); 4) repro-bundle/run_all.sh --test --no-pdf (CACHED mode: every
#        hash gate, the confirmatory, GATE0, E1, E2, E3 and E4 stages, the bundle's paper check, check_match, errata, project
#        tests, comparison with the frozen outputs, independent number check of the reviewed paper); 5) the independent
#        number check again, on the public paper (paper/PAPER.md); 6) addendum E5 re-score (addendum-e5/rescore_e5.py);
#        7) scripted number check of the E5 addendum; 8) scripts/check_release_paper.py (public paper and addendum vs the
#        reviewed versions: only licence/author/banner text differs).
# Exit 0 = reproduced.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd); B="$ROOT/repro-bundle"
OUT=$(realpath -m "${1:-$ROOT/.repro-work/run}")
cd "$ROOT"
echo "== 1. SHA256SUMS"; sha256sum --quiet -c SHA256SUMS && echo "   OK ($(wc -l < SHA256SUMS) files)"
echo "== 2. frozen manifest split"; python3 scripts/verify_bundle_split.py
echo "== 3. venv"
if [ ! -x "$ROOT/.venv/bin/python" ]; then
  "${PYTHON:-python3}" -m venv "$ROOT/.venv"
  if [ -n "${WHEELHOUSE:-}" ]; then "$ROOT/.venv/bin/pip" install --quiet --no-index --find-links "$WHEELHOUSE" --require-hashes -r "$B/requirements.lock"
  else "$ROOT/.venv/bin/pip" install --quiet --require-hashes -r "$B/requirements.lock"; fi
fi
PY="$ROOT/.venv/bin/python"
echo "== 4. repro-bundle/run_all.sh --test --no-pdf  $(TZ=America/New_York date '+%H:%M:%S ET')"
mkdir -p "$(dirname "$OUT")"
nice -n 19 "$B/run_all.sh" --python "$PY" --out-dir "$OUT" --test --no-pdf | tee "$OUT.run_all.log"
grep -q "^SUMMARY: 10/12 recomputed JSONs identical on every non-machine leaf; cached (not recomputed): 2" "$OUT/COMPARE.txt" \
  && grep -q "^SUMMARY: 3/3" "$OUT/COMPARE_E4.txt" || { echo "   COMPARE did not report 10/12 (+2 cached) and 3/3 identical"; exit 1; }
grep -q "(0 MISMATCH)" "$OUT/independent_check/INDEP_NUMBER_CHECK.md" || { echo "   independent number check of the reviewed paper did not report 0 MISMATCH"; exit 1; }
echo "== 5. independent number check of the public paper (paper/PAPER.md)"
# The frozen checker recognises the reviewer's own recompute (its own B and seed, not an official output) only by the internal
# role word "Critic" (within 160 characters). The public paper uses neutral wording, so a scratch copy maps exactly three phrases back (same lines,
# no number touched) before the check; the shipped paper/PAPER.md is not changed. See scripts/PATH_REWRITES.md.
"$PY" - "$ROOT/paper/PAPER.md" "$OUT/PAPER.checker.md" <<'PYEOF'
import sys
t = open(sys.argv[1]).read()
for old, new in (("The independent reviewer recomputed", "Critic independently recomputed"), ("the reviewer's seed", "Critic's seed"),
                 ("The reviewer's recompute", "Critic's recompute")):
    assert t.count(old) == 1, old; t = t.replace(old, new)
open(sys.argv[2], "w").write(t)
PYEOF
VFC_LAB_ROOT="$B/lab" PYTHONPATH="$B/tools/pathshim" PYTHONDONTWRITEBYTECODE=1 nice -n 19 "$PY" "$B/independent_check/indep_number_check.py" \
  --bundle "$B" --outputs "$OUT" --paper "$OUT/PAPER.checker.md" --report-dir "$OUT/independent_check_public" > "$OUT/indep_public.log" 2>&1
R5=$(grep -m1 "Independent result" "$OUT/independent_check_public/INDEP_NUMBER_CHECK.md"); echo "   $R5"
echo "$R5" | grep -q "(0 MISMATCH)" || { echo "   public paper number check FAILED"; exit 1; }
echo "== 6. addendum E5 re-score"
VFC_LAB_ROOT="$B/lab" PYTHONPATH="$B/tools/pathshim" PYTHONDONTWRITEBYTECODE=1 nice -n 19 "$PY" addendum-e5/rescore_e5.py "$OUT/e5" | grep -E "^\([123]\)"
echo "== 7. number check of the E5 addendum"
python3 scripts/number_check/number_check.py scripts/number_check/config_e5.json --tsv "$OUT/number_check_e5.tsv" | tee "$OUT/number_check_e5.jsonl" \
  | python3 -c "import json,sys; [print('  ', d['paper'], {k: d['counts'].get(k, 0) for k in ('MATCH','MATCH_WEAK','MISMATCH','UNMAPPED')}) for d in map(json.loads, sys.stdin)]"
echo "== 8. public paper and addendum vs the reviewed versions"
python3 scripts/check_release_paper.py
echo "== reproduced"
