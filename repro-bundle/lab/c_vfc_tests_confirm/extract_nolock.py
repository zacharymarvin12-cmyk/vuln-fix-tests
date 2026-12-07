"""Operational amendment A3 (AMENDMENTS.md): run the frozen run.extract() WITHOUT cpu.lock at nice 19, after the same gate()
hash check. Allowed only while single-process (run.extract is serial; git children run one at a time), process-group peak RSS
<= 2 GB and MemAvailable >= 3 GB. A watchdog samples every 5 s the summed RSS of every process in this process group (this
python + its git children) and /proc/meminfo MemAvailable; on breach it writes logs/MEM_ABORT and kills the group (exit by
SIGKILL); the chain then falls back to the locked `run.py --extract`. Peak RSS / min MemAvailable go to logs/extract_mem.json.
run.py is unchanged. extract() writes its outputs only at the end and is deterministic (seeded), so a rerun overwrites cleanly."""
import os, signal, threading, time, json, importlib.util
HERE = '/workspace/lab/c_vfc_tests_confirm'; MAX_RSS = 2 * 1024 ** 3; MIN_AVAIL = 3 * 1024 ** 3; PAGE = os.sysconf('SC_PAGE_SIZE')
spec = importlib.util.spec_from_file_location('run', f'{HERE}/run.py'); run = importlib.util.module_from_spec(spec); spec.loader.exec_module(run)

def group_rss(pgid):
    tot, n = 0, 0
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try:
            st = open(f'/proc/{p}/stat').read(); f = st[st.rindex(')') + 2:].split()
            if int(f[2]) == pgid: tot += int(f[21]) * PAGE; n += 1          # field 5 = pgrp, field 24 = rss (pages)
        except (FileNotFoundError, ProcessLookupError, ValueError, IndexError): pass
    return tot, n
def mem_avail():
    for l in open('/proc/meminfo'):
        if l.startswith('MemAvailable:'): return int(l.split()[1]) * 1024
M = {'peak_rss_bytes': 0, 'min_memavailable_bytes': None, 'max_procs_in_group': 0, 'samples': 0}
def dump(extra=None):
    d = dict(M, **(extra or {}), peak_rss_gb=round(M['peak_rss_bytes'] / 1024 ** 3, 3),
             min_memavailable_gb=round((M['min_memavailable_bytes'] or 0) / 1024 ** 3, 3), updated=time.ctime())
    json.dump(d, open(f'{HERE}/logs/extract_mem.json', 'w'), indent=1)
def watchdog(pgid):
    while True:
        rss, n = group_rss(pgid); av = mem_avail(); M['samples'] += 1
        M['peak_rss_bytes'] = max(M['peak_rss_bytes'], rss); M['max_procs_in_group'] = max(M['max_procs_in_group'], n)
        M['min_memavailable_bytes'] = av if M['min_memavailable_bytes'] is None else min(M['min_memavailable_bytes'], av)
        if M['samples'] % 12 == 0: dump()
        if rss > MAX_RSS or av < MIN_AVAIL:
            msg = f'{time.ctime()} MEM_ABORT rss {rss / 1024 ** 3:.2f} GB (limit 2) memavail {av / 1024 ** 3:.2f} GB (floor 3)\n'
            open(f'{HERE}/logs/MEM_ABORT', 'w').write(msg); dump({'aborted': msg.strip()}); print(msg, flush=True)
            os.killpg(pgid, signal.SIGKILL)
        time.sleep(5)
if __name__ == '__main__':
    os.setpgrp(); pgid = os.getpgrp()
    cur = os.nice(0)
    if cur < 19: os.nice(19 - cur)
    os.environ['OMP_NUM_THREADS'] = '1'
    run.gate()
    print(f'gate OK; extract WITHOUT cpu.lock (A3); start {time.ctime()}; MemAvailable {mem_avail() / 1024 ** 3:.2f} GB', flush=True)
    threading.Thread(target=watchdog, args=(pgid,), daemon=True).start()
    t0, c0 = time.time(), time.process_time()
    run.extract()
    import resource; ch = resource.getrusage(resource.RUSAGE_CHILDREN)
    cpu = time.process_time() - c0 + ch.ru_utime + ch.ru_stime
    dump({'done': True, 'wall_s': round(time.time() - t0), 'cpu_s': round(cpu)})
    print(f'extract wall {time.time() - t0:.0f}s cpu {cpu:.0f}s; peak RSS {M["peak_rss_bytes"] / 1024 ** 3:.2f} GB; '
          f'min MemAvailable {(M["min_memavailable_bytes"] or 0) / 1024 ** 3:.2f} GB; end {time.ctime()}', flush=True)
