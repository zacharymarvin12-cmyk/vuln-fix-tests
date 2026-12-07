# E5_NUMBER_CHECK — living paper E5 text (25 November 2026)

**Date:** 2026-11-25, America/New_York. **Inputs:** living `paper/PAPER.md` (E5 revision) and `paper/ADDENDUM_E5.md`. **Source of truth:** `depth/E5_second_labeller/E5_RESULTS.md` (sha256 `c280df9eee8e9f64b3af664622220dfb06b6a1b4df5f52c197f26152a271d826`, verified this pass). **Prefer JSON:** `depth/E5_second_labeller/out/e5_results.json`, `out/e5_blinding.json`, `out/e5_adjudication.json`. Status: MATCH (exact), MATCH-rounded (display rounding of a JSON value), LOGGED (source difference noted; JSON preferred), MISMATCH, UNSUPPORTED.

**Counts: MATCH (exact + rounded) as listed · LOGGED 1 (rounding of D_corr / kappa, not a disagreement) · MISMATCH 0 · UNSUPPORTED 0.**

The 23 November `paper/NUMBER_CHECK.md` 594 MATCH / 0 MISMATCH tally covers the pre-E5 paper and is not recounted here. No registered E3 numbers were changed. The frozen bundle was not edited.

## Logged notes (prefer JSON)

1. **Display rounding only.** `E5_RESULTS.md` reports kappa 0.742 [0.556, 0.896] and D_corr 0.192 [0.147, 0.241]. JSON: `kappa` 0.7419354838709677 [0.5561390056495378, 0.8955318046989028]; `D_corr` 0.1915376963298442 [0.146562441084979, 0.2411628736945124]. Critic's result review quoted 0.1915 [0.1466, 0.2412]. The paper states both the RESULTS display and the JSON (to four decimals). The disclosure's "19 points (95% CI 15–24)" is the same D_corr interval in percentage points (0.147→15, 0.241→24). Status: MATCH-rounded; logged, not a MISMATCH.

No MD/JSON conflict on a different value was found for the E5 claims below.

## A. Verbatim lines and framing

| # | Value in PAPER / ADDENDUM | Source | Status |
|---|---|---|---|
| A1 | E5_RESULTS.md sha256 c280df9eee8e9f64b3af664622220dfb06b6a1b4df5f52c197f26152a271d826 | `sha256sum` this pass, matches `E5.sha256` row for E5_RESULTS.md | MATCH |
| A2 | Bundle `MANIFEST.sha256` sha 18451da8…119d (`18451da8d8fd2799356d7350e6063186770bb9826a084dd11a75693207a3119d`) | `sha256sum paper/bundle/MANIFEST.sha256`; `paper/bundle/FROZEN.md` table | MATCH |
| A3 | Frozen 23 November 2026, 2:06 PM ET | `paper/bundle/FROZEN.md` header | MATCH |
| A4 | E3 safe line fragment, verbatim: "added a new test about 17 points more often (48% vs 32%; 95% CI 14–20 points)" | Task; already the core of the E3 safe line in living PAPER.md and `E5_RESULTS.md` Meaning | MATCH (verbatim) |
| A5 | Disclosure block, verbatim from Meaning | `E5_RESULTS.md` §Meaning (the "Replace the labeller disclosure with" paragraph, F1–F5 wording already applied) | MATCH (verbatim) |
| A6 | "consistent with, and possibly slightly conservative relative to, the corrected one" | `E5_RESULTS.md` Meaning (Critic F5 applied); `CRITIC_PLAN_REVIEW.md` result review F5 | MATCH |
| A7 | $D_{\mathrm{corr}}$ does not replace registered $D_{\mathrm{new}} = 0.170$ [0.143, 0.196] | `E5_RESULTS.md` Meaning ("The E3 GO and its safe line stand"); E3 JSON `D_new` 0.1696 [0.1433, 0.1964], already in PAPER | MATCH-rounded for 0.170 (existing E3 rounding) |
| A8 | Critic ACCEPT GO; F1–F6 applied; review in `CRITIC_PLAN_REVIEW.md` result-review section, 25 November 2026 | that file, heading "Result review (E5_RESULTS 8f04fcc6)" and `E5_RESULTS.md` last section (F1–F5 applied; F6 packet-hash recipe) | MATCH (the reviewed sha 8f04fcc6 is the pre-F1–F6 draft; the living source of truth is c280df9e after those wording fixes) |
| A9 | Call GO; pre-registered rule, section 5 | `e5_results.json` `"call": "GO"`; `E5_RESULTS.md` §Call | MATCH |

A8 is logged only as a sha history note: the Critic section header cites 8f04fcc6, LOOPLOG records F1–F6 then c280df9e. Not a number mismatch.

## B. Estimates and counts

| # | Display in PAPER / ADDENDUM | JSON or file field | Status |
|---|---|---|---|
| B1 | kappa 0.742 [0.556, 0.896]; also JSON 0.7419 [0.5561, 0.8955] | `e5_results.json` `kappa` | MATCH-rounded |
| B2 | Disclosure kappa 0.74, 95% CI 0.56–0.90 | same `kappa`, two-decimal / points rounding in the verbatim Meaning sentence | MATCH-rounded |
| B3 | $D_{\mathrm{corr}}$ 0.192 [0.147, 0.241]; JSON 0.1915 [0.1466, 0.2412] | `e5_results.json` `D_corr` | MATCH-rounded |
| B4 | Disclosure "19 points (95% CI 15–24, holding E3's classifications fixed)" | same `D_corr` in percentage points; qualifier from `E5_RESULTS.md` / Critic F2 | MATCH-rounded |
| B5 | 50 / 46 labelled; 4 U, all ctl | `n_labelled.sec` 50, `n_labelled.ctl` 46; `n_U.sec` 0, `n_U.ctl` 4 | MATCH |
| B6 | 9/96 disagreements, all classifier misses | `disagreements` length 9; 50+46=96; `E5_RESULTS.md` heading "9 of 96, all classifier=0, labeller=1"; adjudication `dis_detail` all `lab` 1, `clf` 0 | MATCH |
| B7 | Miss rates 11% vs 12%; table also 0.114 vs 0.118 | `per_arm.sec.fn` 0.113636…, `per_arm.ctl.fn` 0.117647…; `E5_RESULTS.md` FN 0.114 vs 0.118 and "11% vs 12%" | MATCH-rounded |
| B8 | 0 FP among 69 classifier positives; PPV 1.00, n 39 and 30 | `ppv_npv.ppv_sec` 1.0, `n_ppv_sec` 39, `ppv_ctl` 1.0, `n_ppv_ctl` 30; 39+30=69; `E5_RESULTS.md` F3 wording | MATCH |
| B9 | Adjudicator 7/9 with labeller, 0.78 [0.45, 0.94]; 2 with classifier; 9/9 controls | `e5_adjudication.json` `k_lab` 7, `sides_with_labeller` 0.777… [0.4526…, 0.9368…], `k_clf` 2, `k_ctrl` 9, `agreement_controls_n` 9 | MATCH-rounded on the interval |
| B10 | Arm guessed 88/100 (88%): 46/50 sec, 42/50 ctl | `e5_blinding.json` `guess.sec.k` 46 `n` 50, `guess.ctl.k` 42 `n` 50 | MATCH |
| B11 | Blinding CIs 0.92 [0.81, 0.97] and 0.84 [0.71, 0.92] (RESULTS; not all restated in the paper body) | `guess.sec.correct` 0.92 [0.8116…, 0.9685…], `guess.ctl.correct` 0.84 [0.7149…, 0.9166…] | MATCH-rounded (used in E5_RESULTS; paper uses 46/50, 42/50, 88%) |
| B12 | B 2000, seed 20261125, undefined draws 0/2000 | `e5_results.json` `undefined_draws` kappa 0, D_corr 0, B 2000; seed and "75 repos" from `E5_RESULTS.md` Bootstrap line (75 is not a field in `e5_results.json`) | MATCH (B, seed, undefined); 75 repos MATCH to RESULTS.md only |
| B13 | FN gap −0.004 (RESULTS table; paper uses 11% vs 12%) | `fn_gap` −0.00401069… | MATCH-rounded in RESULTS; not required as a new paper headline |
| B14 | Security NPV n=11 (limitations) | `ppv_npv.n_npv_sec` 11 | MATCH |
| B15 | 100 packets; rule (c) appeared once | `E5_RESULTS.md` Secondary "Classifier rules among the 100 packets: (a) 23, (b) 46, (c) 1, none 30"; limitations "Rule (c) … appeared once among the 100 packets" | MATCH (to RESULTS; not in `e5_results.json`) |
| B16 | 75 repositories | `E5_RESULTS.md` Bootstrap line only (not in `e5_results.json`) | MATCH to RESULTS.md; logged as JSON-absent, not a conflict |

## C. File:line / path cites used in the E5 prose

Paths `depth/E5_second_labeller/{PREREG.md,E5_RESULTS.md,out/e5_results.json,out/e5_blinding.json,out/e5_adjudication.json}` and `CRITIC_PLAN_REVIEW.md` exist on disk this pass. PREREG "section 5" is the decision rule cited in `E5_RESULTS.md` §Call. No E5 number in the living paper or addendum is unsupported.

## Tally

| Status | Items |
|---|---|
| MATCH (exact) | A1–A6, A9, B5–B6, B8, B10, B14–B15 |
| MATCH-rounded | A7, B1–B4, B7, B9, B11, B13 |
| LOGGED | rounding note 1; A8 sha history (8f04fcc6 → c280df9e); B12/B16 (75 repos in RESULTS.md only) |
| MISMATCH | 0 |
| UNSUPPORTED | 0 |

**Target met: 0 MISMATCH, 0 UNSUPPORTED.**


## C2 rerun (26 November 2026, 3:12 PM ET, America/New_York)

Pointers on living `PAPER.md` lines 174 and 391 now cite the REBUILT / RECOMPUTED JSONs and `E5_RESULTS.md`. A full re-check of the numbers on those lines and of the §4.10 E5 displays is in `paper/E5_C2_NUMBER_CHECK.md`. **Counts:** MATCH 36; LOGGED 13; MISMATCH 0. No paper number was changed. The historical rows above are unchanged.
