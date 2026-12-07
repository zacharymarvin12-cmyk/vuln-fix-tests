import pytest
from e4_decide import e4_decide, gate0_decide, GUARDS
G = {g: (0.05, 0.02) for g in GUARDS}
def test_go(): assert e4_decide(0.10, 0.07, 0.13, True, G)['call'] == 'GO'
def test_kill(): assert e4_decide(0.02, -0.01, 0.05, True, G)['call'] == 'KILL'
def test_kill_at_zero(): assert e4_decide(0.03, 0.0, 0.06, True, G)['call'] == 'KILL'
def test_pivot_guard_point(): assert e4_decide(0.1, 0.07, 0.13, True, {**G, 'S1_union_3day_before': (0.01, 0.001)})['call'] == 'PIVOT'
def test_pivot_guard_lo(): assert e4_decide(0.1, 0.07, 0.13, True, {**G, 'BG_author_background_adjusted': (0.05, 0.0)})['call'] == 'PIVOT'
def test_pivot_guard_missing(): assert e4_decide(0.1, 0.07, 0.13, True, {k: v for k, v in G.items() if k != 'S4_repo_equal_weight'})['call'] == 'PIVOT'
def test_not_evaluable_gate(): assert e4_decide(0.1, 0.07, 0.13, False, G)['call'] == 'NOT_EVALUABLE'
def test_not_evaluable_nan(): assert e4_decide(float('nan'), 0.07, 0.13, True, G)['call'] == 'NOT_EVALUABLE'
def test_attenuated_flag_uses_D_bg():
    assert e4_decide(0.10, 0.07, 0.13, True, G, D_bg=0.05)['attenuated'] is True
    assert e4_decide(0.05, 0.02, 0.08, True, G, D_bg=0.0705)['attenuated'] is False
    assert e4_decide(0.05, 0.02, 0.08, True, G)['attenuated'] is None
def test_dilution_constant():
    from e4_decide import DILUTION_EXPECTED
    assert abs(DILUTION_EXPECTED - 0.141 * (1 - 0.41199580932425356)) < 1e-12 and abs(DILUTION_EXPECTED - 0.0829) < 1e-4
def test_kill_beats_guards(): assert e4_decide(0.01, -0.02, 0.04, True, {})['call'] == 'KILL'
def test_ci_order():
    with pytest.raises(ValueError): e4_decide(0.2, 0.07, 0.13, True, G)
def test_gate0():
    assert gate0_decide(0.99, 0.01)['pass'] is True
    assert gate0_decide(0.97, 0.01)['pass'] is False
    assert gate0_decide(0.99, 0.0)['pass'] is False
    assert gate0_decide(None, 0.1)['pass'] is False
