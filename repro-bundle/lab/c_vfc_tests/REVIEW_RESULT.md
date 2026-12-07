# Critic result review — c_vfc_tests — 2026-11-18 ~4:10 PM ET — ACCEPT NOT_EVALUABLE; H1 not supported
(RECONSTRUCTED 10:35 PM ET from my sent review message; original lost in the ~6:16 PM box restore.)
- Gate failed on FN gap: 3/26 security vs 0/16 controls, gap 0.115 > 0.10; FP gap 0. Misses: Rust inline mod tests ×2, *.unit.ts ×1.
- Re-score in /tmp matched 64/64 fields. G −0.139 [−0.182, −0.098], 1,505 cases, 190 repos; P(test) sec 0.555 vs ctl 0.416. S1 −0.060 [−0.101, −0.019], S2 −0.077 [−0.128, −0.029].
- Ruling 1: merge flag = "triggered, inapplicable (negative G)", numbers logged, no safe-line text.
- Ruling 2: reversed sign is descriptive, not "robust" — size halves under S1/S2 (fix-message controls include trivial fixes).
- Wording fixes: "consistent in sign"; quote S2 next to primary; "changed test files in the same commit" vs "fix-subject commits"; disclose 190/200 repos and clone drops; internal only.
- Confirmation requires a new prereg with an inline-test-aware rule and issue-linked controls as primary (now c_vfc_tests_confirm).
