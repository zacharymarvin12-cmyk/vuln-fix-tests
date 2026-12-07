"""Operational amendment A1 (AMENDMENTS.md): run the frozen run.clone() WITHOUT cpu.lock (network-bound), at nice 19, after the
same gate() hash check, with a disk guard: if free space on /workspace drops below 5 GB, kill the in-flight git clone and abort
(exit 3, logs/DISK_ABORT). run.py itself is unchanged; extract still goes through `run.py --extract` (takes cpu.lock)."""
import os, shutil, signal, sys, threading, time, importlib.util
HERE = '/workspace/lab/c_vfc_tests_confirm'; MIN_FREE = 5 * 1024 ** 3
spec = importlib.util.spec_from_file_location('run', f'{HERE}/run.py'); run = importlib.util.module_from_spec(spec); spec.loader.exec_module(run)

# --- A2 OPERATIONAL patches (see AMENDMENTS.md A2) ---
import csv, statistics
def _du_safe(path):
    tot = 0
    for d, _, fs in os.walk(path):
        for f in fs:
            try: tot += os.path.getsize(os.path.join(d, f))
            except FileNotFoundError: pass   # git lock/temp files vanish mid-walk (run-1 crash)
    return tot
run.du = _du_safe
_walls = [float(r['wall_s']) for r in csv.DictReader(open(f'{HERE}/logs/repo_timing_clone_run1.csv')) if r['status'] == 'ok']
_orig_stop = run.Timer.stop
def _stop(self, item, status):
    wall = time.time() - self.t0; _orig_stop(self, item, status)
    if wall < 1.0: return                       # already cloned in run 1 (skipped)
    med = statistics.median(_walls) if len(_walls) >= 3 else None; _walls.append(wall)
    if med is not None and wall > 2 * med:
        print(f'SLOW REPO WALL ({wall:.0f}s > 2x median {med:.0f}s): {item}', flush=True)
        open(f'{HERE}/logs/SLOW_REPO_ALERTS.txt', 'a').write(f'{time.ctime()} {item} wall {wall:.0f}s median {med:.0f}s\n')
run.Timer.stop = _stop

def guard():
    while True:
        free = shutil.disk_usage('/workspace').free
        if free < MIN_FREE:
            open(f'{HERE}/logs/DISK_ABORT', 'w').write(f'free {free} B < 5 GB at {time.ctime()}\n')
            print(f'DISK GUARD: free {free / 1024 ** 3:.1f} GB < 5 GB, aborting clone', flush=True)
            os.killpg(0, signal.SIGKILL)
        time.sleep(10)
if __name__ == '__main__':
    os.setpgrp()                                    # own process group so the guard can kill git children too
    cur = os.nice(0)
    if cur < 19: os.nice(19 - cur)
    run.gate()
    print(f'gate OK; cloning without cpu.lock; free {shutil.disk_usage("/workspace").free / 1024 ** 3:.1f} GB', flush=True)
    threading.Thread(target=guard, daemon=True).start()
    t0 = time.time(); run.clone(); print(f'clone wall {time.time() - t0:.0f}s', flush=True)
