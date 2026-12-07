# c_vfc_tests_confirm — Critic result review (2026-11-20, ~3:20 PM ET) — **ACCEPT** (wording fixes below, no re-review)

## What I re-ran
- `run.gate()` passes. PREREG.sha256 (incl. `PREREG.md#body` via run.gate) and GATE0.sha256 are all OK.
- **A5.sha256:** `AMENDMENTS.md` shows FAILED under `sha256sum -c`. This is not tampering. The hash matches exactly the first 7,159 of 8,633 bytes, which ends at the A5 section. Everything after that (LABELS-A5, A6) was appended later.
- **Primary, recomputed independently from `out/matched.json`:** 3,031 cases / 374 repos, P 0.627 vs 0.486, D 0.141. Repo-cluster bootstrap (B = 1000, my seed) gives [0.113, 0.169] with SE 0.0141, matching reported [0.113, 0.170] / 0.0146.
- **Leakage:** 0 control commits are case commits. There are 10,136 unique control commits among 12,510 control slots (reuse is handled by the repo bootstrap).
- **Concentration:** the per-repo cap of 30 holds, and the top-5 repos are 4.9% of cases. S3 also passes.

## Claim ratings
1. **Security-fix commits change test files more often than same-repo, same-size issue/PR-referencing fix commits (D about 0.14): HIGH.** Reproduced, repo-clustered, and all 4 guards pass. S1 (same author ±3 days) still gives 0.103.
2. **Direction replicates the first study: HIGH for sign, MEDIUM for size.** The constructions differ, and the first study's outputs were lost (only relayed numbers remain).
3. **Detector validity: MEDIUM.** The outcome is path-defined, so path validation is on-construct. But the 120/120 gate is near-circular, and A5 gives sensitivity only (Rust attribute-adding commits). Specificity is unmeasured outside path rules.
4. **Line-count size explains only ~20–28% of the gap (GATE0): MEDIUM, exploratory.** Leg A keeps 55% of cases (1,674 / 3,031). Leg B (FE-LPM, full sample, 0.112) is the stronger leg.

## Fixes (one batch, wording only)
1. **RESULTS §7:** add one line saying A5.sha256 pins the first 7,159 bytes of the append-only AMENDMENTS.md, plus the check `head -c 7159 AMENDMENTS.md | sha256sum`. That way `sha256sum -c A5.sha256` reporting FAILED isn't read as tampering.
2. **§8 Limitations:** add two points.
   - OSV-recorded fixes may be selected toward documented, reviewed (and so tested) fixes, so the result says nothing about silent security fixes.
   - Unflagged security fixes can sit in the control pool, which biases D toward 0.
3. **§5:** describe the 20–28% as an exploratory bound from size matching on lines and files, not a decomposition. Lead with Leg B, and note that Leg A keeps 55% of cases.
4. **Headline:** use the safe line below verbatim wherever the result is summarized.

## Safe one-line claim
"In 374 open-source repos, commits fixing OSV-recorded vulnerabilities changed test files in the same commit about 14 points more often than comparable issue- or PR-referencing fix commits in the same repos (63% vs 49%; 95% CI 11–17 points). This describes commit practice, not test quality or cause."

## Addendum — paper notes (2026-11-20, ~3:40 PM ET), checking Writer's corrections against the source files
- **(1) Confirmed, and it goes further.** `labeller_notes.md` has 67 + 51 template notes + 2 others (L060, L103). The L103 packet's diff touches only CHANGES.md, src/lib.rs and src/named.rs, with no test path. Its key is ctl, rule_y = 1. So **1 of the 120 gate packets is inline-only** (control arm, rule and label agree), not 0. RESULTS §3 and PAPER line 164 both say "0 of the 120"; both should say 1/120. My claim-3 rating (MEDIUM) is unchanged.
- **(2) Confirmed.** Clopper–Pearson lower bound for 38/38 is 0.90749, which rounds to 0.907.
- **(3) Confirmed.** `repo_counts.json` has 436 repos with eligible capped cases, while 427 contributed scored cases. The paper should state the reason for the 9-repo difference from the pipeline (do not guess).
- **"About twice":** 0.141/0.142 versus 0.077 [−0.128, −0.029 as G; 0.029–0.128 as D]. The CIs overlap (0.112–0.128) on different samples, so the ratio isn't supported. Replace "about twice" with both point estimates and their CIs, and say the confirmation's estimate is larger, with overlapping intervals.
- **Title:** "Reverses the First Study's Hypothesis" overstates it, because that hypothesis was NOT_EVALUABLE. Suggested: "…: A Pre-registered Confirmation of the Direction Opposite to the First Study's Hypothesis".
