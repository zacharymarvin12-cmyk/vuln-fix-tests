"""A4 OPERATIONAL: run the frozen run.score() OFF cpu.lock at nice 19 after run.gate(), under the same memory watchdog as
extract_nolock.py (group RSS <= 2 GB, MemAvailable >= 3 GB, 5 s samples; breach -> logs/MEM_ABORT_score, kill group).
Peak RSS / min MemAvailable -> logs/score_mem.json. run.py unchanged."""
import os, signal, threading, time, json, importlib.util
HERE = '/workspace/lab/c_vfc_tests_confirm'; MAX_RSS = 2 * 1024 ** 3; MIN_AVAIL = 3 * 1024 ** 3
def load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
X = load('extract_nolock', f'{HERE}/extract_nolock.py')          # reuse group_rss / mem_avail (A3 code, unchanged)
def watch(pgid, tag, M):
    while True:
        rss, n = X.group_rss(pgid); av = X.mem_avail(); M['samples'] += 1
        M['peak_rss_gb'] = max(M['peak_rss_gb'], round(rss / 1024 ** 3, 3)); M['min_memavailable_gb'] = min(M['min_memavailable_gb'], round(av / 1024 ** 3, 3))
        json.dump(M, open(f'{HERE}/logs/{tag}_mem.json', 'w'), indent=1)
        if rss > MAX_RSS or av < MIN_AVAIL:
            open(f'{HERE}/logs/MEM_ABORT_{tag}', 'w').write(f'{time.ctime()} rss {rss} avail {av}\n'); os.killpg(pgid, signal.SIGKILL)
        time.sleep(5)
def start(tag):
    os.setpgrp(); pgid = os.getpgrp(); cur = os.nice(0)
    if cur < 19: os.nice(19 - cur)
    os.environ['OMP_NUM_THREADS'] = '1'; M = {'samples': 0, 'peak_rss_gb': 0.0, 'min_memavailable_gb': 1e9}
    threading.Thread(target=watch, args=(pgid, tag, M), daemon=True).start(); return M
if __name__ == '__main__':
    run = X.run; run.gate(); M = start('score'); t0 = time.time()
    print(f'gate OK; score OFF cpu.lock (A4); start {time.ctime()}', flush=True)
    run.score(); M['wall_s'] = round(time.time() - t0); json.dump(M, open(f'{HERE}/logs/score_mem.json', 'w'), indent=1)
    print(f'score wall {M["wall_s"]}s peak RSS {M["peak_rss_gb"]} GB min MemAvailable {M["min_memavailable_gb"]} GB', flush=True)
