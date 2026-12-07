#!/bin/sh
# A4 chain: score OFF lock (fallback: locked run.py --score on MEM_ABORT), then gate0 OFF lock (fallback: locked gate0.py), then done + backup.
cd /workspace/lab/c_vfc_tests_confirm
export OMP_NUM_THREADS=1
nice -n 19 python3 score_nolock.py > logs/score.stdout 2>&1; rc=$?
if [ -f logs/MEM_ABORT_score ]; then nice -n 19 python3 run.py --score > logs/score.stdout 2>&1; rc=$?; fi
./backup.sh >> logs/backup_after_score.log 2>&1
rc0=skipped
if [ $rc -eq 0 ]; then
  nice -n 19 python3 gate0_nolock.py > logs/gate0.stdout 2>&1; rc0=$?
  if [ -f logs/MEM_ABORT_gate0 ]; then nice -n 19 python3 gate0.py > logs/gate0.stdout 2>&1; rc0=$?; fi
fi
echo "score exit $rc gate0 exit $rc0 at $(TZ=America/New_York date)" > logs/score_done.txt
./backup.sh >> logs/backup_after_score.log 2>&1
