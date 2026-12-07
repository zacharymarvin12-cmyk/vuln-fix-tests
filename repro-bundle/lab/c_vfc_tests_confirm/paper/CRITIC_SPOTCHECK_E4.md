# Critic spot-check: paper v2, E4 sections (3.12, 4.9, Discussion, §8(a), Repro) — 2026-11-22 2:11 PM ET
PAPER.md sha256 f161de587201… (this tree only). Verdict: CLEAR WITH 3 WORDING FIXES (no number changes).

Verified against out/e4_results.json: w7 0.1168 [0.0923,0.1409], rates 0.802/0.685; D_BG 0.1343 [0.1010,0.1679]; S1/S3/S4, any-author 0.0236 [0.0104,0.0371] (0.897/0.874), w3, w14, next5, ybg_multi, flip, linked, per-arm y0 (0.469/0.339, 0.402/0.302; n 1131/6505), dilution 0.0829 (c 0.412), same-commit re-estimate 0.1410 [0.1119,0.1691]. Safe line verbatim. S3 post-hoc disclosed and kept out of the call. Re-estimate labelled correctly; E4_RESULTS 'equals' erratum is fine as logged.

Fixes:
1. §8 limitation bullet: "the any-author window saturates at 0.024 [0.010, 0.037]" -> "the any-author window saturates (rates 0.897 vs 0.874; difference 0.024 [0.010, 0.037])". Saturation is the rates, not the difference.
2. Discussion: "is not only an artefact of tests landing in a later same-author commit" -> "is not explained by tests landing in a same-author commit within 7 days". The current wording implies it is partly such an artefact.
3. 4.9: "registered no-catch-up dilution line 0.0829" -> "registered equal-capture dilution line 0.0829". D·(1−c) assumes both arms catch up at the same rate; it is not a no-catch-up line. The parenthetical can stay as is.
