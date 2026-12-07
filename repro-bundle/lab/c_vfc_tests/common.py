"""c_vfc_tests shared, frozen code: test-path rule, message rules, size bins, OSV parsing. No commit contents here."""
import re, glob, json, zipfile, collections, sys
sys.path.insert(0, '/workspace/lab/_lib'); import stats  # noqa: E402,F401
HERE = '/workspace/lab/c_vfc_tests'
SEED = 20261118
N_REPOS = 200; CAP_SEC = 30; N_CTRL = 5; WINDOW_DAYS = 180; MIN_FIXES = 5
SHALLOW_SINCE = '2016-01-01'; MIN_CASE_TIME = 1467331200          # 2016-07-01 UTC: cases need a full ±180-day window
CLONE_TIMEOUT_S = 1200; CLONE_MAX_BYTES = 4 * 1024 ** 3

# ---- test-path rule (frozen). A file is a test file if ANY directory segment or the file name matches. ----
TEST_DIRS = {'test', 'tests', 'testing', '__tests__', 'spec', 'specs', 'testdata', 'test-data', 'test_data',
             'unittest', 'unittests', 'integration-tests', 'integration_tests', 'e2e', 'cypress', 'jest'}
TEST_FILE = re.compile(r'(^test_.*\.py$)|(^.*_test\.(py|go|rb|c|cc|cpp|rs|exs?|dart)$)|(^tests?\.py$)|(^conftest\.py$)'
                       r'|(^.*Tests?\.(java|kt|scala|groovy|cs|php|swift|m)$)|(^.*TestCase\.(java|php)$)|(^.*IT\.java$)'
                       r'|(^.*\.(test|spec)\.(js|jsx|ts|tsx|mjs|cjs)$)|(^.*_spec\.rb$)|(^.*\.t$)|(^test-.*\.(js|ts|sh)$)')
def is_test_path(p):
    parts = p.replace('\\', '/').split('/'); name = parts[-1]
    if any(s.lower() in TEST_DIRS for s in parts[:-1]): return True
    return bool(TEST_FILE.match(name))

DOC_EXT = re.compile(r'\.(md|rst|txt|adoc|html?)$|(^|/)(CHANGELOG|CHANGES|NEWS|HISTORY|README|AUTHORS)[^/]*$', re.I)
# A1 fix 1: dependency manifests / lockfiles. Commits whose only non-test, non-doc files are manifests are
# dependency bumps and are excluded from BOTH arms (nprod counts after removing manifests).
DEP_MANIFEST_NAMES = {'package.json', 'package-lock.json', 'npm-shrinkwrap.json', 'yarn.lock', 'pnpm-lock.yaml',
                      'go.mod', 'go.sum', 'pipfile', 'pipfile.lock', 'poetry.lock', 'pyproject.toml', 'uv.lock',
                      'gemfile', 'gemfile.lock', 'cargo.toml', 'cargo.lock', 'composer.json', 'composer.lock',
                      'pom.xml', 'build.gradle', 'build.gradle.kts', 'packages.config', 'directory.packages.props',
                      'gradle.lockfile', 'mix.exs', 'mix.lock'}
DEP_MANIFEST_RE = re.compile(r'(^requirements[^/]*\.(txt|in)$)|(^.*\.gemspec$)|(^.*\.csproj$)|(^.*\.fsproj$)|(^.*\.vbproj$)', re.I)
def is_dep_manifest_path(p):
    name = p.replace('\\', '/').split('/')[-1]
    return name.lower() in DEP_MANIFEST_NAMES or bool(DEP_MANIFEST_RE.match(name))

def is_prod_path(p):
    """Non-test, non-documentation, non-dependency-manifest file (counts toward size bins; A1)."""
    return not is_test_path(p) and not DOC_EXT.search(p) and not is_dep_manifest_path(p)

def is_manifest_only(files):
    """A1: no production file, but at least one dependency manifest (a dependency bump)."""
    return (not any(is_prod_path(f) for f in files)) and any(is_dep_manifest_path(f) and not is_test_path(f) for f in files)

FIX_MSG = re.compile(r'\b(fix|fixes|fixed|fixing|bug|bugfix|bugs|regression|crash|crashes|hotfix)\b', re.I)
SEC_MSG = re.compile(r'(secur|cve-|ghsa-|vulnerab|exploit|xss|csrf|ssrf|injection|overflow|sanitiz|traversal|\brce\b|'
                     r'\bdos\b|denial of service|privilege|escalat|bypass|unauthori|authenticat|cwe-|redos|deserializ)', re.I)
BOT = re.compile(r'\[bot\]|dependabot|renovate|github-actions|greenkeeper|snyk-bot', re.I)
ISSUE_REF = re.compile(r'(#\d+|/issues/\d+|\b[A-Z][A-Z0-9]+-\d+\b)')
def size_bin(n_prod):
    """Size = number of production files changed (trees only; blobless clones carry no line counts)."""
    return 0 if n_prod <= 0 else 1 if n_prod == 1 else 2 if n_prod == 2 else 3 if n_prod == 3 else 4 if n_prod <= 5 else 5 if n_prod <= 10 else 6

_FIX = re.compile(r'https://github\.com/([^/]+/[^/]+)/commit/([0-9a-f]{7,40})')
def osv_fix_commits(with_types=False):
    """{repo: set(hash prefixes)} from OSV references typed FIX/WEB/PACKAGE (advisory metadata only).
    with_types=True also returns {repo: {prefix: sorted reference types}} (A1 fix 5)."""
    out = collections.defaultdict(set); types = collections.defaultdict(lambda: collections.defaultdict(set))
    for f in sorted(glob.glob(HERE + '/data/osv_*.zip')):
        z = zipfile.ZipFile(f)
        for n in z.namelist():
            d = json.loads(z.read(n))
            if d.get('withdrawn'): continue
            for r in d.get('references', []):
                m = _FIX.match(r.get('url', ''))
                if m and r.get('type') in ('FIX', 'WEB', 'PACKAGE'):
                    rr, hh = m.group(1).lower().removesuffix('.git'), m.group(2).lower()[:12]
                    out[rr].add(hh); types[rr][hh].add(r.get('type'))
    if with_types: return out, {r: {h: sorted(t) for h, t in d.items()} for r, d in types.items()}
    return out
