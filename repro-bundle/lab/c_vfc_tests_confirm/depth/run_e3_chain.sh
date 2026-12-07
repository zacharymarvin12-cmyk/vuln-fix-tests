#!/bin/sh
cd /workspace/lab/c_vfc_tests_confirm/depth; export OMP_NUM_THREADS=1
ts() { TZ=America/New_York date '+%Y-%m-%d %H:%M:%S ET'; }
date +%s > logs/e3_start.epoch; echo "chain start $(ts)" > logs/e3_chain.log
for ph in classify score; do
  echo "$ph start $(ts)" >> logs/e3_chain.log
  setsid nice -n 19 python3 e3.py --$ph > logs/e3_$ph.stdout 2>&1; rc=$?
  echo "$ph end rc=$rc $(ts)" >> logs/e3_chain.log; ../backup.sh >> logs/e3_backup.log 2>&1
  if [ -e logs/MEM_ABORT_e1_e3_$ph ] || [ $rc -ne 0 ]; then echo "FAILED/ABORT at $ph rc=$rc $(ts)" > logs/e3_done.txt; exit 1; fi
done
echo "DONE $(ts) wall_s=$(( $(date +%s) - $(cat logs/e3_start.epoch) ))" > logs/e3_done.txt
