import math, pytest
from decide import decide, label_gate, corrected_G, GO_GUARDS
OK = {g: (0.08, 0.02) for g in GO_GUARDS}
c = lambda *a, **k: decide(*a, **k)['call']
# GO leg
def test_go_best_case(): assert c(0.30, 0.25, 0.35, OK, True) == 'GO'
def test_go_at_line(): assert c(0.10, 0.06, 0.14, OK, True) == 'GO'
def test_go_near_miss_point(): assert c(0.0999, 0.06, 0.14, OK, True) == 'PIVOT'
def test_go_near_miss_lo(): assert c(0.12, 0.0, 0.20, OK, True) == 'PIVOT'
def test_guard_point_near_miss():
    for g in GO_GUARDS:
        d = dict(OK); d[g] = (0.0499, 0.01); assert c(0.2, 0.1, 0.3, d, True) == 'PIVOT'
def test_guard_lo_near_miss():
    for g in GO_GUARDS:
        d = dict(OK); d[g] = (0.08, 0.0); assert c(0.2, 0.1, 0.3, d, True) == 'PIVOT'
def test_guard_missing(): d = dict(OK); d.pop(GO_GUARDS[0]); assert c(0.2, 0.1, 0.3, d, True) == 'PIVOT'
def test_guard_nan(): d = dict(OK); d[GO_GUARDS[1]] = (float('nan'), 0.1); assert c(0.2, 0.1, 0.3, d, True) == 'PIVOT'
# KILL leg
def test_kill_best_case(): assert c(0.0, -0.03, 0.03, None, True) == 'KILL'
def test_kill_negative_gap(): assert c(-0.2, -0.3, -0.1, None, True) == 'KILL'
def test_kill_near_miss(): assert c(0.05, 0.0, 0.10, None, True) == 'PIVOT'
def test_kill_just_inside(): assert c(0.05, 0.0, 0.0999, None, True) == 'KILL'
# gate
def test_gate_blocks_everything():
    assert c(0.30, 0.25, 0.35, OK, False) == 'NOT_EVALUABLE'; assert c(0.0, -0.03, 0.03, None, None) == 'NOT_EVALUABLE'
def test_nan(): assert c(float('nan'), 0, 1, OK, True) == 'NOT_EVALUABLE'
def test_outside_ci():
    with pytest.raises(ValueError): decide(0.5, 0.0, 0.1, OK, True)
def test_label_gate_best(): assert label_gate(50, 50, 50, 50, 0, 20, 0, 20, 0, 30, 0, 30)['pass']
def test_label_gate_at_line(): assert label_gate(45, 50, 45, 50, 2, 20, 2, 20, 0, 30, 0, 30)['pass']
def test_label_gate_near_miss_acc(): assert not label_gate(44, 50, 50, 50, 0, 20, 0, 20, 0, 30, 0, 30)['pass']
def test_label_gate_fn_gap_near_miss(): assert not label_gate(48, 50, 48, 50, 5, 20, 2, 20, 0, 30, 0, 30)['pass']   # 0.25-0.10=0.15
def test_label_gate_fn_gap_at_line(): assert label_gate(48, 50, 48, 50, 4, 20, 2, 20, 0, 30, 0, 30)['pass']          # 0.20-0.10=0.10
def test_label_gate_too_few(): assert not label_gate(44, 44, 50, 50, 0, 20, 0, 20, 0, 30, 0, 30)['pass']

# A1 fix 3: FP-gap leg
def test_label_gate_fp_gap_at_line(): assert label_gate(47, 50, 48, 50, 0, 20, 0, 20, 4, 30, 1, 30)['pass']      # 0.1333-0.0333=0.10
def test_label_gate_fp_gap_near_miss(): assert not label_gate(47, 49, 48, 49, 0, 20, 0, 20, 4, 29, 1, 29)['pass']  # 0.1379-0.0345=0.1034
def test_label_gate_fp_gap_over(): assert not label_gate(47, 50, 50, 50, 0, 20, 0, 20, 4, 30, 0, 30)['pass']      # 0.133 > 0.10
def test_label_gate_fp_missing(): assert not label_gate(50, 50, 50, 50, 0, 20, 0, 20)['pass']
def test_corrected_G_identity(): assert abs(corrected_G(0.3, 0.5, 1, 1, 1, 1) - 0.2) < 1e-12
def test_corrected_G_fn(): assert abs(corrected_G(0.27, 0.45, 0.9, 1, 0.9, 1) - 0.2) < 1e-9
def test_corrected_G_degenerate(): assert corrected_G(0.3, 0.5, 0.5, 0.5, 1, 1) != corrected_G(0.3, 0.5, 0.5, 0.5, 1, 1)
