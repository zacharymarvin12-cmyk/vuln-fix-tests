"""A4 OPERATIONAL: run the frozen gate0.main() OFF cpu.lock at nice 19, same memory watchdog (logs/gate0_mem.json,
logs/MEM_ABORT_gate0). gate0.main() verifies GATE0.sha256 and run.gate() itself and then calls run.take_lock(); here
fcntl.flock is replaced by a no-op for this process only, so take_lock() opens cpu.lock read-only and returns without locking
(the lock file is neither locked, written nor deleted; its 'lock acquired' line is therefore not a real acquisition). gate0.py unchanged."""
import fcntl, importlib.util, time
HERE = '/workspace/lab/c_vfc_tests_confirm'
s = importlib.util.spec_from_file_location('score_nolock', f'{HERE}/score_nolock.py'); S = importlib.util.module_from_spec(s); s.loader.exec_module(S)
g = importlib.util.spec_from_file_location('gate0', f'{HERE}/gate0.py'); G = importlib.util.module_from_spec(g); g.loader.exec_module(G)
if __name__ == '__main__':
    fcntl.flock = lambda *a, **k: None
    M = S.start('gate0'); print(f'GATE0 OFF cpu.lock (A4); start {time.ctime()}', flush=True); t0 = time.time()
    G.main(); print(f'gate0 wall {time.time() - t0:.0f}s peak RSS {M["peak_rss_gb"]} GB', flush=True)
