"""c_vfc_tests_confirm shared, frozen code. Reuses c_vfc_tests/common.py (message rules, size bins, manifests, OSV parsing)
unchanged and adds the inline-test-aware rule v2. No commit contents are read here; the inline rule is a pure function of text."""
import re, sys, os
sys.path.append('/workspace/lab/c_vfc_tests'); sys.path.append('/workspace/lab/_lib')   # appended: this dir's decide.py must win
import common as C1                    # first study, frozen (hash recorded in PREREG.sha256 as ../c_vfc_tests/common.py)
import stats                            # noqa: F401  (_lib)
from common import (is_dep_manifest_path, is_manifest_only as _mo_v1, FIX_MSG, SEC_MSG, BOT, ISSUE_REF, size_bin,  # noqa: F401
                    osv_fix_commits, DOC_EXT)
HERE = '/workspace/lab/c_vfc_tests_confirm'
FIRST = '/workspace/lab/c_vfc_tests'
SEED = 20261119
N_REPOS = 450; CAP_SEC = 30; N_CTRL = 5; WINDOW_DAYS = 180; MIN_FIXES = 5
FIRST_STUDY_EXCLUDE_POSITIONS = 300    # positions 0..299 of the first study's order (it consumed 0..199+f, f = clone failures)
SHALLOW_SINCE = '2016-01-01'; MIN_CASE_TIME = 1467331200
CLONE_TIMEOUT_S = 1200; CLONE_MAX_BYTES = 4 * 1024 ** 3
MAX_RS_FILES = 20                       # inline check reads at most 20 changed .rs files per commit (sorted path order)
LOCK = '/workspace/lab/cpu.lock'

# ---- path rule v2 (frozen). v1 rule from the first study, plus the extensions below. ----
TEST_DIRS2 = C1.TEST_DIRS | {'__mocks__', '__snapshots__', '__fixtures__', 'fixtures', 'testutil', 'testutils', 'test-utils',
                             'test_utils', 'testhelpers', 'test-helpers', 'test_helpers', 'e2e-tests', 'e2e_tests',
                             'unit-tests', 'unit_tests', 'functional-tests', 'functional_tests', 'playwright'}
TEST_DIR_SUFFIX = re.compile(r'(?i)^.+([._-])(tests?|unittests?|integrationtests?)$')   # Foo.Tests, foo-tests, foo_test
TEST_FILE2 = re.compile(
    r'(?i:^.+\.(test|spec|unit|e2e|integration|itest)\.[a-z0-9]+$)'      # x.test.vue, x.unit.ts, x.e2e.ts, x.unit.test.js
    r'|(?i:^.+[_-](test|tests)\.[a-z0-9]+$)'                                 # x_tests.py, x-test.js, a_test.go
    r'|(?i:^tests?_.*\.[a-z0-9]+$)'                                           # test_x.py, tests_x.py, test_x.c
    r'|(?i:^tests?\.(py|rs|go|js|ts|rb|php)$)'                                # tests.rs (Rust test module file), test.js
    r'|(^.+(Test|Tests|TestCase|Spec|IT)\.(java|kt|kts|scala|groovy|cs|php|swift|m|mm|fs|vb)$)'   # case-sensitive
    r'|(^.+\.snap$)|(^.*\.t$)'
    r'|(?i:^(jest|vitest|karma|playwright|cypress|mocha|ava|wdio)\.conf(ig)?\.[a-z0-9.]+$)|(^\.mocharc(\.[a-z]+)?$)'
    r'|(^phpunit\.xml(\.dist)?$)|(^pytest\.ini$)|(^conftest\.py$)')
# v2 must not mark these as tests (regression list in test_common_confirm.py)
def is_test_path2(p):
    parts = p.replace('\\', '/').split('/'); name = parts[-1]
    if C1.is_test_path(p): return True
    for s in parts[:-1]:
        if s.lower() in TEST_DIRS2 or TEST_DIR_SUFFIX.match(s): return True
    if name.lower() in ('contest.py', 'latest.py', 'attest.py', 'protest.js'): return False
    return bool(TEST_FILE2.match(name))

def is_prod_path2(p):
    return not is_test_path2(p) and not DOC_EXT.search(p) and not is_dep_manifest_path(p)

def is_manifest_only2(files):
    return (not any(is_prod_path2(f) for f in files)) and any(is_dep_manifest_path(f) and not is_test_path2(f) for f in files)

# ---- Rust inline-test rule (frozen) ----
_ATTR_TEST = re.compile(r'#\[\s*(cfg\s*\(\s*(all\s*\(\s*)?test\b[^\]]*\)|test\b|[A-Za-z_][\w:]*::test\b[^\]]*|rstest\b[^\]]*|quickcheck\b|proptest\b)\s*\]')
_MOD_TESTS = re.compile(r'^\s*(pub(\([^)]*\))?\s+)?mod\s+tests?\s*\{')
def _strip(line, state):
    """Remove string literals and comments for brace counting. state: {'block': depth of /* */}."""
    out, i, n = [], 0, len(line)
    while i < n:
        if state['block']:
            j = line.find('*/', i)
            if j < 0: return ''.join(out)
            state['block'] -= 1; i = j + 2; continue
        ch = line[i]
        if line.startswith('//', i): break
        if line.startswith('/*', i): state['block'] += 1; i += 2; continue
        if ch == '"':
            i += 1
            while i < n and line[i] != '"': i += 2 if line[i] == '\\' else 1
            i += 1; continue
        if ch == "'" and i + 2 < n and line[i + 2] == "'": i += 3; continue                      # char literal like '{'
        if ch == "'" and i + 3 < n and line[i + 1] == '\\' and "'" in line[i + 3:i + 13]:
            i = line.index("'", i + 3) + 1; continue                                            # escaped: '\n', '\u{7f}'
        out.append(ch); i += 1
    return ''.join(out)

def rust_test_lines(src):
    """1-based line numbers inside Rust test items: an item annotated #[cfg(test)] / #[test] / #[tokio::test] etc.
    (attribute line through the item's closing brace), and any `mod tests {` / `mod test {` block. Pure; brace-matched."""
    lines = src.split('\n'); res = set(); state = {'block': 0}; clean = [_strip(l, state) for l in lines]
    i = 0
    while i < len(lines):
        start = None
        if _ATTR_TEST.search(lines[i]) and not lines[i].lstrip().startswith('//'): start = i
        elif _MOD_TESTS.match(clean[i]): start = i
        if start is None: i += 1; continue
        depth, opened, j = 0, False, start
        while j < len(lines):
            for ch in clean[j]:
                if ch == '{': depth += 1; opened = True
                elif ch == '}': depth -= 1
                elif ch == ';' and not opened and j > start: pass
            if opened and depth <= 0: break
            if not opened and j > start and clean[j].rstrip().endswith(';'): break   # e.g. #[cfg(test)] use foo;
            j += 1
        res.update(range(start + 1, min(j, len(lines) - 1) + 2)); i = j + 1
    return res

_HUNK = re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@')
def parse_u0(diff_text):
    """(removed old line numbers, added new line numbers, changed line texts) from a `git diff -U0` of ONE file."""
    rem, add, txt = set(), set(), []
    o = nw = 0
    for l in diff_text.split('\n'):
        m = _HUNK.match(l)
        if m: o, nw = int(m.group(1)), int(m.group(3)); continue
        if l.startswith('---') or l.startswith('+++'): continue
        if l.startswith('-'): rem.add(o); o += 1; txt.append(l[1:])
        elif l.startswith('+'): add.add(nw); nw += 1; txt.append(l[1:])
    return rem, add, txt

def rust_inline_touched(old_src, new_src, diff_u0):
    """True iff the change edits Rust test code inside a production .rs file: a removed line inside a test item of the
    old file, an added line inside a test item of the new file, or a changed line that itself is a test attribute."""
    rem, add, txt = parse_u0(diff_u0)
    if any(_ATTR_TEST.search(t) or _MOD_TESTS.match(t) for t in txt): return True
    return bool(rem & rust_test_lines(old_src or '')) or bool(add & rust_test_lines(new_src or ''))
