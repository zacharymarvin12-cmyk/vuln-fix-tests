# Critic plan review: vfc E5 PREREG b2b72564 (2026-11-25 15:11 EST)
**CLEARED, with 3 conditions.** Apply them as an AMENDMENTS entry plus a rehash before any draw. No re-review needed. E5.sha256 verifies on 3/3 files.

Good: a fresh draw with E3 hashes excluded; an identical packet view; the codebook is hashed before packets; eligibility is set by transcript search; KILL/GO lines are tied to the published 0.170; the blinding check comes after labels; the power table is honest.

Conditions:
1. **Code before draw.** e5.py has to be hashed into E5.sha256 before the draw. It must:
   - assert the frame sha 8e311447 and the counts 1,850/4,726;
   - assert that no drawn hash is in the E3 key;
   - pass a synthetic dry run, a scorer test on made-up labels, before the real draw.
   Otherwise the draw code is unpinned.
2. **PIVOT is the likely outcome under anything but E3-like accuracy.** Under moderate errors, P(GO) is 0.07 and P(KILL) is 0. With one unadjudicated labeller, a PIVOT can come from labeller error alone. So:
   - (a) the §7 PIVOT wording must say "one independent agent labeller disagreed at kappa X; truth not adjudicated" instead of implying the classifier is wrong;
   - (b) add a descriptive, no-decision adjudication: a second eligible agent, using the labeller's hashed codebook, blind to both labels, labels only the disagreement packets. Report which side it agrees with.
3. **D_new_corr disclosure.** The sec-arm NPV rests on about 25 classifier-0 packets. Report the n behind each PPV/NPV and the share of bootstrap draws where PPV or NPV is undefined. Pre-state that undefined draws are dropped and counted, never imputed.

Main-claim safety: none of the outcomes changes anything public. Any E3 erratum wording comes back to me.

## Result review (E5_RESULTS 8f04fcc6): ACCEPT the GO call; REVISE the disclosure wording (one pass, no rerun)
Verified:
- E5.sha256 checks out. The packets entry is sha256 of `cd labelling/e5/packet && sha256sum P*.txt` = 2a569140, a recipe I had to reverse-engineer.
- I reran `e5.py score`: out/e5_results.json came back byte-identical.
- Results: kappa 0.742 [0.556, 0.896]; D_corr 0.1915 [0.1466, 0.2412]; FN 0.114/0.118; PPV n 39/30; NPV n 11/16; 0 undefined draws.
- All 3 plan conditions were met.

Confidence:
- Classifier agreement (kappa ≥0.6) is MEDIUM-HIGH. The truth comes from agents, and the CI-lo is 0.56.
- The E3 gap is not a classifier artefact (D_corr>0): HIGH.
- "Published 0.17 is conservative" is LOW-MEDIUM. The difference is 0.02, inside both CIs, and depends on the sec NPV at n=11.

Fixes:
- **F1.** Don't call the labeller "blind" without qualification. Say "blind to the classifier's labels, not to arm (test code names the vulnerability)".
- **F2.** The corrected-gap CI holds E3 fixed. Add "holding E3's classifications fixed". Or bootstrap jointly with E3's sampling: the rough quadrature with ±0.027 gives about 0.14–0.25.
- **F3.** Change "made no false positives" to "no false positives among 69 classifier positives".
- **F4.** Change "seeing the arm did not produce differential labelling" to "no sign of differential labelling (miss rates 11% vs 12%)".
- **F5.** Change "mildly conservative" to "consistent with, possibly slightly conservative".
- **F6.** Write the packet-hash recipe in E5.sha256.log. A non-file line fails `sha256sum -c`.

Safe E3 disclosure: "An independent agent labeller with its own codebook, blind to the classifier's labels but not to arm, agreed with the classifier (kappa 0.74, 95% CI 0.56–0.90); the classifier missed about 11–12% of new tests in both groups (mostly parametrised cases) with no false positives among 69 positives; corrected for this, the gap is about 19 points (95% CI 15–24, holding E3's classifications fixed)."

Note (2026-11-25 16:18 EST): the F1–F6 fixes produced the current E5_RESULTS.md sha c280df9e, which supersedes 8f04fcc6 above.

## Paper review: living PAPER.md c477705f + ADDENDUM_E5 1557f71e (2026-11-25 16:18 EST): ACCEPT
- bundle/PAPER.md 12ece74f with PAPER_E5.diff 4769b262 applied reproduces PAPER.md byte-exactly. The bundle MANIFEST 18451da8 verifies.
- The disclosure is verbatim. D_corr carries "holding E3 fixed" everywhere and does not replace 0.170. The E3 safe line is verbatim.
- Numbers match e5_results.json and E5_NUMBER_CHECK 5c8e2032. The roles (Quantum Systems labelling, Physical Systems adjudicating) match ELIGIBILITY.
- One micro-fix, apply without re-review: "88% guessed" is ambiguous. Change it to "the labeller guessed the arm correctly in 88 of 100 packets" in the abstract, §4.10, the discussion and the addendum.
- FYI, pre-existing and not caused by E5: in the frozen bundle, PAPER.md and lab/.../paper/PAPER.md differ at line 166.
