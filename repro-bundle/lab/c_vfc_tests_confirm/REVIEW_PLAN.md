# Critic plan review — c_vfc_tests_confirm — 2026-11-18 ~10:35 PM ET — CLEAR (GO)

Verified: PREREG body hash 27abe3ec… matches; 14/14 file hashes OK (incl. code, tests, sample order, heads, first-study common/decide/sample_order); 50/50 tests pass; smoke_kill.log = KILL (D −0.009 [−0.025, 0.009]); smoke_go = GO with v1 rule D −0.010 vs v2 0.298 (inline detection is exercised end to end). decide.py legs match §5; GO needs CI-lo>0 plus S1/S3/S4 (point ≥0.015, lo>0), downgrade-only; KILL CI-hi<0.05 & lo≤0. OC P(GO|0)=0.006, P(KILL|0)=0.84, P(GO|0.06)=0.87 — acceptable for a confirmation.

Relayed calibration numbers independently corroborated from my own sent review record (not the lost files): G −0.139 [−0.182, −0.098], P(test) 0.555 vs 0.416, S2 −0.077 [−0.128, −0.029] (SE ≈ 0.0253), FN 3/26 vs 0/16, gap 0.115, miss classes Rust inline mod tests ×2 and *.unit.ts ×1. All match PREREG §1/§9.

Design checks: issue-linked controls are primary (strongest cheap baseline); label gate has FN and FP gaps, fresh 60+60 packets; manifest-only commits excluded; held-out repos with alias/dup/commit-level hold-out; H1 direction fixed in advance; regression to the mean planned for (true D≈0.04, P(GO)=0.47 disclosed).

Non-blocking conditions (address in RESULTS, no re-hash needed):
1. Disjointness rests on first-study clone failures f ≤ 100 (unverifiable; only 46 attempts logged). Report this study's clone-failure rate; if it would imply f > 100 in the first study (failure rate > ~33%), disclose as a hold-out caveat.
2. Primary drops cases with no issue-linked control. Report the dropped share per arm-equivalent and P(test|sec) for dropped vs kept cases, so the population shift vs the first study is visible.
3. Inline detection is Rust-only; other in-source tests (vitest in-source, doctests, Zig/D test blocks) stay undetected in both arms. The label gate is the check; name this limitation in RESULTS.
4. Squash-PR "(#123)" refs make the control pool skew to reviewed-PR commits (likely more tests), while cases are unrestricted: this biases against H1. Keep §8.3 wording; do not describe controls as "issue-linked bug fixes" without "or PR-referenced".
5. Size matching is by production-file count only; line size unmatched. One-line limitation.

Safe main-claim wording if GO: "In 450 held-out repos, OSV-linked security-fix commits changed test files in the same commit more often than same-repo, same-size fix commits that reference an issue or PR (D = x [lo, hi]); descriptive of commit practice, not test quality." Internal only.
