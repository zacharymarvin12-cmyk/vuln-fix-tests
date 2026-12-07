"""Stage A5: frozen a5.score() with a5.HERE pointed at repro/work/a5 (copies of out/a5_key.SEALED.json, labelling/a5_labels.csv)."""
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
with Timer('a5_score'):
    sys.path.insert(0, PROJ); import a5
    W = stage_dir('a5'); cp(f'{PROJ}/out/a5_key.SEALED.json', f'{W}/out/a5_key.SEALED.json'); cp(f'{PROJ}/labelling/a5_labels.csv', f'{W}/labelling/a5_labels.csv')
    a5.HERE = W
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): a5.score()
    print('wrote', dump(json.load(open(f'{W}/out/a5_results.json')), 'a5_results.json'))
