from common import is_test_path, is_prod_path, size_bin, FIX_MSG, SEC_MSG, is_dep_manifest_path, is_manifest_only
def test_paths():
    for p in ['tests/test_x.py', 'src/foo/test/Bar.java', 'pkg/a_test.go', 'lib/x.spec.ts', 'spec/models/user_spec.rb',
              'src/__tests__/a.js', 'FooTest.java', 'conftest.py', 'x/testdata/in.json', 'core/FooTests.cs', 't/basic.t']:
        assert is_test_path(p), p
    for p in ['src/latest.py', 'contest/app.py', 'lib/attestation.go', 'src/protest.js', 'docs/testing-guide.md.bak', 'README.md']:
        assert not is_test_path(p), p
def test_prod(): assert is_prod_path('src/a.py') and not is_prod_path('CHANGELOG.md') and not is_prod_path('tests/a.py')
def test_bins(): assert [size_bin(n) for n in (0, 1, 2, 3, 5, 10, 11)] == [0, 1, 2, 3, 4, 5, 6]
def test_msgs():
    assert FIX_MSG.search('Fix crash on empty input') and not FIX_MSG.search('Add prefix option')
    assert SEC_MSG.search('Fix XSS in template') and not SEC_MSG.search('fix typo')

def test_manifests():
    for p in ['package.json', 'web/package-lock.json', 'yarn.lock', 'pnpm-lock.yaml', 'go.mod', 'go.sum', 'requirements.txt',
              'requirements-dev.txt', 'Pipfile', 'Pipfile.lock', 'poetry.lock', 'pyproject.toml', 'Gemfile', 'Gemfile.lock',
              'foo.gemspec', 'Cargo.toml', 'Cargo.lock', 'composer.json', 'composer.lock', 'pom.xml', 'build.gradle',
              'build.gradle.kts', 'src/App/App.csproj', 'packages.config', 'Directory.Packages.props']:
        assert is_dep_manifest_path(p), p
        assert not is_prod_path(p), p
    for p in ['src/package.py', 'lib/gomod.go', 'requirements_parser.py', 'pom.py', 'src/cargo/lib.rs']:
        assert not is_dep_manifest_path(p), p
def test_manifest_only():
    assert is_manifest_only(['package.json', 'package-lock.json'])
    assert is_manifest_only(['go.mod', 'go.sum', 'CHANGELOG.md'])
    assert not is_manifest_only(['package.json', 'src/index.js'])
    assert not is_manifest_only(['README.md'])            # docs-only: no manifest -> not a bump (dropped by nprod>=1 anyway)
    assert not is_manifest_only(['tests/package.json'])   # a test fixture, not a manifest bump
