import math, pytest
from decide_depth import e1_decide, e2_decide, e3_decide, e3_gate, cochran_q, holm, _chi2_sf
G = {'S1': (0.08, 0.03), 'S3': (0.12, 0.08), 'S4': (0.10, 0.05), 'S5': (0.11, 0.04)}
# ---- E1 ----
def test_e1_go():            assert e1_decide(0.12, 0.08, 0.16, 1000, 300, G)['call'] == 'GO'
def test_e1_go_at_line():    assert e1_decide(0.0705, 0.03, 0.11, 1000, 300, G)['call'] == 'GO'
def test_e1_kill_null():     assert e1_decide(0.05, -0.01, 0.11, 1000, 300, G)['call'] == 'KILL'
def test_e1_kill_lo_zero():  assert e1_decide(0.09, 0.0, 0.18, 1000, 300, G)['call'] == 'KILL'
def test_e1_kill_attenuated(): r = e1_decide(0.070, 0.04, 0.10, 1000, 300, G); assert r['call'] == 'KILL' and 'attenuated' in r['reason']
def test_e1_pivot_guard():   assert e1_decide(0.12, 0.08, 0.16, 1000, 300, {**G, 'S1': (0.01, 0.002)})['call'] == 'PIVOT'
def test_e1_pivot_guard_lo(): assert e1_decide(0.12, 0.08, 0.16, 1000, 300, {**G, 'S3': (0.05, -0.001)})['call'] == 'PIVOT'
def test_e1_pivot_s5():     assert e1_decide(0.12, 0.08, 0.16, 1000, 300, {**G, 'S5': (0.06, -0.01)})['call'] == 'PIVOT'
def test_e1_pivot_missing(): assert e1_decide(0.12, 0.08, 0.16, 1000, 300, {'S1': G['S1']})['call'] == 'PIVOT'
def test_e1_guard_never_rescues(): assert e1_decide(0.05, 0.01, 0.09, 1000, 300, G)['call'] == 'KILL'
def test_e1_ne_small():      assert e1_decide(0.12, 0.08, 0.16, 299, 300, G)['call'] == 'NOT_EVALUABLE'
def test_e1_ne_repos():      assert e1_decide(0.12, 0.08, 0.16, 1000, 59, G)['call'] == 'NOT_EVALUABLE'
def test_e1_ne_nan():        assert e1_decide(float('nan'), 0.0, 0.1, 1000, 300, G)['call'] == 'NOT_EVALUABLE'
def test_e1_bad_ci():
    with pytest.raises(ValueError): e1_decide(0.2, 0.0, 0.1, 1000, 300, G)
# ---- E2 ----
def cells(ds, se=0.03, n=(300, 50)): return {f'e{i}': (d, d - 1.96 * se, d + 1.96 * se, *n) for i, d in enumerate(ds)}
def loo_ok(c): return {e: (0.14, 0.11, 0.17) for e in c}
def test_e2_go():
    c = cells([0.15, 0.12, 0.14, 0.10, 0.02]); r = e2_decide(c, loo_ok(c)); assert r['call'] == 'GO', r
def test_e2_pivot_partial():
    c = cells([0.15, 0.03, 0.02, 0.01, 0.04]); r = e2_decide(c, loo_ok(c)); assert r['call'] == 'PIVOT', r
def test_e2_pivot_one_negative_point():
    c = cells([0.15, 0.12, 0.14, 0.10, -0.01]); assert e2_decide(c, loo_ok(c))['call'] == 'PIVOT'
def test_e2_kill_loo():
    c = cells([0.30, 0.02, 0.01, 0.03, 0.02]); L = loo_ok(c); L['e0'] = (0.05, 0.01, 0.09); r = e2_decide(c, L)
    assert r['call'] == 'KILL' and 'e0' in r['reason']
def test_e2_kill_loo_ci():
    c = cells([0.15] * 5); L = loo_ok(c); L['e3'] = (0.08, -0.002, 0.16); assert e2_decide(c, L)['call'] == 'KILL'
def test_e2_kill_reversed():
    c = cells([0.30, 0.30, -0.15, -0.15, 0.30]); assert e2_decide(c, loo_ok(c))['call'] == 'KILL'
def test_e2_ne_cells():
    c = cells([0.15] * 3) | {'small': (0.1, 0.0, 0.2, 149, 50), 'few': (0.1, 0.0, 0.2, 300, 24)}
    assert e2_decide(c, loo_ok(c))['call'] == 'NOT_EVALUABLE'
def test_e2_ne_loo_missing():
    c = cells([0.15] * 5); L = loo_ok(c); del L['e2']; assert e2_decide(c, L)['call'] == 'NOT_EVALUABLE'
def test_e2_q_flag():
    c = cells([0.30, 0.25, 0.02, 0.01, 0.12]); r = e2_decide(c, loo_ok(c)); assert r['heterogeneous'] is True
def test_q_homogeneous():
    Q, k, p = cochran_q({'a': (0.1, 0.05, 0.15), 'b': (0.1, 0.05, 0.15)}); assert Q == 0 and p == 1.0
def test_chi2_sf_known():
    assert abs(_chi2_sf(3.841459, 1) - 0.05) < 1e-4 and abs(_chi2_sf(11.0705, 5) - 0.05) < 1e-4 and abs(_chi2_sf(2.0, 4) - 0.7358) < 1e-3
def test_holm():
    h = holm({'a': 0.01, 'b': 0.04, 'c': 0.03}); assert h == pytest.approx({'a': 0.03, 'c': 0.06, 'b': 0.06})
# ---- E3 ----
def test_e3_go():          assert e3_decide(0.10, 0.07, 0.13, 0.72, True, (0.08, 0.04))['call'] == 'GO'
def test_e3_go_at_line():  assert e3_decide(0.07, 0.04, 0.10, 0.50, True, (0.05, 0.02))['call'] == 'GO'
def test_e3_pivot_guard(): assert e3_decide(0.10, 0.07, 0.13, 0.72, True, (0.01, 0.001))['call'] == 'PIVOT'
def test_e3_pivot_guard_lo(): assert e3_decide(0.10, 0.07, 0.13, 0.72, True, (0.05, 0.0))['call'] == 'PIVOT'
def test_e3_pivot_guard_missing(): assert e3_decide(0.10, 0.07, 0.13, 0.72, True, None)['call'] == 'PIVOT'
def test_e3_kill_dnew():   assert e3_decide(0.02, -0.01, 0.05, 0.15, True, (0.02, 0.01))['call'] == 'KILL'
def test_e3_kill_share():  r = e3_decide(0.06, 0.03, 0.09, 0.499, True, (0.05, 0.02)); assert r['call'] == 'KILL' and 'share' in r['reason']
def test_e3_guard_never_rescues(): assert e3_decide(0.06, 0.03, 0.09, 0.40, True, (0.08, 0.04))['call'] == 'KILL'
def test_e3_ne_gate():     assert e3_decide(0.10, 0.07, 0.13, 0.72, False, (0.08, 0.04))['call'] == 'NOT_EVALUABLE'
def test_e3_ne_nan():      assert e3_decide(0.10, 0.07, 0.13, float('nan'), True, (0.08, 0.04))['call'] == 'NOT_EVALUABLE'
def test_e3_gate_pass(): assert e3_gate(46, 50, 45, 50, 2, 30, 3, 25, 2, 20, 2, 25)['pass']
def test_e3_gate_fail_acc(): assert not e3_gate(42, 50, 48, 50, 2, 30, 1, 25, 6, 20, 1, 25)['pass']
def test_e3_gate_fail_gap(): assert not e3_gate(44, 50, 46, 50, 6, 30, 0, 25, 0, 20, 4, 25)['pass']
def test_e3_gate_fail_n(): assert not e3_gate(44, 44, 50, 50, 0, 30, 0, 25, 0, 14, 0, 25)['pass']
