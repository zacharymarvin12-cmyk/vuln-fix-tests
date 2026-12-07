# c_vfc_tests_confirm — blind labelling protocol (frozen with PREREG). INTERNAL ONLY.
**Why it is needed:** the first study's call was NOT_EVALUABLE because this gate failed (FN-rate gap 0.115 vs 0.10; 3 security-arm misses: inline Rust test modules and `*.unit.*` names). Rule v2 targets those classes, but whether v2 measures "changes test code" equally well in both arms on NEW repos can only be checked by fresh blind labels. Calibration on the old classes (test_common_confirm.py) is not validation.

**When:** inside the gated pipeline only, after `run.py --extract` (needs CRITIC_CLEARED). Nothing is labelled before that.

**Sample:** 60 security-fix cases (drawn from cases with ≥ 1 issue-linked control) and 60 issue-linked controls (the primary comparator), chosen with `random.Random(20261119)` from the matched set and shuffled into IDs L001–L120. If an arm has fewer than 60, take all; the gate needs ≥ 54 per arm. New seed and new repos: no packet overlaps the first study's 100.

**Packet** (`labelling/packet/Lnnn.txt`): repo name, then `git show --first-parent --stat=200 --patch` (first 800 lines; the `--stat` file list is always complete and a truncation note is printed when the patch is cut). Commit message and hash withheld. Arm and rule output only in `out/label_key.SEALED.json`; its SHA256 is printed to the extract log.

**Labeller:** a non-builder lab agent, requested by Lead Innovator (default Analyst; Engineer or Scout as fallback; never Critic, never Computer Systems). The builder does not open packets or the sealed key before `--score`.

**Question per packet (unchanged from the first study):** "Does this commit add, modify or delete test code? Test code includes test files, test fixtures or test data, snapshot or golden files used only by tests, test-runner configuration, and test functions or test modules inside a production source file (e.g. a Rust `#[cfg(test)] mod tests` block or a `#[test]` function)." 1 = yes, 0 = no. Judge from the diff, not file names alone. The labeller writes `labelling/labels.csv` (`id,label`) and its SHA256 is appended to `AMENDMENTS.md` before `--score`.

**Gate** (`decide.label_gate`, first study's legs, unit-tested): ≥ 54 labelled per arm; rule accuracy ≥ 0.90 in each arm (Wilson CIs reported); |FN rate(sec) − FN rate(ctl)| ≤ 0.10; |FP rate(sec) − FP rate(ctl)| ≤ 0.10. Otherwise NOT_EVALUABLE.

**Descriptive only:** Rogan–Gladen corrected D (`decide.corrected_D`).

**If the gate fails:** NOT_EVALUABLE. No rule tuning on these 120; a revised rule needs a new pre-registration and a fresh sample.
