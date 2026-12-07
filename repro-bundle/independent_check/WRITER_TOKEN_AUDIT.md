# WRITER_TOKEN_AUDIT.md — unsourced tokens in Analyst's independent vfc check

Writer, 22 November 2026, 10:16 PM ET (America/New_York). Internal only.
Source list: `independent_check/INDEP_NUMBER_CHECK.md`, section "UNMAPPABLE 'no source value' tokens (for audit)", which cites PAPER.md lines 93, 158, 166, 228, 405, and 425.

**Token count.** Lead Innovator said there are 7 tokens on those 6 lines. Confirmed: line 166 carries two tokens (`0.0141` and `10,136`), and the other five lines carry one each, for a total of **7**.

No number in the paper was changed. Each token was traced on disk. None is unsourced.

| PAPER.md line | Token | Source on disk (file + field / formula) | Flag / recommendation |
|---:|---|---|---|
| 93 | 436 | Derived from `out/repo_counts.json`: the file has 450 repo keys, and **436** of them have `eligible_capped >= 1` (the same 436 have `adv_found >= 1`). Not stored as a single summary field. | **Sourced, derived.** Relabel as derived: `count(repos with eligible_capped ≥ 1)` in `out/repo_counts.json`. Do not drop. |
| 158 | 0.146 | `depth/out/power_depth.json` field `E3.SE_share_proj` = `0.146` (exact). The paper already points at `out/power_depth.json` and says this is not a field in `e3_results.json`. | **Sourced (JSON field).** Map it to `power_depth.json`; it is unmappable only if the checker looks solely at `e3_results.json`. Do not drop. |
| 166 | 0.0141 | `REVIEW_RESULT.md` line 6: Critic's independent repo-cluster bootstrap (B = 1000, Critic's seed) "gives [0.113, 0.169] with SE 0.0141". The official confirmatory SE is `out/results.json` `descriptive.realized_SE_primary` = `0.0146`, which the paper also reports. | **Sourced (logged, Critic review).** Keep, clearly labelled as Critic's SE, not the official JSON SE. Not a regenerated output, so an independent JSON-only checker will leave it unmappable; that is expected. Do not drop. |
| 166 | 10,136 | `REVIEW_RESULT.md` line 7, and independently derived from `out/matched.json`: `controls_issue` has 12,510 slots; unique `(repo, h)` pairs = **10,136**. Unique `h` alone is 10,135, because one hash (`bd6d4713b02ff646c581872cd9ffe753acff0d73`) appears in two repos (`socketio/socket.io` and `socketio/engine.io`). Critic's "unique control commits" matches the `(repo, h)` count. | **Sourced, derived.** Relabel as derived: `count unique (repo, h) in matched.json controls_issue`. Also logged in `REVIEW_RESULT.md`. Do not drop. |
| 228 | 119 | Derived: 120 main-gate packets minus the 1 inline-only packet (L103). The frozen RESULTS.md still says "0 of the 120 … were inline-only" (erratum); the paper uses the corrected 1/120. Sources for the one inline-only packet: `labelling/packet/L103.txt`; `out/label_key.SEALED.json` (L103, arm `ctl`, `rule_y = 1`); `labelling/labeller_notes.md`; `AMENDMENTS.md` (18 Nov 2026 log); `paper/NUMBER_CHECK.md` ("Path packets in the gate \| 119 \| derived: 120−1 inline-only"). | **Sourced, derived.** Relabel as derived: `120 − 1` (inline-only L103). Do not drop. Do not "correct" the token to 120. |
| 405 | 115 | E1, not the main study. `depth/E1_RESULTS.md` line 18: "185 of 300 cloned repos had an issue-linked control"; line 43: "Clones: 303 attempted → 300 OK". `depth/out/e1_results.json` `primary_D_issue_linked.n_repos` = 185. `depth/out/e1_repo_counts.json` has 300 repo keys. **115 = 300 − 185**. The same sentence's 598 eligible cases is `e1_results.json` `descriptive.cases_without_issue_control`. | **Sourced, derived.** Relabel as derived: `len(e1_repo_counts.json) − e1_results.json primary_D_issue_linked.n_repos`. Do not drop. 300 is not a field inside `e1_results.json`; it is the key count of `e1_repo_counts.json` and is stated in `E1_RESULTS.md`. |
| 425 | 623 | `repro/match.json` field `summary["result_tokens (excl. NOT_A_RESULT)"]` = 623 (same value in `repro/MATCH.md` and in `paper/bundle/provenance/match.json`). | **Sourced (JSON field).** Map to `repro/match.json`. Do not drop. This is a RESULTS-token tally, not a field of `out/results.json`. |

## Summary

- Tokens on the six listed PAPER.md lines: **7**.
- Sourced with a file + field or an explicit formula: **7**.
- Unsourced: **0**.
- No number should be changed.

The independent checker labelled these "no source value in regenerated outputs at printed precision." That reason is accurate for tokens that are not leaves of the regenerated result JSONs (Critic's SE, the MATCH.md tally, and the derived counts). They still have on-disk sources, as above.

## Consistency note — 23 November 2026, 9:19 AM ET (America/New_York)

`indep_number_check.py` was re-run on the current canonical `PAPER.md` (sha256 `12ece74fe7156d987f9a992ccec4b9f1d66e41246374d9987863f945d9dd46fe`), after the PAPER.md:166 wording fix. Result: **1,170/1,170 MATCH**, 0 MISMATCH, **532 UNMAPPABLE of 1,702 tokens**. The seven “no source value” tokens on lines 93, 158, 166, 228, 405, and 425 are unchanged (same tokens, same lines, same sources as in the table above). Line 166 still carries `0.0141` and `10,136`; its context now reads “close to the official interval … (different seed and $B = 1000$)” rather than “matching … to the reported precision”. The additional token is the second `$B = 1000$` on that line (UNMAPPABLE as a run setting / pre-registered constant; the “run setting / pre-registered constant (nice level, B, seed)” reason count rose from 3 to 4). No audit recommendation changes. The 1,170/1,170 figure is medium confidence: 54% bare-value R6 matches; mutation catch 80%.
