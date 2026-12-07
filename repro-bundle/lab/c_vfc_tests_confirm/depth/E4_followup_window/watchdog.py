"""Off-lock guard: nice 19, 1 thread; kill own process group if group RSS > 2 GB or MemAvailable < 1.5 GB (5 s samples)."""
import os, signal, threading, time, json
def _rss(pgid):
    t = 0
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try:
            if os.getpgid(int(p)) != pgid: continue
            for l in open(f'/proc/{p}/status'):
                if l.startswith('VmRSS:'): t += int(l.split()[1]) * 1024
        except Exception: pass
    return t
def _avail():
    for l in open('/proc/meminfo'):
        if l.startswith('MemAvailable:'): return int(l.split()[1]) * 1024
def start(tag, logdir):
    os.setpgrp(); pg = os.getpgrp(); os.nice(max(0, 19 - os.nice(0))); os.environ['OMP_NUM_THREADS'] = '1'
    M = {'peak_rss_gb': 0, 'min_avail_gb': 1e9}
    def w():
        while True:
            r, a = _rss(pg), _avail(); M['peak_rss_gb'] = max(M['peak_rss_gb'], round(r / 2**30, 3)); M['min_avail_gb'] = min(M['min_avail_gb'], round(a / 2**30, 3))
            json.dump(M, open(f'{logdir}/{tag}_mem.json', 'w'))
            if r > 2 * 2**30 or a < 1.5 * 2**30:
                open(f'{logdir}/MEM_ABORT_{tag}', 'w').write(f'{time.ctime()} rss {r} avail {a}\n'); os.killpg(pg, signal.SIGKILL)
            time.sleep(5)
    threading.Thread(target=w, daemon=True).start(); return M
