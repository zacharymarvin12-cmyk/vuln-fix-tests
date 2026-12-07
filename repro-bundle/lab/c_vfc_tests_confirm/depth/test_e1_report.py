import subprocess, tempfile, os
from e1_report import outcome_type, safe_line, headtree, report, s5_info
P = {'D': 0.05, 'lo': 0.01, 'hi': 0.09, 'p_sec': 0.55, 'p_ctl': 0.50, 'n_cases': 1000, 'n_repos': 300}
def test_kill_null():   assert outcome_type({'call': 'KILL'}, 0.03, -0.01, 0.07) == 'KILL-null'
def test_kill_null_lo0(): assert outcome_type({'call': 'KILL'}, 0.09, 0.0, 0.18) == 'KILL-null'
def test_kill_att():    assert outcome_type({'call': 'KILL'}, 0.05, 0.01, 0.09) == 'KILL-attenuated'
def test_go_passthru(): assert outcome_type({'call': 'GO'}, 0.12, 0.08, 0.16) == 'GO'
def test_lines_differ():
    a, n = safe_line('KILL-attenuated', P, 300), safe_line('KILL-null', P, 300)
    assert a != n and 'direction did' in a and 'did not replicate externally' in n and 'commit practice' in a
def test_pivot_line(): assert 'S5' in safe_line('PIVOT', {**P, 'D': 0.1}, 300, ['S5'])
def test_report_and_s5():
    res = {'primary_D_issue_linked': P, 'decision': {'call': 'KILL'},
           'guards': {'S1': {'D': .04, 'lo': .01, 'hi': .07, 'n_cases': 1000, 'n_repos': 300},
                      'S5': {'D': .06, 'lo': -.01, 'hi': .13, 'n_cases': 400, 'n_repos': 150}}}
    r = report(res, {'split': {}, 'ls_tree_failures': 0})
    assert r['outcome_type'] == 'KILL-attenuated' and r['E1c_S5']['n_cases'] == 400 and abs(r['E1c_S5']['SE'] - 0.0357) < 1e-4
    assert r['E1c_S5']['share_of_primary_cases'] == 0.4
def test_headtree_synthetic():
    d = tempfile.mkdtemp()
    for name, files in (('a__c', ['src/x.c', 'tests/t.c']), ('a__py', ['pkg/m.py']), ('a__go', ['m.go', 'm_test.go'])):
        w = f'{d}/w_{name}'; os.makedirs(w); subprocess.run(['git', 'init', '-q', w], check=True)
        for f in files: os.makedirs(os.path.dirname(f'{w}/{f}') or w, exist_ok=True); open(f'{w}/{f}', 'w').write('x\n')
        subprocess.run(['git', '-C', w, 'add', '.'], check=True)
        subprocess.run(['git', '-C', w, '-c', 'user.name=t', '-c', 'user.email=t@x', 'commit', '-qm', 'i'], check=True)
        subprocess.run(['git', 'clone', '-q', '--bare', w, f'{d}/{name}.git'], check=True)
    ht = headtree(d, ['a/c', 'a/py', 'a/go'], {'a/c': 'C', 'a/py': 'Python', 'a/go': 'Go'})
    assert ht['split']['C_Cpp'] == {'repos': 1, 'with_test_path': 1, 'share': 1.0}
    assert ht['split']['other'] == {'repos': 2, 'with_test_path': 1, 'share': 0.5}
