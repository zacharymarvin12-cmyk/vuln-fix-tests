#!/bin/bash
# One-command reproduction of the vfc paper v2 numbers from CACHED data (no network, no re-cloning).
#   repro/run_all.sh        main + A5 + GATE0 + E1 + E2 + E3 (+ E3 disclosures) from cached extracts -> repro/out/,
#                           derived counts, paper/check_numbers.py against the reproduced JSONs, MATCH table, check_match tests
#   repro/run_all.sh heads  re-record per-clone HEADs -> repro/clone_heads.tsv (read-only git rev-parse; not part of the default run)
#   repro/run_all.sh test   only the project's own test suites + known-answer smoke runs in the pinned venv
#   repro/run_all.sh full   additionally: E3 classifier re-derived from the local clones (all 6,676 commits) and the
#                           main + E1 extract re-run on the first FULL_N repos (default 15; FULL_N=all for everything, ~20 min)
# nice 19, OMP_NUM_THREADS=1, one core, peak RSS < 0.2 GB: no cpu.lock needed. Writes only under repro/.
set -euo pipefail
cd "$(dirname "$0")"; R=$(pwd)
PY="$R/.venv/bin/python"
[ -x "$PY" ] || { echo "missing $PY -- create it: uv venv --python 3.13.5 .venv && uv pip install --python .venv/bin/python -r requirements.lock"; exit 1; }
export OMP_NUM_THREADS=1 GIT_NO_LAZY_FETCH=1 GIT_TERMINAL_PROMPT=0 PYTHONDONTWRITEBYTECODE=1
# hash-pin of code outside the project (/workspace/lab/_lib/stats.py, every CI): abort loudly if it changed
sha256sum --quiet -c MANIFEST.sha256 || { echo "!!! MANIFEST HASH MISMATCH: a pinned dependency changed (see repro/MANIFEST.sha256). ABORTING; results would not be trustworthy." >&2; exit 2; }
echo "== MANIFEST.sha256 OK (_lib/stats.py pinned)"
if [ "${1:-}" = "heads" ]; then   # re-record per-clone HEADs (overwrites repro/clone_heads.tsv; first recorded 2026-11-21 4:17 PM ET)
  nice -n 19 "$PY" stages/clone_heads.py | tail -1; exit 0
fi
if [ "${1:-}" = "test" ]; then
  (cd .. && nice -n 19 "$PY" -m pytest -q -p no:cacheprovider test_a5.py test_common_confirm.py test_decide.py test_gate0.py test_sample_confirm.py | tail -1)
  (cd ../depth && nice -n 19 "$PY" -m pytest -q -p no:cacheprovider test_decide_depth.py test_e1_report.py test_e3.py test_e3_decide.py | tail -1)
  nice -n 19 "$PY" -m pytest -q -p no:cacheprovider test_check_match.py | tail -1
  for m in go kill; do (cd .. && nice -n 19 "$PY" run.py --smoke $m | tail -1 | cut -c1-90); (cd ../depth && nice -n 19 "$PY" e1.py --smoke $m | tail -1 | cut -c1-110); done
  exit 0
fi
mkdir -p out; : > out/timings.jsonl
T0=$(date +%s)
run() { echo "== $1  $(TZ=America/New_York date '+%H:%M:%S ET')"; nice -n 19 "$PY" "stages/$1.py" > "out/$1.log" 2>&1 || { echo "FAILED at $1 (see repro/out/$1.log)"; tail -5 "out/$1.log"; exit 1; }
       grep -E "call|OK|identical|wrote|rc" "out/$1.log" | grep -v '^ ' | sed 's/^/   /' || true; }
for s in main_score a5_score a5_candidates gate0_score e1_score e2_score e3_score derived paper_check provenance; do run $s; done
if [ "${1:-}" = "full" ]; then run full_e3_classify; run full_main_extract_subset; fi
echo "== check_match"; nice -n 19 "$PY" check_match.py | head -1
echo "== errata_resolved"; nice -n 19 "$PY" errata_resolved.py || { echo "ERRATA CHECK FAILED (see repro/out/errata_resolved.json)"; exit 1; }
echo "== test_check_match"; nice -n 19 "$PY" -m pytest -q -p no:cacheprovider test_check_match.py 2>&1 | tail -1
echo "TOTAL wall $(( $(date +%s) - T0 )) s; per-stage wall/CPU in repro/out/timings.jsonl"
