#!/bin/sh
# E4 main analysis chain. Refuses unless CRITIC_CLEARED_E4 exists (plan review) and E4.sha256 verifies (checked again in e4.py).
set -e
cd "$(dirname "$0")"
[ -f CRITIC_CLEARED_E4 ] || { echo "REFUSED: CRITIC_CLEARED_E4 missing"; exit 2; }
OMP_NUM_THREADS=1 GIT_NO_LAZY_FETCH=1 nice -n 19 python3 e4.py --main > logs/e4_main.stdout 2>&1
date > logs/e4_done.txt
sh ../../backup.sh >> logs/e4_main.stdout 2>&1
