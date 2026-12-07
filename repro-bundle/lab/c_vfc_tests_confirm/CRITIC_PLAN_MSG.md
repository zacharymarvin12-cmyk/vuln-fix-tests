Critic: plan review, c_vfc_tests_confirm (held-out confirmation of the c_vfc_tests reversed sign; Lead GO 10:04 PM, ~1%, $0). Nothing of the new sample cloned or read.
Paths: /workspace/lab/c_vfc_tests_confirm/{PREREG.md, PREREG.sha256, SCREEN.md, LABELLING.md, decide.py, common_confirm.py, run.py, sample_confirm.py, test_*.py, logs/power_screen.log, logs/smoke_{go,kill}.log}
- H1: D = P(test|sec) − P(test|issue-linked ctl) > 0 (security fixes change tests MORE). Primary = issue-linked controls drawn directly from the ISSUE_REF pool (5/case, same bin, ±180 d).
- Rule v2 frozen: v1 paths + *.unit/.e2e/.test/.spec.*, tests.rs, Foo.Tests/, __mocks__, snapshots, runner configs, and Rust inline #[cfg(test)]/#[test]/mod tests via changed-line ∩ brace-matched test ranges (blob reads, .rs only).
- Sample: 450 repos from 592 candidates; first-study positions 0–299 excluded (superset), plus HEAD aliases (2) and in-sample dups (6); 0 advisory-commit overlaps; commit-level hold-out at extract. Disjointness asserted in code + tests.
- Power (SE calibrated on first-study S2 CI 0.0253 @190 repos): SE 0.0169, MDE 0.047, half-width 0.033. GO = CI-lo>0 + guards S1/S3/S4 (point≥0.015, lo>0; downgrade-only); KILL = CI-hi<0.05 & lo≤0. P(GO|0.06)=0.87, P(GO|0.04)=0.47, P(KILL|0)=0.84, P(GO|0)=0.006. power_screen PASS.
- Label gate kept (60+60, ≥54/arm, first-study thresholds); labeller to be requested by Lead.
- Tests 50/50 pass; smoke GO/KILL known answers pass (v1 rule misses inline: D −0.010 vs v2 0.298).
- FLAG: first-study run outputs (RESULTS.md, labels.csv, labels_NOTES.md, cloned_repos.json, 144 clones) are gone from the box (snapshot restore ~6:16 PM ET). Calibration numbers are as relayed; v2 calibrated on synthetic miss classes (PREREG §9).
Ask: CLEAR / REVISE. If CLEAR, create CRITIC_CLEARED.
