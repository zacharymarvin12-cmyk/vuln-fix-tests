import pytest
from e3_decide import e3_decide, share_wording
def test_go():              assert e3_decide(0.10, 0.07, 0.13, True, (0.08, 0.04))['call'] == 'GO'
def test_go_near_lo():      assert e3_decide(0.03, 0.0001, 0.06, True, (0.015, 0.001))['call'] == 'GO'
def test_kill_lo0():        assert e3_decide(0.03, 0.0, 0.06, True, (0.05, 0.02))['call'] == 'KILL'
def test_kill_neg():        assert e3_decide(-0.02, -0.05, 0.01, True, (0.05, 0.02))['call'] == 'KILL'
def test_guard_no_rescue(): assert e3_decide(0.02, -0.01, 0.05, True, (0.08, 0.04))['call'] == 'KILL'
def test_pivot_guard_pt():  assert e3_decide(0.10, 0.07, 0.13, True, (0.014, 0.001))['call'] == 'PIVOT'
def test_pivot_guard_lo():  assert e3_decide(0.10, 0.07, 0.13, True, (0.05, 0.0))['call'] == 'PIVOT'
def test_pivot_missing():   assert e3_decide(0.10, 0.07, 0.13, True, None)['call'] == 'PIVOT'
def test_pivot_nan_guard(): assert e3_decide(0.10, 0.07, 0.13, True, (float('nan'), 0.01))['call'] == 'PIVOT'
def test_ne_gate():         assert e3_decide(0.10, 0.07, 0.13, False, (0.08, 0.04))['call'] == 'NOT_EVALUABLE'
def test_ne_gate_none():    assert e3_decide(0.10, 0.07, 0.13, None, (0.08, 0.04))['call'] == 'NOT_EVALUABLE'
def test_ne_nan():          assert e3_decide(float('nan'), 0.07, 0.13, True, (0.08, 0.04))['call'] == 'NOT_EVALUABLE'
def test_bad_ci():
    with pytest.raises(ValueError): e3_decide(0.2, 0.0, 0.1, True, (0.08, 0.04))
def test_share_mainly():     assert share_wording(0.75, 0.50, 1.0).startswith('mainly new tests')
def test_share_not_mainly(): assert share_wording(0.25, 0.0, 0.499).startswith('not mainly new tests')
def test_share_unresolved(): assert share_wording(0.55, 0.30, 0.80).startswith('share unresolved')
def test_share_edge_hi():    assert share_wording(0.3, 0.1, 0.5).startswith('share unresolved')
def test_share_nan():        assert share_wording(float('nan'), 0.1, 0.5) == 'share not estimable'
