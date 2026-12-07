import sys; sys.path.insert(0, '/workspace/lab/c_vfc_tests_confirm')
from a5 import RUST_TEST_RE, added_rs_test_lines, select_inline, clopper_pearson
def test_regex():
    for s in ['#[test]', '    #[test]', '#[cfg(test)]', '#[ cfg( test ) ]', '#[tokio::test]', '#[async_std::test]', '#[actix_rt::test]']:
        assert RUST_TEST_RE.search(s), s
    for s in ['#[cfg(feature = "test")]', '#[testing]', '#[cfg(not(test))]', 'fn test() {}', '#[derive(Test)]', '// test']:
        assert not RUST_TEST_RE.search(s), s
def test_added_lines_only():
    d = '@@ -1,0 +2,3 @@\n+#[cfg(test)]\n+mod tests {\n+    #[test]\n@@ -9 +11,0 @@\n-#[test]\n+++ b/x.rs\n'
    assert added_rs_test_lines(d) == 2
def test_select_deterministic_and_capped():
    commits = [(f'r{i % 7}', f'{i:040x}') for i in range(100)]
    hit = lambda r, h: int(h, 16) % 2 == 0
    c1, s1 = select_inline(commits, hit); c2, s2 = select_inline(list(reversed(commits)), hit)
    assert len(c1) == 50 and len(s1) == 30 and s1 == s2 and set(s1) <= set(c1)
    c3, s3 = select_inline(commits[:10], hit); assert s3 == c3 and len(s3) == 5
def test_clopper_pearson():
    p, lo, hi = clopper_pearson(10, 10); assert p == 1 and abs(lo - 0.6915) < 1e-3 and hi == 1
    p, lo, hi = clopper_pearson(5, 10); assert abs(lo - 0.1871) < 1e-3 and abs(hi - 0.8129) < 1e-3
