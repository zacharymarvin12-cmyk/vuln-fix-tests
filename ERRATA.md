# Errata and status notes

The public paper (`paper/PAPER.*`) is the reviewed paper v2 as frozen on 23 November 2026, with only licence, author and
banner text changed (`paper/RELEASE_EDITS.diff`). None of the notes below changes a registered number or call.

1. **Five text errors in the frozen RESULTS files** (not in the paper; the paper already uses the corrected values) are listed
   in `repro-bundle/ERRATA.md` and in the paper's errata appendix: the main-gate inline-only packet count (1 of 120, not 0;
   two places), the template-note split (67 + 51 + 2), the A5 lower bound (0.907, not 0.908) and the E1 upper bound (0.130,
   not 0.129). `repro-bundle/ERRATA.md` also records the E4 same-commit interval note and a reviewed wording fix.
2. **Addendum E5 postdates the frozen bundle.** It is shipped separately in `addendum-e5/` and was not folded into the
   paper. Its text is the reviewed addendum with only the banner line replaced by the licence line
   (`addendum-e5/RELEASE_EDITS.diff`; the reviewed text is kept as `addendum-e5/ADDENDUM_E5.reviewed.md`).
3. **E5 result files.** The addendum names `out/e5_results.json`, `e5_adjudication.json` and `e5_blinding.json` as the
   official number sources. The lab's rebuild notes of 26 November 2026 record those files as lost after a machine refresh. What is shipped instead: the hashed
   rebuild `E5_second_labeller/out/e5_results.REBUILT_20261126.json` (a re-score of the hashed key and labels; registered in
   `E5.sha256`), the two recomputed supplements in `E5_second_labeller/recompute_20261126/`, and the notes
   `REBUILD_20261126.md` and `recompute_20261126/C4_RECOMPUTE.md`. `addendum-e5/rescore_e5.py` re-derives all three from the
   shipped key, labels and frozen bundle and matches them exactly, and every addendum number matches them
   (`scripts/number_check/config_e5.json`: 0 MISMATCH).
4. **`repro-bundle/` keeps the bundle's own wording**, including role names of the lab's AI agents (for example "Critic"
   for the reviewing agent) and the "Review status" paragraph in the paper; the public paper keeps that paragraph too
   (only its "internal record" sentence was removed). "Critic", "Analyst", "Engineer" and "Writer" are AI agents of the lab.
