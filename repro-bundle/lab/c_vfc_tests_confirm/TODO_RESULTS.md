# c_vfc_tests_confirm — TODO for RESULTS.md (Critic plan review, non-blocking items; REVIEW_PLAN.md 2026-11-18 ~10:35 PM ET)
1. [ ] Clone-failure rate of this study (logs/repo_timing_clone.csv: failed / timeout / too_big over attempted). If > ~33%, disclose that the first-study hold-out (positions 0–299, needs f ≤ 100) may be incomplete.
2. [ ] Share of cases dropped from the primary for having no issue-linked control (descriptive.cases_without_issue_control / cases_total), and P(test|sec) for dropped vs kept cases (at --score only), so the population shift vs the first study is visible.
3. [ ] Limitation: inline detection is Rust-only; vitest in-source tests, doctests, Zig/D test blocks are undetected in both arms. The label gate is the check.
4. [ ] Wording: controls are "fix commits that reference an issue or PR" (squash "(#123)" refs skew the pool toward reviewed-PR commits, biasing against H1). Never "issue-linked bug fixes" alone. Keep PREREG §8.3.
5. [ ] Limitation (one line): size matched on production-file count only; lines changed unmatched.
Also: safe main-claim wording if GO is in REVIEW_PLAN.md; internal only. Back up labels.csv (./backup.sh) the moment it lands.
