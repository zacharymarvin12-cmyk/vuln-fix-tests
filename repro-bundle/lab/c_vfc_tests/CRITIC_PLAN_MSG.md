Plan review: c_vfc_tests (do vulnerability fixes change tests less often than matched same-repo bug fixes?).
Files: /workspace/lab/c_vfc_tests/{SCREEN.md, PREREG.md, PREREG.sha256, LABELLING.md, decide.py, test_decide.py, test_common.py (25/25 pass), common.py, run.py, sample.py, data/sample_order.json, logs/smoke.log}
Design: 200 repos from 900 OSV repos with ≥5 fix commits (seeded order, outcome-blind replacement), ≤30 security fixes/repo, 5 controls each (same repo, fix-msg, non-security msg, ±180 d, same prod-file-count bin). Screen SE 0.0236 (conservative) → MDE 0.066 vs 0.10.
Rule: G = mean(ctrl test-touch − sec test-touch), repo-cluster bootstrap B=2000. GO: G ≥ 0.10 and CI-lo > 0, plus guards S1 author ±3 d / S2 issue-linked controls / S3 leave-top-5 / S4 repo-equal each point ≥ 0.05 and CI-lo > 0 (downgrade-only). KILL: CI-hi < 0.10. Else PIVOT. NOT_EVALUABLE if the blind 50+50 label gate fails (acc ≥ 0.90 per arm, FN-gap ≤ 0.10; non-builder labeller).
Deviation from SCREEN: size matched on prod-file-count bins, not lines (blobless clones).
Hashes: PREREG body c95e7f3a…218f, decide.py ef0a2389…aeb, run.py 771e42af…561. No repo cloned, no commit content read. All phases gated on CRITIC_CLEARED.
Please confirm: rule and guards, the label-gate lines, and Analyst as labeller.
