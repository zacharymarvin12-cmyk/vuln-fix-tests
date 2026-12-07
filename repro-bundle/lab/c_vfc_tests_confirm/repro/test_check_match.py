"""Tests for repro/check_match.py parsing and matching (synthetic inputs; no project data needed except the module itself)."""
import importlib.util, os
from decimal import Decimal
spec = importlib.util.spec_from_file_location('cm', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_match.py'))
cm = importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)

def toks(line): return [t[0] for t in cm.tokens(line)]

def test_tokens_numbers_and_ci():
    assert toks('**D = 0.141 [0.113, 0.170]** (3,031 cases)') == ['0.141', '0.113', '0.170', '3,031']

def test_tokens_unicode_minus_and_fraction():
    assert toks('0.041 [−0.007, 0.096] and 45/6,676 (0.7%)') == ['0.041', '−0.007', '0.096', '45', '6,676', '0.7']

def test_tokens_skip_identifiers_times_hashes():
    assert toks('S1 E3 P007 v2 A5.sha256 at 8:32:29 PM, sha 3d3fd8c7…4cc0 and e482666a…8030') == []

def test_tokens_skip_section_and_list_numbers():
    assert toks('## 3. Label gate') == [] and toks('1. **Clone failures:** 1 of 451') == ['1', '451']

def test_tokens_no_backtrack_before_colon_or_decimal():
    assert toks('screen at keep 0.40: 0.0207') == ['0.40', '0.0207']

def test_less_than_token():
    t = cm.tokens('Holm p < 0.0001 here')[0]
    assert t[0] == '0.0001' and t[3] is True

def test_find_printed_precision():
    pool = [('a', 0.1125), ('b', 0.6269)]
    assert cm.find(pool, Decimal('0.113'), 3, False)[0] == 'a'          # half-up of 0.1125
    assert cm.find(pool, Decimal('63'), 0, False)[2] == '100x'           # percent
    assert cm.find(pool, Decimal('0.112'), 3, False)[0] == 'a'           # half-even of 0.1125 also accepted
    assert cm.find(pool, Decimal('0.114'), 3, False) is None

def test_find_zero_needs_exact_zero():
    assert cm.find([('x', 0.004)], Decimal('0'), 0, False) is None
    assert cm.find([('x', 0)], Decimal('0'), 0, False)[0] == 'x'

def test_find_integer_not_rounded_from_fraction():
    assert cm.find([('x', 0.638)], Decimal('1'), 0, False) is None

def test_find_signfree_points_and_lt():
    assert cm.find([('d', -0.0286)], Decimal('3'), 0, False)[2] == '-100x'
    assert cm.find([('p', 0.0)], Decimal('0.0001'), 4, True)[2] == '<'

def test_subtree_prefix_and_strings():
    cm.SRC['T'] = 'tst'
    D = {'tst': {'primary_D_issue_linked': {'D': 0.141, 'n': 3}, 'decision': {'reason': 'D=0.1410, CI-lo 0.1125>0'}}}
    assert {v for _, v in cm.subtree(D, 'T>primary')} == {0.141, 3}
    assert {v for _, v in cm.subtree(D, 'T>decision')} == {0.141, 0.1125, 0.0}

# ---- hash pin of /workspace/lab/_lib/stats.py (MANIFEST.sha256) ----
import hashlib, pytest

def test_manifest_pins_stats_py():
    lines = [l.split() for l in open(cm.MANIFEST) if l.strip() and not l.startswith('#')]
    assert any(os.path.basename(f) == 'stats.py' and '_lib' in f for _, f in lines)   # BUNDLE: relative pin ../../_lib/stats.py
    assert cm.verify_manifest() is True                                   # the real file still matches its pin

def test_manifest_mismatch_fails_loudly(tmp_path):
    f = tmp_path / 'stats.py'; f.write_text('x = 1\n')
    good = tmp_path / 'good.sha256'; good.write_text(f'{hashlib.sha256(b"x = 1\n").hexdigest()}  {f}\n')
    assert cm.verify_manifest(str(good)) is True
    f.write_text('x = 2\n')                                               # tamper
    with pytest.raises(SystemExit, match='MANIFEST HASH MISMATCH'): cm.verify_manifest(str(good))
    f.unlink()
    with pytest.raises(SystemExit, match='MISSING'): cm.verify_manifest(str(good))

def test_unscripted_status_counted():
    notes = [n for rules in cm.SPEC.values() for r in rules for n in r[3].values()]
    assert sum(bool(n) and n[0] == 'UNSCRIPTED' for n in notes) == 2
