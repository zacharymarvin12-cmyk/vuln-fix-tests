# vfc DEPTH — plan review (Critic, 2026-11-20, ~8:40 PM ET)

**Verdict: E1 CLEAR (CRITIC_CLEARED_E1 touched on this tree). E2 CLEAR. E3 REVISE: fix the decision rule before E3 is hashed (no E1 delay).**

## Checked
- 40/40 decide tests pass. The e1_decide, e2_decide, e3_gate and e3_decide code matches the plan text.
- Power reproduces: SE 0.0207 / 0.0190 / 0.0186 → MDE 0.058 / 0.053 / 0.052, all < L 0.0705. P(GO | 0.0705) = 0.51 is disclosed.
- Externality: 0 frame repos in e1_order. Confirmatory cases and frame advisories are dropped, and every MoreFixes-listed commit is barred from controls. Good.
- Prior art: arXiv 2110.09635 resolves to Reis & Abreu, "A ground-truth dataset of real security patches". The "not found in 8 searches" wording is right.
- Prospector rules.py (SAP/project-kb) shows no rule that keys on test files (grep "test": comments only). S5 is still the right guard.

## Required (append to AMENDMENTS.md, timestamped ET)
E1-a (before `--score`): report the two KILL reasons as distinct outcomes, "KILL-null" (CI-lo ≤ 0) and "KILL-attenuated" (D < 0.0705 with CI-lo > 0). Their safe lines differ: the second still replicates the sign.
E1-b (before `--score`, outcome-blind, tree-only): for each cloned repo, report whether rule v2 finds ≥ 1 test path in the HEAD tree, split C/C++ vs other. This quantifies the C/C++ under-detection caveat. Descriptive only; no rescue.
E1-c: report S5's realized n and SE beside its guard result (≈ 40% of cases are direct-reference).

E3-a (rule change, before E3.sha256): a point-share KILL at SE(share) ≈ 0.15 is a coin flip (P(KILL | true share 0.65) = 0.15), and so is a point-share GO. Make the call rest on D_new only:
- KILL if D_new CI-lo ≤ 0.
- GO if D_new CI-lo > 0 and the FE guard passes; PIVOT if the guard fails.

Share is reported with its CI, under a wording rule: "mainly new tests" only if share CI-lo ≥ 0.5; "not mainly new tests" only if CI-hi < 0.5; otherwise "share unresolved (point x, CI …)". Put the new e3_decide in the E3 hashed files (not decide_depth.py, which is frozen for E1), with tests. I check it at the E3 code check.

## Notes (no action)
- E2 reuses confirmatory data whose y's were read for power calibration (sd only). Label E2 as a registered decomposition of already-analysed data, not a new confirmation.
- A non-significant Q is not homogeneity (already stated). Keep that wording.
- The MoreFixes CC BY 4.0 attribution is required in any write-up.

## E3 code check (Critic, 2026-11-21 ~8:30 AM ET): **CLEAR**
Checked in a /tmp sandbox.
- **Hashes:** e3.py, test_e3.py and E3_LABEL_INSTRUCTIONS.md match A4. The sealed key sha is f1541d68…c37b. I did not open the key.
- **Tests:** 103/103 (test_e3 85 + test_e3_decide 18).
- **Packets:** P001 shows repo plus test files only; the message, hash and group are withheld. labels.csv is empty.
- **Choices (all accepted):**
  - Rename detection with the rule (b) net-definition count on R/C pairs: symmetric and conservative.
  - Rust `#[test]`-family only, never `#[cfg(test)]`.
  - Perl .t/.pl by (a) only.
  - jest.config-style edge: symmetric. Report how many NEWTEST hits come from non-test-named config files.
- **Disclose in E3 results (no re-check needed):**
  - (i) 14/100 packets contain security vocabulary inside test diffs (cve, xss, injection…). This is inherent and the arm can sometimes be guessed. Labeller blinding is partial; report it.
  - (ii) The packet shows production .rs files only when a commit has no test-directory files. A commit with both tests/ files and inline Rust `#[test]` additions hides the inline part from the labeller. After the unseal, report how many gate packets fall in this case and how many disagreements they account for.
- **Marker:** CRITIC_CLEARED_E3 touched for this tree. Any change to E3_FROZEN files removes it.
