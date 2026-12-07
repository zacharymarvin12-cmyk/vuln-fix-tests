# ADDENDUM E5 — second labeller (outside the frozen bundle)

**INTERNAL ONLY.** Not for posting, submission, or circulation outside the laboratory. Code licence: TBD (pending user approval).

**This addendum postdates the frozen bundle.** It is a living-tree document under `c_vfc_tests_confirm/paper/`. It is **not** part of the 23 November 2026 frozen bundle at `c_vfc_tests_confirm/paper/bundle/` (`MANIFEST.sha256` sha `18451da8d8fd2799356d7350e6063186770bb9826a084dd11a75693207a3119d`, abbreviated 18451da8…119d; frozen 23 November 2026, 2:06 PM ET). That bundle was not edited for E5. The same E5 text was also folded into the living `paper/PAPER.md` (see `paper/PAPER_E5.diff`).

**Source of truth.** `depth/E5_second_labeller/E5_RESULTS.md` (sha256 `c280df9eee8e9f64b3af664622220dfb06b6a1b4df5f52c197f26152a271d826`). Official numbers: `depth/E5_second_labeller/out/e5_results.json` (preferred where an MD report and a JSON field disagree). Critic result review: ACCEPT GO, with wording fixes F1–F6 applied (`depth/E5_second_labeller/CRITIC_PLAN_REVIEW.md`, result-review section, 25 November 2026). No new analyses and no amendments to registered numbers are made here.

## The E3 safe line stands

The registered E3 estimate remains $D_{\mathrm{new}} = 0.170$ $[0.143, 0.196]$ (JSON $0.1696$ $[0.1433, 0.1964]$). The E3 GO and its safe line stand. The line is, verbatim:

> added a new test about 17 points more often (48% vs 32%; 95% CI 14–20 points)

$D_{\mathrm{corr}}$ below is a corrected sensitivity that **holds E3's classifications fixed**. It does not replace that registered estimate.

## Disclosure (verbatim from `E5_RESULTS.md`, Meaning)

> An independent agent labeller, writing its own codebook and blind to the classifier's labels (not to arm), agreed with the classifier (kappa 0.74, 95% CI 0.56–0.90). The classifier missed about 11–12% of new tests in both groups, mostly parametrised cases, and made no false positives among 69 classifier positives. Corrected for this, the gap is 19 points (95% CI 15–24, holding E3's classifications fixed).

Since the corrected gap is above the published 0.170, the published estimate is consistent with, and possibly slightly conservative relative to, the corrected one (Critic F5; `E5_RESULTS.md`).

## Official E5 call and key numbers

Call: **GO** (pre-registered rule, section 5). Bootstrap: repository-cluster (75 repositories), $B = 2000$, seed 20261125; undefined draws 0 of 2000.

| Quantity | Display (as in `E5_RESULTS.md`) | JSON field (preferred) |
|---|---|---|
| Kappa, labeller vs classifier | 0.742 [0.556, 0.896] | `kappa` 0.741935… [0.556139…, 0.895532…] |
| $D_{\mathrm{corr}}$ (E3 classifications held fixed) | 0.192 [0.147, 0.241] | `D_corr` 0.191538… [0.146562…, 0.241163…] |
| Labelled n (sec / ctl) | 50 / 46 (4 U, all ctl) | `n_labelled`, `n_U` |
| Disagreements | 9/96, all classifier misses | `disagreements` (9 ids); 50+46 labelled |
| Miss rates by arm | 11% vs 12% | `per_arm.sec.fn` 0.1136, `per_arm.ctl.fn` 0.1176 |
| False positives among classifier positives | 0 of 69 | `ppv_sec`/`ppv_ctl` $=1.00$; $n$ 39+30 |
| Adjudicator sided with the labeller | 7/9 (0.78 [0.45, 0.94]) | `e5_adjudication.json` `k_lab` 7, `sides_with_labeller` |
| Arm guessed correctly (packets) | 88/100 | `e5_blinding.json` `guess.sec.k` 46, `guess.ctl.k` 42 |

## Limitation that must travel with this result

Arm blinding was weak: the labeller guessed the arm correctly in 88 of 100 packets. The labeller was blind to the classifier's labels, not to arm: the test code itself names the vulnerability. `E5_RESULTS.md` Limitations: "Blinding to arm failed at the packet level, as in E3. The test code itself names the vulnerability. Disclose this." Other recorded limits: only the 9 disagreements were adjudicated, by one second agent; $D_{\mathrm{corr}}$ CIs hold E3 classifications fixed and use security-arm NPV $n=11$; rule (c) (inline Rust) appeared once among the 100 packets and remains unvalidated.

Number map: `paper/E5_NUMBER_CHECK.md`.
