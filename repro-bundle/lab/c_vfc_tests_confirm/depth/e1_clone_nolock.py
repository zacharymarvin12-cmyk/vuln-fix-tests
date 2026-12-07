"""Operational wrapper (AMENDMENTS A2): run the frozen e1.gate() + e1.clone() unchanged, with run.du patched to skip files that
vanish mid-walk (git *.lock race; same fix as ../clone_nolock.py in the confirmatory run). Watchdog as in e1.py."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import e1
def du_safe(path):
    t = 0
    for d, _, fs in os.walk(path):
        for f in fs:
            try: t += os.path.getsize(os.path.join(d, f))
            except OSError: pass
    return t
e1.R0.du = du_safe
if __name__ == '__main__':
    if os.nice(0) < 19: os.nice(19 - os.nice(0))
    os.environ['OMP_NUM_THREADS'] = '1'
    e1.gate(); e1.watchdog('clone', f'{HERE}/logs'); e1.clone()
