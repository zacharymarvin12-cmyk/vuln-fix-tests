# c_vfc_tests: RESULTS (RECONSTRUCTED)

> **RECONSTRUCTED after the Nov 18, 2026 box snapshot loss (restore to about 6:16 PM ET).** The original RESULTS.md, labelling/labels.csv (sha256 0e409f5c…0306), labels_NOTES.md, out/ (including the sealed label key) and 144 of 190 clones are **unrecoverable**: there is no copy in _backups, the bot stores, git, or anywhere else on the box. The numbers below are as relayed in lab messages and cross-checked by Critic against its own sent review record (Nov 19). Nothing here can be re-derived from files. Written on Lead Innovator's instruction, Nov 19, 2026. **The held-out confirmatory study c_vfc_tests_confirm is now the real evidence.**

## Pre-registered call: NOT_EVALUABLE
- The blind label gate failed: the false-negative gap was 0.115 against the 0.10 threshold (security arm 3/26 missed vs 0/16 control). The v1 test-path rule missed Rust inline `#[cfg(test)]`/`mod tests` and `*.unit.*` names.
- H1 (as pre-registered: security fixes touch tests *less* often) is not supported.

## Descriptive results only (Critic: reversed sign is descriptive, not confirmed)
- Primary G (control − security): −0.139, 95% CI [−0.182, −0.098]. The test-touch rate was 0.555 for security fixes vs 0.416 for controls, over 1,505 cases in 190 repos. CIs are repo-cluster bootstrap, B = 2000.
- S1: −0.060 [−0.101, −0.019].
- S2 (issue-linked controls): −0.077 [−0.128, −0.029].
- The gap shrinks with stricter controls, plausibly because ordinary "fix" commits include many trivial ones.
- Known data issue (found Nov 18 in the confirm study's planning): facebook/react and react/react were counted as two repos, but they are the same repo.

## Status
Internal only. Confirmation is pre-registered as c_vfc_tests_confirm, with the reversed direction, an inline-test-aware rule, issue-linked controls as primary, and 450 disjoint repos. Critic's reconstructed review is in REVIEW_RESULT.md.
