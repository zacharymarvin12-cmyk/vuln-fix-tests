import e4
DAY = e4.DAY
def T(**kw):
    base = {'a': dict(np=1, t=1000 * DAY, ae='x', bot=False, test=False, files=['src/parser.py'])}
    base.update(kw); return base
def run(Tab, y=0):
    A = e4.index_by_author(Tab); ALL = sorted((c['t'], h) for h, c in Tab.items() if c['np'] <= 1 and not c['bot'] and c['test'])
    return e4.flags('a', y, Tab, A, ALL)
def test_followup_same_author_captured():
    f = run(T(b=dict(np=1, t=1002 * DAY, ae='x', bot=False, test=True, files=['tests/test_parser.py'])))
    assert f['w7'] == 1 and f['w3'] == 1 and f['w7_linked'] == 1 and f['cap_real'] == 1 and f['placebo'] == 0
def test_other_author_only_any_author():
    f = run(T(b=dict(np=1, t=1002 * DAY, ae='z', bot=False, test=True, files=['tests/test_parser.py'])))
    assert f['w7'] == 0 and f['w7_any_author'] == 1
def test_window_edges():
    f = run(T(b=dict(np=1, t=1007 * DAY, ae='x', bot=False, test=True, files=['tests/t_x.py'])))
    assert f['w7'] == 1 and f['w3'] == 0
    f = run(T(b=dict(np=1, t=1007 * DAY + 1, ae='x', bot=False, test=True, files=['tests/t_x.py'])))
    assert f['w7'] == 0 and f['w14'] == 1
def test_before_not_primary_but_s1u():
    f = run(T(b=dict(np=1, t=999 * DAY, ae='x', bot=False, test=True, files=['tests/t.py'])))
    assert f['w7'] == 0 and f['s1u'] == 1
def test_merge_and_bot_excluded():
    f = run(T(b=dict(np=2, t=1001 * DAY, ae='x', bot=False, test=True, files=['tests/t.py']),
              c=dict(np=1, t=1001 * DAY, ae='x', bot=True, test=True, files=['tests/t.py'])))
    assert f['w7'] == 0
def test_placebo_window():
    f = run(T(b=dict(np=1, t=965 * DAY, ae='x', bot=False, test=True, files=['tests/t.py'])))
    assert f['placebo'] == 1 and f['w7'] == 0
def test_y_carries():
    assert run(T(), y=1)['w7'] == 1 and run(T(), y=1)['placebo'] == 0
def test_unlinked():
    f = run(T(b=dict(np=1, t=1001 * DAY, ae='x', bot=False, test=True, files=['tests/test_other.py'])))
    assert f['w7'] == 1 and f['w7_linked'] == 0
def test_missing_anchor(): assert e4.flags('zz', 0, T(), {}, []) is None
def test_smoke(): assert e4.smoke() == {'GO': 'GO', 'KILL': 'KILL'}
def test_ybg_y1_is_one_regardless_of_placebo():
    f = run(T(b=dict(np=1, t=965 * DAY, ae='x', bot=False, test=True, files=['tests/t.py'])), y=1)
    assert f['placebo'] == 1 and f['ybg'] == 1 and f['ybg_multi'] == 1
    assert e4.ybg(1, 0, 1) == 1 and e4.ybg(1, 1, 0) == 1
def test_ybg_y0_formula():
    assert e4.ybg(0, 1, 0) == 1 and e4.ybg(0, 1, 1) == 0 and e4.ybg(0, 0, 1) == -1
def test_multi_placebo_windows():
    f = run(T(b=dict(np=1, t=935 * DAY, ae='x', bot=False, test=True, files=['tests/t.py']),
              c=dict(np=1, t=906 * DAY, ae='x', bot=False, test=True, files=['tests/u.py'])))
    assert (f['placebo'], f['placebo60'], f['placebo90']) == (0, 1, 1) and abs(f['ybg_multi'] - (-2 / 3)) < 1e-12
