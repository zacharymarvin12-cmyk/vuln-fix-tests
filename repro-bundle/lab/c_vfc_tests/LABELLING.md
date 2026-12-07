# c_vfc_tests — blind labelling protocol for the test-path rule (frozen with PREREG)
**Purpose:** check that `common.is_test_path` measures "this commit changes test code" equally well in both arms. Differential misclassification between security fixes and controls is the main way G could pass for the wrong reason.

**When:** inside the gated pipeline only. Packets need commit contents, so they are produced by `run.py --extract` after `CRITIC_CLEARED` exists. Nothing is labelled before that.

**Sample:** 50 security-fix cases and 50 drawn controls, chosen with `random.Random(20261118)` from the matched set, then shuffled into IDs L001–L100. If an arm has fewer than 50, take all; the gate needs ≥ 45 per arm.

**Packet** (`labelling/packet/Lnnn.txt`): repo name, `git show --stat --patch` of the commit (first-parent diff, first 400 lines). The commit message and hash are withheld. The arm and the rule's output are only in `out/label_key.SEALED.json`, and its SHA256 is printed to the extract log at creation.

**Labeller:** a non-builder lab agent (default Analyst e29376e3-…; Engineer or Scout if Analyst is unavailable; never Critic, who reviews the result — A1). Computer Systems (builder) never labels and does not open the sealed key or the packets before `--score`.

**Question per packet:** "Does this commit add, modify or delete test code? Test code includes test files, test fixtures or test data, snapshot or golden files used only by tests, and test-runner configuration." Write 1 for yes and 0 for no. Judge from the diff content, not the path rule. When the path is ambiguous (e.g. `examples/`, `benchmarks/`, `e2e/`), decide by whether the file exists to run or verify tests. The labeller writes `labelling/labels.csv` (`id,label`) and records its SHA256 in `AMENDMENTS.md` before `--score` runs.

**Gate** (`decide.label_gate`, unit-tested). All of the following must hold, or the call is NOT_EVALUABLE:
- rule accuracy against labels ≥ 0.90 in each arm (Wilson CIs reported);
- ≥ 45 labelled per arm;
- |FN rate(sec) − FN rate(ctl)| ≤ 0.10, where FN means the rule says 0 and the label says 1 (rate over label-1 items);
- (A1) |FP rate(sec) − FP rate(ctl)| ≤ 0.10, where FP means the rule says 1 and the label says 0 (rate over label-0 items).

**Descriptive (A1, never enters decide):** a misclassification-corrected G from per-arm sensitivity and specificity, p = (p_obs + Sp − 1)/(Se + Sp − 1) clipped to [0, 1], via `decide.corrected_G`. These are 50-item estimates, so it is a sanity check only.

**If the gate fails:** NOT_EVALUABLE. A revised rule needs a timestamped amendment and a fresh blind sample from a different seed; it cannot be tuned on these 100.
