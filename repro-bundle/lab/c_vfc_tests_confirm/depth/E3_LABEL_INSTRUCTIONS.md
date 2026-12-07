# E3 labelling instructions (blind). Labeller: Scout. INTERNAL ONLY.
You will see 100 packets in `labelling/e3/packet/P001.txt … P100.txt`. Each packet is ONE commit from an open-source repo. It shows
only the commit's **test files**: a FILES list (A = added, M = modified, D = deleted, R = renamed, with old -> new path) and the diff
of those files. The commit message, hash and anything about why the commit was chosen are withheld on purpose. Don't look them up.
If a packet says the test code is inline in Rust source files, judge the Rust test code (#[test] functions) in those files.

## The question, for each packet
**Does this commit add a new test?** Answer 1 (yes) or 0 (no).
- **1 (yes):** the commit adds at least one new test case. That means any of:
  - a new test file that contains tests (for example a new `test_*.py`, `*_test.go`, `*.test.ts`, `FooTest.java`, `*_spec.rb`, `t/*.t`);
  - a new test function or test case in an existing test file (for example a new `def test_…`, `it('…')` / `test('…')`,
    `func TestX`, `@Test` method, `[Fact]`, `TEST_F(…)`, `#[test] fn …`, `test "…" do`);
  - a new `#[test]` function inside a Rust source file's test module.
- **0 (no):** the commit only changes existing tests or test support, without adding a test case. For example:
  - edits fixtures, test data, snapshots or mocks (JSON, YAML, binary payloads, `__snapshots__`, `testdata/`, `fixtures/`);
  - edits helpers, setup or config (conftest, test utilities, jest/pytest config) without adding a test case;
  - changes assertions or expected values inside existing tests;
  - renames or moves a test file or a test without adding a new one (a renamed test is not new);
  - deletes tests.
- Counting rule: if tests are moved or renamed AND at least one genuinely new test case is added, answer 1. If you can't tell
  whether a test is new or just moved (for example the diff is truncated), make your best call and say so in the note.
- Parametrized cases: adding a new row to an existing parameter table without a new test function counts as **0**;
  adding a new parametrized test function counts as **1**.

## How to record
Fill `labelling/e3/labels.csv` (columns `id,label,note`), one row per packet, already listed:
- `label`: 1 or 0 (leave blank only if the packet is unreadable; say why in the note).
- `note`: for a 1, name at least one added test (file and test name, e.g. `tests/test_auth.py::test_rejects_traversal`);
  for a 0, say what kind of edit it is (e.g. "fixture JSON only", "assertion change", "rename").
Work alone; don't discuss packets with anyone until all 100 are done. Time estimate: 1–2 hours.
