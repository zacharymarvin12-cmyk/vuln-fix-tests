"""GATE0 known-answer tests on synthetic data (no real repo, no study outcome)."""
import os, random, subprocess, sys, tempfile, math
import numpy as np
sys.path.insert(0, '/workspace/lab/c_vfc_tests_confirm')
from gate0 import (lbin, parse_numstat, size_matched_rows, primary_rows, fe_rows, fe_lpm, repo_avg, gate0_decide, boot_mean,
                   lines_changed)

def test_lbin_edges():
    assert [lbin(x) for x in (0, 1, 2, 3, 5, 6, 10, 11, 20, 21, 50, 51, 100, 101, 300, 301, 10**6)] == \
           [0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8]
def test_parse_numstat():
    t = '3\t1\tsrc/a.py\n10\t0\ttests/test_a.py\n-\t-\tsrc/logo.png\n2\t2\tREADME.md\n'
    prod = lambda p: not p.startswith('tests/') and not p.endswith('.md')
    assert parse_numstat(t, prod) == 4

def synth(effect_within_bin, size_confound, n_repos=60, n_cases=20, seed=1):
    """Cases and 5 controls each. Lines bin drawn per commit; security cases are bigger when size_confound.
    P(test) = 0.2 + 0.08*lbin (bigger diffs touch tests more) + effect_within_bin for cases."""
    rng = random.Random(seed); cases, ctrls, L = [], [], {}; n = 0
    for r in range(n_repos):
        base = rng.uniform(-0.1, 0.1)
        for i in range(n_cases):
            cid = f'r{r}#{i}'; n += 1; h = f'c{n}'
            b = rng.choice([5, 6, 7, 8]) if size_confound else rng.choice(range(1, 9)); L[h] = {1: 1, 2: 4, 3: 8, 4: 15, 5: 30, 6: 70, 7: 200, 8: 500}[b]
            p = min(1, max(0, 0.2 + base + 0.08 * b + effect_within_bin))
            cases.append({'case': cid, 'repo': f'r{r}', 'h': h, 'y': int(rng.random() < p), 'bin': 1})
            for j in range(5):
                n += 1; hc = f'k{n}'; bc = rng.choice(range(1, 9)); L[hc] = {1: 1, 2: 4, 3: 8, 4: 15, 5: 30, 6: 70, 7: 200, 8: 500}[bc]
                pc = min(1, max(0, 0.2 + base + 0.08 * bc))
                ctrls.append({'case': cid, 'repo': f'r{r}', 'h': hc, 'y': int(rng.random() < pc)})
    return cases, ctrls, L

def test_size_confound_is_killed():
    cases, ctrls, L = synth(0.0, True, seed=3)
    Dp = primary_rows(cases, ctrls)[:, 0].mean()
    S = size_matched_rows(cases, ctrls, L); Ds = S[:, 0].mean(); Dfe = fe_lpm(fe_rows(cases, ctrls, L))
    assert Dp > 0.12                       # naive gap from size alone (~0.8 bins x 0.08 ... large)
    assert abs(Ds) < 0.05 and abs(Dfe) < 0.04
    size = boot_mean(S); fe = {'D': Dfe, 'lo': Dfe - 0.03, 'hi': Dfe + 0.03}
    assert gate0_decide(Dp, size, fe)['call'] == 'KILL'

def test_true_effect_passes():
    cases, ctrls, L = synth(0.15, False, seed=4)
    Dp = primary_rows(cases, ctrls)[:, 0].mean(); S = size_matched_rows(cases, ctrls, L)
    Dfe = fe_lpm(fe_rows(cases, ctrls, L)); size = boot_mean(S)
    assert abs(Dp - 0.15) < 0.04 and abs(size['D'] - 0.15) < 0.05 and abs(Dfe - 0.15) < 0.04 and size['lo'] > 0
    assert gate0_decide(Dp, size, {'D': Dfe, 'lo': Dfe - 0.03, 'hi': Dfe + 0.03})['call'] == 'PASS'

def test_fe_lpm_exact():
    """Deterministic LPM: y = 0.1*sec + repo effect + L-bin effect + file-bin effect exactly -> b = 0.1."""
    rng = np.random.default_rng(0); n = 4000
    repo = rng.integers(0, 40, n); lb = rng.integers(0, 9, n); fb = rng.integers(1, 7, n); sec = rng.integers(0, 2, n)
    ra, la, fa = rng.normal(0, 0.1, 40), rng.normal(0, 0.05, 9), rng.normal(0, 0.05, 7)
    y = 0.1 * sec + ra[repo] + la[lb] + fa[fb]; w = rng.uniform(0.2, 1, n)
    X = np.column_stack([y, sec, repo, lb, fb, w]).astype(float)
    assert abs(fe_lpm(X) - 0.1) < 1e-6
def test_fe_lpm_repo_base_rate_confound():
    """Cases concentrated in high-base-rate repos, controls spread evenly (unmatched long data): raw gap > 0, FE b = 0."""
    rng = np.random.default_rng(1); rows = []
    for r in range(50):
        base = 0.1 + 0.6 * (r / 49); ncase = 40 if r >= 25 else 2
        for _ in range(ncase): rows.append((float(rng.random() < base), 1, r, 3, 1, 1.0))
        for _ in range(40): rows.append((float(rng.random() < base), 0, r, 3, 1, 1.0))
    X = np.array(rows); raw = X[X[:, 1] == 1, 0].mean() - X[X[:, 1] == 0, 0].mean()
    assert raw > 0.08 and abs(fe_lpm(X)) < 0.05
def test_repo_avg():
    R = np.array([[0.2, 0, 1, 0.8], [0.4, 0, 1, 0.6], [0.0, 1, 0, 0]]); assert abs(repo_avg(R) - 0.15) < 1e-12
def test_adjacent_keeps_more():
    cases, ctrls, L = synth(0.0, False, seed=5)
    assert len(size_matched_rows(cases, ctrls, L, adjacent=True)) >= len(size_matched_rows(cases, ctrls, L))

# decision legs: best case and near miss for each
OKL = {'D': 0.06, 'lo': 0.02, 'hi': 0.10}
def test_decide_best(): assert gate0_decide(0.08, OKL, OKL)['call'] == 'PASS'
def test_decide_shrink_at_line(): assert gate0_decide(0.12, OKL, OKL)['call'] == 'PASS'                  # 0.06 = 0.5 x 0.12
def test_decide_shrink_near_miss():
    assert gate0_decide(0.1201, OKL, OKL)['call'] == 'KILL'
    assert gate0_decide(0.08, {'D': 0.0399, 'lo': 0.01, 'hi': 0.07}, OKL)['call'] == 'KILL'
def test_decide_ci_lo_near_miss():
    assert gate0_decide(0.08, {'D': 0.06, 'lo': 0.0, 'hi': 0.12}, OKL)['call'] == 'KILL'
    assert gate0_decide(0.08, OKL, {'D': 0.06, 'lo': 0.0, 'hi': 0.12})['call'] == 'KILL'
    assert gate0_decide(0.08, {'D': 0.06, 'lo': 0.0001, 'hi': 0.12}, OKL)['call'] == 'PASS'
def test_decide_missing_leg_fails_closed(): assert gate0_decide(0.08, OKL, {'D': float('nan'), 'lo': 0, 'hi': 0})['call'] == 'KILL'
def test_decide_not_applicable():
    assert gate0_decide(0.0, OKL, OKL)['call'] == 'NOT_APPLICABLE' and gate0_decide(float('nan'), OKL, OKL)['call'] == 'NOT_APPLICABLE'

def test_lines_changed_local_repo():
    d = tempfile.mkdtemp(); g = lambda *a: subprocess.run(['git', '-C', d, *a], check=True, capture_output=True, text=True).stdout
    g('init', '-q'); g('config', 'user.email', 'a@b'); g('config', 'user.name', 'a')
    open(f'{d}/a.py', 'w').write('x=1\n'); os.makedirs(f'{d}/tests'); open(f'{d}/tests/test_a.py', 'w').write('t\n')
    g('add', '.'); g('commit', '-qm', 'root'); h0 = g('rev-parse', 'HEAD').strip()
    open(f'{d}/a.py', 'w').write('x=2\ny=3\n'); open(f'{d}/tests/test_a.py', 'w').write('t\nu\nv\n'); open(f'{d}/README.md', 'w').write('r\n')
    g('add', '.'); g('commit', '-qm', 'fix'); h1 = g('rev-parse', 'HEAD').strip()
    from common_confirm import is_prod_path2
    L = lines_changed(d, [h0, h1], is_prod_path2)
    assert L[h0] == 1 and L[h1] == 3           # root: +1 prod line; fix: a.py -1 +2 (tests and README excluded)
