#!/bin/sh
# E1 chain (AMENDMENTS A1). Off cpu.lock; each phase in its own session; one under-lock retry on a watchdog abort.
cd /workspace/lab/c_vfc_tests_confirm/depth
export OMP_NUM_THREADS=1
ts() { TZ=America/New_York date '+%Y-%m-%d %H:%M:%S ET'; }
echo "chain start $(ts)" > logs/e1_chain.log; date +%s > logs/e1_start.epoch
phase() {   # $1 = phase name; $2.. = command
  ph=$1; shift
  echo "$ph start $(ts)" >> logs/e1_chain.log
  setsid nice -n 19 "$@" > logs/e1_$ph.stdout 2>&1; rc=$?
  if [ -e logs/MEM_ABORT_e1_$ph ]; then
    echo "$ph MEM_ABORT $(ts); retry once under cpu.lock" >> logs/e1_chain.log; mv logs/MEM_ABORT_e1_$ph logs/MEM_ABORT_e1_${ph}_offlock
    setsid nice -n 19 python3 -c "import fcntl,os,sys,subprocess; fd=open('/workspace/lab/cpu.lock','r'); fcntl.flock(fd, fcntl.LOCK_EX); sys.exit(subprocess.call(sys.argv[1:]))" "$@" > logs/e1_${ph}_locked.stdout 2>&1; rc=$?
  fi
  echo "$ph end rc=$rc $(ts)" >> logs/e1_chain.log
  ../backup.sh >> logs/e1_backup.log 2>&1
  [ $rc -eq 0 ] || { echo "FAILED at $ph rc=$rc $(ts)" > logs/e1_done.txt; exit $rc; }
}
phase clone python3 e1_clone_nolock.py
phase headtree python3 e1_report.py --headtree
phase extract python3 e1.py --extract
phase score python3 e1.py --score
phase report python3 e1_report.py --report
echo "DONE $(ts) wall_s=$(( $(date +%s) - $(cat logs/e1_start.epoch) ))" > logs/e1_done.txt
