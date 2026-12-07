#!/bin/sh
# A6: GATE0 retry off lock; on MEM_ABORT fall back ONCE to the locked frozen gate0.py (no further retry); then done + backup.
cd /workspace/lab/c_vfc_tests_confirm
export OMP_NUM_THREADS=1
mv -f logs/MEM_ABORT_gate0 logs/MEM_ABORT_gate0_A4 2>/dev/null; mv -f logs/gate0_mem.json logs/gate0_mem_A4.json 2>/dev/null
nice -n 19 python3 gate0_nolock_a6.py > logs/gate0.stdout 2>&1; rc0=$?; mode=nolock_A6
if [ -f logs/MEM_ABORT_gate0 ]; then nice -n 19 python3 gate0.py >> logs/gate0.stdout 2>&1; rc0=$?; mode=locked_fallback; fi
echo "score exit 0 (7:46 AM ET) gate0 exit $rc0 mode $mode at $(TZ=America/New_York date)" > logs/score_done.txt
./backup.sh >> logs/backup_after_score.log 2>&1
