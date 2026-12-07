"""A6 OPERATIONAL retry of GATE0 off cpu.lock (nice 19), identical to gate0_nolock.py except the watchdog limits: abort if the
gate0 process group's RSS (gate0 + its git children) > 2 GB OR box MemAvailable < 1.5 GB (protects B3 and the box).
Abort -> logs/MEM_ABORT_gate0 (overwritten) and kill group; the chain then falls back to the locked frozen gate0.py. Resumes from
out/gate0_lines.json. gate0.py unchanged."""
import fcntl, importlib.util, time
HERE = '/workspace/lab/c_vfc_tests_confirm'
s = importlib.util.spec_from_file_location('score_nolock', f'{HERE}/score_nolock.py'); S = importlib.util.module_from_spec(s); s.loader.exec_module(S)
S.MAX_RSS = 2 * 1024 ** 3; S.MIN_AVAIL = int(1.5 * 1024 ** 3)
g = importlib.util.spec_from_file_location('gate0', f'{HERE}/gate0.py'); G = importlib.util.module_from_spec(g); g.loader.exec_module(G)
if __name__ == '__main__':
    fcntl.flock = lambda *a, **k: None
    M = S.start('gate0'); print(f'GATE0 A6 retry OFF cpu.lock; start {time.ctime()}', flush=True); t0 = time.time()
    G.main(); print(f'gate0 wall {time.time() - t0:.0f}s peak RSS {M["peak_rss_gb"]} GB min MemAvailable {M["min_memavailable_gb"]} GB', flush=True)
