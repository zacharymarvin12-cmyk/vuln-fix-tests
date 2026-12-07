"""Fixture tests for e3.py (classifier per language and class, diff parsing, git extraction, end-to-end GO/KILL/PIVOT)."""
import os, subprocess, tempfile, random, pytest
import numpy as np
import e3
from e3 import classify, is_test_code, parse_u0, parse_name_status, commit_files, score_core, joint_boot, rows

def F(status, path, added=(), removed=(), old=None): return {'status': status, 'path': path, 'old': old, 'added': list(added), 'removed': list(removed)}
def nt(files): return classify(files)['newtest']
def via(files): return classify(files)['via']

# ---- (a) new test file, per language ----
NEW_FILES = ['tests/test_parser.py', 'src/parser.test.ts', 'lib/__tests__/x.js', 'pkg/parser_test.go', 'tests/parse.rs',
             'src/test/java/a/ParserTest.java', 'src/test/kotlin/ParserTest.kt', 'spec/parser_spec.rb', 'tests/ParserTest.php',
             'Foo.Tests/ParserTests.cs', 'test/parser_test.cc', 'Tests/ParserTests.swift', 'test/parser_test.exs', 't/parser.t']
@pytest.mark.parametrize('p', NEW_FILES)
def test_a_new_test_file(p): assert is_test_code(p) and nt([F('A', p)]) == 1 and via([F('A', p)]) == 'a'

# ---- (b) new test function in an existing test file, per language ----
B_CASES = [
    ('tests/test_parser.py', ['def test_overflow_rejected():', '    assert parse(b) is None']),
    ('tests/test_parser.py', ['    async def test_async_case(self):']),
    ('src/parser.test.ts', ["it('rejects path traversal', () => {"]),
    ('src/parser.test.ts', ["test.each([[1, 2]])('adds %i', (a, b) => {"]),
    ('src/parser.spec.js', ['  test.only("x", () => {})']),
    ('pkg/parser_test.go', ['func TestOverflow(t *testing.T) {']),
    ('pkg/parser_test.go', ['func FuzzParse(f *testing.F) {']),
    ('tests/parse.rs', ['#[test]', 'fn rejects_overflow() {']),
    ('tests/parse.rs', ['#[tokio::test]', 'async fn t() {}']),
    ('src/test/java/a/ParserTest.java', ['    @Test', '    public void rejectsOverflow() {']),
    ('src/test/kotlin/ParserTest.kt', ['    @ParameterizedTest']),
    ('src/test/groovy/ParserSpec.groovy', ['    @Test void x() {}']),
    ('spec/parser_spec.rb', ["  it 'rejects overflow' do"]),
    ('test/parser_test.rb', ['  def test_overflow']),
    ('tests/ParserTest.php', ['    public function testOverflow(): void']),
    ('tests/ParserTest.php', ['    #[Test]']),
    ('Foo.Tests/ParserTests.cs', ['        [Fact]']),
    ('Foo.Tests/ParserTests.cs', ['        [TestMethod]']),
    ('test/parser_test.cc', ['TEST_F(ParserTest, RejectsOverflow) {']),
    ('test/parser_test.c', ['START_TEST(test_overflow)']),
    ('Tests/ParserTests.swift', ['    func testOverflow() throws {']),
    ('Tests/ParserTests.m', ['- (void)testOverflow {']),
    ('test/parser_test.exs', ['  test "rejects overflow" do']),
]
@pytest.mark.parametrize('p,added', B_CASES)
def test_b_new_function(p, added):
    f = [F('M', p, added=added)]; assert nt(f) == 1 and via(f) == 'b'

# ---- fixture / data-only edits ----
@pytest.mark.parametrize('p', ['tests/fixtures/payload.json', 'tests/fixtures/evil.py', 'test/__snapshots__/a.test.js.snap',
                               'pkg/testdata/case_test.go', 'src/test/resources/x.xml', 'tests/data/sample.py', 'tests/golden/out.c',
                               'tests/__mocks__/fs.js', 'tests/snapshots/x.rs', 'tests/payload.bin', 'tests/README.md'])
def test_fixture_only_added(p): assert nt([F('A', p, added=['def test_x():'])]) == 0

# ---- helper / assertion / config edits ----
def test_helper_edit_py(): assert nt([F('M', 'tests/helpers.py', added=['def make_client():', '    return C()'])]) == 0
def test_conftest_fixture(): assert nt([F('M', 'tests/conftest.py', added=['@pytest.fixture', 'def evil_payload():'])]) == 0
def test_assertion_edit(): assert nt([F('M', 'tests/test_a.py', added=['    assert r == 2'], removed=['    assert r == 1'])]) == 0
def test_js_describe_only(): assert nt([F('M', 'src/a.test.js', added=["describe('suite', () => {"])]) == 0
def test_jest_config_counts_by_spec(): assert nt([F('M', 'jest.config.js', added=["test('x', () => {})"])]) == 1   # is_test_path2 + .js = test-code file per E3_PLAN (known edge)
def test_jest_config_normal_edit(): assert nt([F('M', 'jest.config.js', added=['  testTimeout: 10000,'])]) == 0
def test_go_helper(): assert nt([F('M', 'pkg/util_test.go', added=['func helper(t *testing.T) {'])]) == 0
def test_perl_t_modified(): assert nt([F('M', 't/parser.t', added=['ok(parse("x"), "parses");'])]) == 0

# ---- inline Rust (c) ----
def test_c_inline_rust_add(): assert via([F('M', 'src/lib.rs', added=['    #[test]', '    fn rejects() {}'])]) == 'c'
def test_c_cfg_test_only(): assert nt([F('M', 'src/lib.rs', added=['#[cfg(test)]', 'mod tests {', '}'])]) == 0
def test_c_cfg_attr_not_test(): assert nt([F('M', 'src/lib.rs', added=['#[cfg_attr(test, derive(Debug))]'])]) == 0
def test_c_inline_moved(): assert nt([F('M', 'src/lib.rs', added=['    #[test]'], removed=['    #[test]'])]) == 0
def test_c_tests_dir_rs_is_b(): assert via([F('M', 'tests/it.rs', added=['#[test]'])]) == 'b'

# ---- renamed test file ----
def test_renamed_no_change(): assert nt([F('R', 'tests/test_new_name.py', old='tests/test_old.py')]) == 0
def test_renamed_with_new_test(): assert via([F('R', 'tests/test_new.py', old='tests/test_old.py', added=['def test_extra():'])]) == 'b'
def test_renamed_to_test_from_nontest(): assert nt([F('R', 'tests/test_x.py', old='x.py')]) == 0   # R is not A (rename detection on)

# ---- edge cases ----
def test_moved_within_file(): assert nt([F('M', 'tests/test_a.py', added=['def test_a():'], removed=['def test_a():'])]) == 0
def test_renamed_function(): assert nt([F('M', 'tests/test_a.py', added=['def test_b():'], removed=['def test_a():'])]) == 0
def test_deleted_test(): assert nt([F('D', 'tests/test_a.py', removed=['def test_a():'])]) == 0
def test_commented_out(): assert nt([F('M', 'tests/test_a.py', added=['# def test_later():'])]) == 0
def test_js_commented(): assert nt([F('M', 'a.test.js', added=["// it('x', () => {})"])]) == 0
def test_net_two_added_one_removed(): assert nt([F('M', 'tests/test_a.py', added=['def test_b():', 'def test_c():'], removed=['def test_a():'])]) == 1
def test_snap_excluded(): assert not is_test_code('src/__tests__/x.snap') and not is_test_code('tests/a.snap')
def test_contest_not_test(): assert not is_test_code('src/contest.py')
def test_noncode_ext(): assert not is_test_code('tests/case.json') and not is_test_code('tests/x.yaml')
def test_cap_20_files():
    files = [F('M', f'tests/test_{i:02d}.py') for i in range(20)] + [F('A', 'tests/test_99.py')]
    assert nt(files) == 0                                   # the 21st file (sorted) is not examined
    assert nt(files[:19] + [F('A', 'tests/test_00a.py')]) == 1
def test_prod_only_not_new(): assert nt([F('M', 'src/a.py', added=['def test_x():'])]) == 0
def test_empty(): assert classify([]) == {'newtest': 0, 'via': None, 'n_test_code': 0}

# ---- parsers ----
U0 = """diff --git a/tests/test_a.py b/tests/test_a.py
index 1..2 100644
--- a/tests/test_a.py
+++ b/tests/test_a.py
@@ -3,0 +4,2 @@ def x():
+def test_new():
+    assert 1
diff --git a/tests/old.py b/tests/new.py
similarity index 90%
rename from tests/old.py
rename to tests/new.py
@@ -1 +1 @@
-x = 1
+x = 2
"""
def test_parse_u0():
    p = parse_u0(U0); assert p['tests/test_a.py'] == (['def test_new():', '    assert 1'], []) and p['tests/new.py'] == (['x = 2'], ['x = 1'])
def test_parse_ns():
    assert parse_name_status('M\ta.py\nR087\told.py\tnew.py\nA\tb.py\n') == [('M', None, 'a.py'), ('R', 'old.py', 'new.py'), ('A', None, 'b.py')]

# ---- real git extraction on a synthetic repo ----
def _repo():
    d = tempfile.mkdtemp(); w = f'{d}/w'; subprocess.run(['git', 'init', '-q', w], check=True)
    def commit(files, msg, rm=()):
        for p in rm: subprocess.run(['git', '-C', w, 'rm', '-q', p], check=True)
        for p, t in files.items():
            os.makedirs(os.path.dirname(f'{w}/{p}'), exist_ok=True); open(f'{w}/{p}', 'w').write(t)
        subprocess.run(['git', '-C', w, 'add', '-A'], check=True)
        subprocess.run(['git', '-C', w, '-c', 'user.name=t', '-c', 'user.email=t@x', 'commit', '-qm', msg], check=True)
        return subprocess.run(['git', '-C', w, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    body = ''.join(f'def helper_{i}():\n    return {i}\n\n' for i in range(30))
    h = {'root': commit({'src/a.py': 'x=1\n', 'tests/test_a.py': 'def test_a():\n    assert 1\n' + body}, 'init')}
    h['newfn'] = commit({'tests/test_a.py': 'def test_a():\n    assert 1\n\ndef test_b():\n    assert 2\n' + body}, 'fn')
    h['newfile'] = commit({'tests/test_c.py': 'def test_c():\n    pass\n'}, 'file')
    h['fixture'] = commit({'tests/fixtures/p.json': '{}\n', 'tests/test_a.py': 'def test_a():\n    assert 3\n\ndef test_b():\n    assert 2\n' + body}, 'fx')
    h['rename'] = commit({'tests/test_renamed.py': 'def test_a():\n    assert 3\n\ndef test_b():\n    assert 2\n' + body}, 'mv', rm=['tests/test_a.py'])
    h['inline'] = commit({'src/lib.rs': 'pub fn f() {}\n#[cfg(test)]\nmod tests {\n    #[test]\n    fn t() {}\n}\n'}, 'rs')
    return w, h
def test_git_extraction():
    w, h = _repo(); c = lambda k: classify(commit_files(w, h[k]))
    assert c('root')['via'] == 'a' and c('newfn')['via'] == 'b' and c('newfile')['via'] == 'a'
    assert c('fixture')['newtest'] == 0 and c('rename')['newtest'] == 0 and c('inline')['via'] == 'c'
    st = {f['path']: f['status'] for f in commit_files(w, h['rename'])}; assert st == {'tests/test_renamed.py': 'R'}

# ---- synthetic end-to-end ----
def synth(mode, n_repos=40, per=8, seed=1):
    """mode go: sec NEWTEST 0.6 vs ctl 0.2 with unrelated L-bins; kill: equal 0.3; pivot: NEWTEST tied to L-bin (FE absorbs it)."""
    rng = random.Random(seed); cases, ctrls, cls, L = [], [], {}, {}
    for r in range(n_repos):
        for i in range(per):
            cid = f'r{r}#{i}'; ks = f'k{r}_{i}'
            def mk(h, sec):
                if mode == 'go': n = int(rng.random() < (0.6 if sec else 0.2)); L[h] = rng.randint(1, 400)
                elif mode == 'kill': n = int(rng.random() < 0.3); L[h] = rng.randint(1, 400)
                else:
                    big = sec or rng.random() < 0.5; L[h] = 250 if big else 1; n = int(big)
                y = 1 if n else int(rng.random() < 0.3)
                if y: cls[h] = {'newtest': n, 'via': 'a' if n else None}
                return y
            cases.append({'case': cid, 'repo': f'r{r}', 'h': ks, 'y': mk(ks, True), 'bin': 1, 'n_ctrl_issue': 3})
            for j in range(3):
                hc = f'c{r}_{i}_{j}'; ctrls.append({'case': cid, 'repo': f'r{r}', 'h': hc, 'y': mk(hc, False)})
    key = {f'P{i:03d}': {'arm': 'sec' if i < 50 else 'ctl', 'classifier_newtest': i % 2} for i in range(100)}
    labels = {p: v['classifier_newtest'] for p, v in key.items()}
    return {'cases': cases, 'controls_issue': ctrls}, cls, L, key, labels
@pytest.mark.parametrize('mode,want', [('go', 'GO'), ('kill', 'KILL'), ('pivot', 'PIVOT')])
def test_end_to_end(mode, want):
    M, cls, L, key, labels = synth(mode); r = score_core(M, cls, L, key, labels)
    assert r['label_gate']['pass'] and r['decision']['call'] == want, r['decision']
    assert abs(r['joint']['D_new']['D'] + r['joint']['D_other']['D'] - r['joint']['D']['D']) < 2e-4
def test_end_to_end_gate_fail():
    M, cls, L, key, labels = synth('go'); labels = {p: 1 - v for p, v in labels.items()}
    assert score_core(M, cls, L, key, labels)['decision']['call'] == 'NOT_EVALUABLE'
def test_joint_boot_matches_stats():
    import stats
    M, cls, L, key, labels = synth('go'); R = rows(M, cls); J = joint_boot(R)
    e, lo, hi = stats.bootstrap_ci(lambda X: float(X[:, 0].mean()), R, clusters=R[:, 2], B=2000, seed=20261119)
    assert (J['D_new']['lo'], J['D_new']['hi']) == (round(float(lo), 4), round(float(hi), 4))
def test_gate_refuses(tmp_path):
    with pytest.raises(SystemExit): e3.gate(str(tmp_path))
