"""Stage paper: run paper/check_numbers.py UNCHANGED in logic, but with its result-JSON paths pointed at repro/out/ (the
reproduced values) and its report written to repro/out/paper_NUMBER_CHECK.md instead of paper/NUMBER_CHECK.md. Implemented by
reading the frozen source and substituting path expressions in memory; paper/ is not written."""
import os, sys, json, re, io, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
SUBS = [('ROOT / "out" / "results.json"', 'REPRO_OUT / "results.json"'), ('ROOT / "out" / "a5_results.json"', 'REPRO_OUT / "a5_results.json"'),
        ('ROOT / "out" / "gate0_results.json"', 'REPRO_OUT / "gate0_results.json"'),
        ('DEPTH / "out" / "e1_results.json"', 'REPRO_OUT / "e1_results.json"'), ('DEPTH / "out" / "e1_report.json"', 'REPRO_OUT / "e1_report.json"'),
        ('DEPTH / "out" / "e2_results.json"', 'REPRO_OUT / "e2_results.json"'), ('DEPTH / "out" / "e3_results.json"', 'REPRO_OUT / "e3_results.json"'),
        ('DEPTH / "out" / "e3_disclosures.json"', 'REPRO_OUT / "e3_disclosures.json"'),
        ('DEPTH / "E4_followup_window" / "out" / "e4_results.json"', 'REPRO_OUT / "e4_results.json"'),   # BUNDLE: E4 now regenerated (e4_score)
        ('DEPTH / "E4_followup_window" / "out" / "posthoc_s3_conf_top5.json"', 'REPRO_OUT / "posthoc_s3_conf_top5.json"'),
        ('OUT = ROOT / "paper" / "NUMBER_CHECK.md"', 'OUT = REPRO_OUT / "paper_NUMBER_CHECK.md"')]
with Timer('paper_check'):
    src = open(f'{PROJ}/paper/check_numbers.py').read().replace('/workspace/lab', LAB); n = {}   # BUNDLE: relocate in memory
    for a, b in SUBS: n[a] = src.count(a); src = src.replace(a, b)
    assert all(n.values()), f'substitution not found: {[a for a, c in n.items() if not c]}'
    src = src.replace('PAPER = ROOT / "paper" / "PAPER.md"', 'PAPER = ROOT / "paper" / "PAPER.md"\nfrom pathlib import Path as _P\nREPRO_OUT = _P("' + OUT + '")', 1)
    assert 'REPRO_OUT = ' in src.split('results = ')[0], 'REPRO_OUT must be defined before use'
    buf = io.StringIO(); rc = 0; err = ''
    try:
        with contextlib.redirect_stdout(buf): exec(compile(src, 'check_numbers(repro)', 'exec'), {'__name__': '__main__'})
    except AssertionError as e: rc = 1; err = f'AssertionError {e}'
    except SystemExit as e: rc = int(e.code or 0)
    out = buf.getvalue(); m = re.search(r'claim MATCH=(\d+) MISMATCH=(\d+) other=(\d+)', out); t = re.search(r'tokens=(\d+) unresolved=(\d+)', out)
    res = {'rc': rc, 'error': err, 'summary': f'{m.group(1)} MATCH / {m.group(2)} MISMATCH / {m.group(3)} other claims' if m else None,
           'tokens': int(t.group(1)) if t else None, 'unresolved_tokens': int(t.group(2)) if t else None, 'stdout_tail': out[-1500:]}
    print(json.dumps({k: v for k, v in res.items() if k != 'stdout_tail'})); dump(res, 'paper_check.json')
