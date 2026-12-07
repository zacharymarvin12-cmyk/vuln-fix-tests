import sys, pytest; sys.path.insert(0, '/workspace/lab/c_vfc_tests_confirm')
from decide import decide, label_gate, corrected_D, GO_GUARDS
OK = {g: (0.05, 0.01) for g in GO_GUARDS}
c = lambda *a, **k: decide(*a, **k)['call']
# GO leg: best case, at line, near misses on point and CI-lo
def test_go_best(): assert c(0.12, 0.08, 0.16, OK, True) == 'GO'
def test_go_at_line(): assert c(0.03, 0.0001, 0.06, OK, True) == 'GO'
def test_go_near_miss_lo(): assert c(0.05, 0.0, 0.10, OK, True) == 'PIVOT'
def test_go_small_but_positive_is_go(): assert c(0.02, 0.005, 0.035, OK, True) == 'GO'
def test_go_hi_below_kill_line_is_still_go(): assert c(0.035, 0.031, 0.039, OK, True) == 'GO'
# guards: downgrade-only
def test_guard_point_near_miss():
    for g in GO_GUARDS:
        d = dict(OK); d[g] = (0.0149, 0.001); assert c(0.10, 0.05, 0.15, d, True) == 'PIVOT'
def test_guard_point_at_line():
    for g in GO_GUARDS:
        d = dict(OK); d[g] = (0.015, 0.001); assert c(0.10, 0.05, 0.15, d, True) == 'GO'
def test_guard_lo_near_miss():
    for g in GO_GUARDS:
        d = dict(OK); d[g] = (0.05, 0.0); assert c(0.10, 0.05, 0.15, d, True) == 'PIVOT'
def test_guard_missing(): d = dict(OK); d.pop(GO_GUARDS[0]); assert c(0.10, 0.05, 0.15, d, True) == 'PIVOT'
def test_guard_nan(): d = dict(OK); d[GO_GUARDS[2]] = (float('nan'), 0.1); assert c(0.10, 0.05, 0.15, d, True) == 'PIVOT'
def test_guards_never_rescue_kill():
    bad = {g: (-0.5, -0.9) for g in GO_GUARDS}
    assert c(0.0, -0.03, 0.03, OK, True) == 'KILL' and c(0.0, -0.03, 0.03, bad, True) == 'KILL'
# KILL leg
def test_kill_best(): assert c(0.0, -0.03, 0.03, None, True) == 'KILL'
def test_kill_wrong_sign(): assert c(-0.10, -0.15, -0.05, None, True) == 'KILL'
def test_kill_just_inside(): assert c(0.01, -0.02, 0.0499, None, True) == 'KILL'
def test_kill_near_miss_hi(): assert c(0.01, -0.02, 0.05, None, True) == 'PIVOT'
def test_kill_lo_boundary(): assert c(0.02, 0.0, 0.049, None, True) == 'KILL'
def test_wide_ci_is_pivot(): assert c(0.03, -0.01, 0.07, OK, True) == 'PIVOT'
def test_positive_with_failed_guard_is_pivot_not_kill():
    d = dict(OK); d[GO_GUARDS[0]] = (0.0, -0.02); assert c(0.02, 0.005, 0.035, d, True) == 'PIVOT'
# gate / missing
def test_gate_blocks():
    assert c(0.12, 0.08, 0.16, OK, False) == 'NOT_EVALUABLE' and c(0.0, -0.03, 0.03, None, None) == 'NOT_EVALUABLE'
def test_nan(): assert c(float('nan'), 0, 1, OK, True) == 'NOT_EVALUABLE'
def test_outside_ci():
    with pytest.raises(ValueError): decide(0.5, 0.0, 0.1, OK, True)
# label gate (first study's legs, n >= 54 per arm)
def test_lg_best(): assert label_gate(60, 60, 60, 60, 0, 25, 0, 25, 0, 35, 0, 35)['pass']
def test_lg_n_at_line(): assert label_gate(54, 54, 54, 54, 0, 25, 0, 25, 0, 29, 0, 29)['pass']
def test_lg_n_near_miss(): assert not label_gate(53, 53, 60, 60, 0, 25, 0, 25, 0, 28, 0, 35)['pass']
def test_lg_acc_at_line(): assert label_gate(54, 60, 54, 60, 3, 30, 3, 30, 3, 30, 3, 30)['pass']
def test_lg_acc_near_miss(): assert not label_gate(53, 60, 60, 60, 0, 30, 0, 30, 0, 30, 0, 30)['pass']
def test_lg_fn_gap_at_line(): assert label_gate(56, 60, 59, 60, 4, 20, 2, 20, 0, 40, 0, 40)['pass']        # 0.20-0.10
def test_lg_fn_gap_near_miss(): assert not label_gate(56, 60, 59, 60, 5, 20, 2, 20, 0, 40, 0, 40)['pass']  # 0.25-0.10
def test_lg_fp_gap_near_miss(): assert not label_gate(55, 60, 59, 60, 0, 20, 0, 20, 5, 40, 0, 40)['pass']  # 0.125
def test_corrected_D():
    assert abs(corrected_D(0.5, 0.3, 1, 1, 1, 1) - 0.2) < 1e-12
    assert abs(corrected_D(0.45, 0.27, 0.9, 1, 0.9, 1) - 0.2) < 1e-9
