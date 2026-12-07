"""Stage main: frozen run.score() (label gate, primary D, guards, descriptives, decide) on copies of the cached extract
out/matched.json + out/label_key.SEALED.json + labelling/labels.csv. Also verifies every PREREG.sha256 hash (run.gate())."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
with Timer('main_score'):
    sys.path.insert(0, PROJ); import run                     # note: run.py chdirs to the project dir on import (read-only use)
    run.gate(); print('PREREG hash gate OK')
    W = stage_dir('main')
    cp(f'{PROJ}/out/matched.json', f'{W}/out/matched.json'); cp(f'{PROJ}/out/label_key.SEALED.json', f'{W}/out/label_key.SEALED.json')
    cp(f'{PROJ}/labelling/labels.csv', f'{W}/labelling/labels.csv')
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): res = run.score(out=f'{W}/out', lab=f'{W}/labelling')
    print('main call:', res['decision']); print('wrote', dump(res, 'results.json'))
