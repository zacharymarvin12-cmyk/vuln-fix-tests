#!/bin/sh
# A3 chain: extract outside cpu.lock under the memory watchdog; on MEM_ABORT fall back to the locked run.py --extract
# (partial out/ and labelling/ are removed first; extract is deterministic and writes outputs only at the end). Then mark done + backup.
cd /workspace/lab/c_vfc_tests_confirm
export OMP_NUM_THREADS=1
nice -n 19 python3 extract_nolock.py >> logs/extract.stdout 2>&1; rc=$?
if [ -f logs/MEM_ABORT ]; then
  echo "[$(TZ=America/New_York date)] MEM_ABORT -> fallback: locked run.py --extract" >> logs/extract.stdout
  rm -rf out labelling
  nice -n 19 python3 run.py --extract >> logs/extract.stdout 2>&1; rc=$?; mode=locked_fallback
else mode=nolock; fi
echo "chain exit $rc mode $mode at $(TZ=America/New_York date)" > logs/chain_done.txt
./backup.sh >> logs/backup_after_extract.log 2>&1
