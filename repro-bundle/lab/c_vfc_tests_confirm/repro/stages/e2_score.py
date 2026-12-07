"""Stage E2: frozen e2.run() exactly as e2.py's __main__ (minus the watchdog), on the cached matched tables, the frozen
depth/out/eco_map.json and the E1 frame languages."""
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
with Timer('e2_score'):
    sys.path.insert(0, DEPTH); import e2
    emap = json.load(open(f'{DEPTH}/out/eco_map.json'))
    conf = e2.run(e2.rows(json.load(open(f'{PROJ}/out/matched.json'))), lambda r: 'Other' if emap[r] in e2.OTHER_ECO else emap[r])
    lang = json.load(open(f'{DEPTH}/data/e1_frame.json'))['language']
    ext = e2.run(e2.rows(json.load(open(f'{DEPTH}/out/e1_matched.json'))), lambda r: e2.LANGFAM.get(lang.get(r), 'Other'))
    res = {'confirmatory_by_ecosystem': conf, 'E1_by_language_family': ext}
    print('E2 calls:', conf['decision']['call'], ext['decision']['call']); print('wrote', dump(res, 'e2_results.json'))
