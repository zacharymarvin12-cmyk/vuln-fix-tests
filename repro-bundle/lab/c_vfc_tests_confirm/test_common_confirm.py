"""Unit tests for the frozen v2 rule. The 'calibration' cases reproduce the CLASSES of rule misses named in the first study's
label-gate post-mortem (inline Rust #[cfg(test)] modules, *.unit.* names). The first study's labels.csv / labels_NOTES.md are
NOT on the box (see PREREG §9), so these are synthetic reconstructions of those classes, not the actual packets."""
import sys; sys.path.insert(0, '/workspace/lab/c_vfc_tests_confirm')
from common_confirm import is_test_path2, is_prod_path2, is_manifest_only2, rust_test_lines, rust_inline_touched, parse_u0
import common as C1

V1_POS = ['tests/test_x.py', 'src/foo/test/Bar.java', 'pkg/a_test.go', 'lib/x.spec.ts', 'spec/models/user_spec.rb',
          'src/__tests__/a.js', 'FooTest.java', 'conftest.py', 'x/testdata/in.json', 'core/FooTests.cs', 't/basic.t']
NEG = ['src/latest.py', 'contest/app.py', 'lib/attestation.go', 'src/protest.js', 'docs/testing-guide.md.bak', 'README.md',
       'Latest.java', 'src/Contest.php', 'x/convert_unit.py', 'lib/time_unit.go', 'api-spec.json', 'openapi_spec.yaml',
       'src/integration/slack.py', 'src/units/si.js', 'specs.rs', 'src/manifest.rs', 'src/lib.rs', 'pkg/attest/attest.go',
       'src/request.rs', 'src/Requests.java']
NEW_POS = ['src/a/b.unit.ts', 'src/a/b.unit.test.js', 'src/a/b.e2e.ts', 'app/x.test.vue', 'app/x.spec.svelte',
           'src/foo/tests.rs', 'src/x_tests.py', 'lib/test_helpers.go', 'src/Foo.Tests/Bar.cs', 'packages/core-tests/a.ts',
           'src/__mocks__/fs.js', 'src/__snapshots__/a.snap', 'test-utils/render.tsx', 'jest.config.js', 'vitest.config.mts',
           'phpunit.xml.dist', 'pytest.ini', 'src/UserSpec.groovy', 'web/fixtures/user.json', 'x/foo-test.js']

def test_v1_superset():
    for p in V1_POS: assert C1.is_test_path(p) and is_test_path2(p), p
def test_v2_new_positives():
    for p in NEW_POS: assert is_test_path2(p), p
def test_v2_negatives():
    for p in NEG: assert not is_test_path2(p), p
def test_prod_and_manifest():
    assert is_prod_path2('src/a.rs') and not is_prod_path2('src/a/b.unit.ts') and not is_prod_path2('Cargo.lock')
    assert is_manifest_only2(['Cargo.toml', 'Cargo.lock']) and not is_manifest_only2(['Cargo.toml', 'src/lib.rs'])

RS = '''use std::io;

pub fn parse(s: &str) -> u32 {
    let c = '{';
    let msg = "unbalanced } in string";
    s.len() as u32 // a } in a comment
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn parses() {
        assert_eq!(parse("ab"), 2);
    }
}

pub fn after() {}
'''
def test_rust_test_lines():
    L = rust_test_lines(RS)
    assert set(range(9, 18)) <= L                 # #[cfg(test)] .. closing brace of mod tests
    assert not (L & {1, 3, 4, 5, 6, 7, 19})       # production lines, char/string/comment braces ignored
def test_rust_lone_test_fn_and_tokio():
    src = 'fn a() {}\n#[tokio::test]\nasync fn t() {\n    a();\n}\nfn b() {}\n'
    assert rust_test_lines(src) == {2, 3, 4, 5}
def test_rust_cfg_test_use_line():
    src = '#[cfg(test)]\nuse foo::bar;\nfn prod() {\n}\n'
    assert rust_test_lines(src) == {1, 2}

# calibration class 1: a security fix that edits production code AND the inline test module of the same .rs file
def test_calib_inline_rust_edit_counts():
    new = RS.replace('assert_eq!(parse("ab"), 2);', 'assert_eq!(parse("ab"), 2);\n        assert_eq!(parse(""), 0);')
    diff = '@@ -6 +6 @@\n-    s.len() as u32 // a } in a comment\n+    s.chars().count() as u32\n@@ -15,0 +16 @@\n+        assert_eq!(parse(""), 0);\n'
    assert rust_inline_touched(RS, new, diff)
# calibration class 2: a new #[cfg(test)] module appended to a production file
def test_calib_new_test_module():
    diff = '@@ -19,0 +20,5 @@\n+#[cfg(test)]\n+mod tests {\n+    #[test]\n+    fn t() {}\n+}\n'
    assert rust_inline_touched(RS, RS + '#[cfg(test)]\nmod tests {\n    #[test]\n    fn t() {}\n}\n', diff)
# negative: production-only edit in a file that HAS a test module
def test_inline_prod_only_edit_is_zero():
    new = RS.replace('s.len() as u32 // a } in a comment', 's.chars().count() as u32')
    diff = '@@ -6 +6 @@\n-    s.len() as u32 // a } in a comment\n+    s.chars().count() as u32\n'
    assert not rust_inline_touched(RS, new, diff)
# deletion of a test fn counts (removed old lines inside a test item)
def test_inline_deletion_counts():
    diff = '@@ -13,4 +12,0 @@\n-    #[test]\n-    fn parses() {\n-        assert_eq!(parse("ab"), 2);\n-    }\n'
    assert rust_inline_touched(RS, RS, diff)
def test_parse_u0():
    rem, add, txt = parse_u0('@@ -3,2 +3 @@\n-a\n-b\n+c\n')
    assert rem == {3, 4} and add == {3} and txt == ['a', 'b', 'c']
