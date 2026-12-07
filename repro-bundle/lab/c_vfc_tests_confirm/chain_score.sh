#!/bin/sh
# Registered --score per PREREG §10 (run.py takes cpu.lock itself, nice 19), then backup. Operational only.
cd /workspace/lab/c_vfc_tests_confirm
export OMP_NUM_THREADS=1
nice -n 19 python3 run.py --score > logs/score.stdout 2>&1; rc=$?
echo "score exit $rc at $(TZ=America/New_York date)" > logs/score_done.txt
./backup.sh >> logs/backup_after_score.log 2>&1
