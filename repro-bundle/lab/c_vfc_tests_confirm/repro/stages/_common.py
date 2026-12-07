"""Shared helpers for the reproducibility wrappers. The wrappers only IMPORT the frozen project code and point its
output paths at repro/work/ (copies of the cached inputs); no frozen file, out/, depth/out/, logs/, labelling/ or data/ is written."""
import json, os, shutil, sys, time, resource
# BUNDLE: paths derived from this file's location (bundle/lab/c_vfc_tests_confirm/repro/stages/_common.py); outputs go to $VFC_OUT.
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LAB = os.path.dirname(PROJ)
DEPTH = f'{PROJ}/depth'
REPRO = f'{PROJ}/repro'
OUT = os.environ.get('VFC_OUT') or sys.exit('VFC_OUT not set: run via the bundle run_all.sh --out-dir DIR')
OUT = os.path.abspath(OUT)
WORK = f'{OUT}/work'
CLONES = all(os.path.isdir(p) for p in (f'{PROJ}/repos', f'{DEPTH}/repos'))   # optional big inputs (see bundle README, scope)
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ['GIT_NO_LAZY_FETCH'] = '1'          # blobless clones: never fetch a missing blob from the network
os.environ['GIT_TERMINAL_PROMPT'] = '0'
if os.nice(0) < 19: os.nice(19 - os.nice(0))

def stage_dir(name):
    d = f'{WORK}/{name}'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d); os.makedirs(OUT, exist_ok=True); return d

def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst); return dst

def dump(obj, name):
    p = f'{OUT}/{name}'; json.dump(obj, open(p, 'w'), indent=1, default=float); return p

class Timer:
    def __init__(self, name): self.name = name
    def __enter__(self):
        self.t0 = time.time(); r = resource.getrusage(resource.RUSAGE_SELF); c = resource.getrusage(resource.RUSAGE_CHILDREN)
        self.c0 = r.ru_utime + r.ru_stime + c.ru_utime + c.ru_stime; return self
    def __exit__(self, *a):
        r = resource.getrusage(resource.RUSAGE_SELF); c = resource.getrusage(resource.RUSAGE_CHILDREN)
        rec = {'stage': self.name, 'wall_s': round(time.time() - self.t0, 2),
               'cpu_s': round(r.ru_utime + r.ru_stime + c.ru_utime + c.ru_stime - self.c0, 2),
               'peak_rss_mb': round(r.ru_maxrss / 1024, 1), 'python': sys.executable,
               'finished': __import__('datetime').datetime.now(__import__('zoneinfo').ZoneInfo('America/New_York')).strftime('%Y-%m-%d %H:%M:%S ET')}
        os.makedirs(OUT, exist_ok=True)
        with open(f'{OUT}/timings.jsonl', 'a') as f: f.write(json.dumps(rec) + '\n')
        print('TIMING', json.dumps(rec), flush=True)

def check_venv():
    # BUNDLE: any fresh venv is accepted, but it must be a venv and carry the pinned versions (requirements.lock)
    if sys.prefix == sys.base_prefix: sys.exit(f'REFUSED: run inside a venv built from requirements.lock (got {sys.executable})')
    import numpy, scipy
    if (numpy.__version__, scipy.__version__) != ('2.5.5', '1.18.1'): sys.exit(f'REFUSED: numpy {numpy.__version__} / scipy {scipy.__version__} != pinned 2.5.5 / 1.18.1')
