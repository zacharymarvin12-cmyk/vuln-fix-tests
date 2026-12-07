# ERRATA.md — text errors in RESULTS files, confirmatory paper v2

This file restates the five text errata listed in `repro/MATCH.md` (the 5 MISMATCH tokens) and in the errata appendix of `paper/PAPER.md`. The RESULTS files themselves were **not** silently edited. The paper body uses the corrected values.

Each item below was verified against `repro/MATCH.md` and `paper/NUMBER_CHECK.md` before this bundle was written. In MATCH.md they are listed as MISMATCH with an already-logged-erratum or NUMBER_CHECK conflict tag (C1, C6, C7); they are not unreproduced estimates. In NUMBER_CHECK.md they appear in the errata table as resolved (paper uses the corrected value).

| # | Where the error was printed | Erroneous text | Corrected value used in the paper | Confirmed in `repro/MATCH.md` | Confirmed in `paper/NUMBER_CHECK.md` |
|---|---|---|---|---|---|
| 1 | `RESULTS.md` §3 | "0 of the 120 gate packets were inline-only" | 1 of 120 was inline-only (L103, control arm; rule and label agree) | Yes. MISMATCH at RESULTS.md:39, token 0. MATCH text: already an erratum in paper/NUMBER_CHECK.md; no estimate changes. | Yes. Errata table row 1; also the notes-file / 1/120 discussion in the conflicts section. PAPER uses 1/120. |
| 2 | `RESULTS.md` §6 item 3 | "Main gate: 0 inline-only packets" | Same fact as item 1: 1 packet (L103) | Yes. Separate MISMATCH token at RESULTS.md:57, token 0. MATCH text: same over-statement as §3. | Yes. Errata table row 2. PAPER uses 1/120. |
| 3 | `RESULTS.md` §3 | "53" production-only (template) notes; all 120 notes are two templates (67 and 53) | 67 + 51 of those templates, and 2 other notes (L060, L103) | Yes. MISMATCH at RESULTS.md:39, token 53. MATCH text: logged as conflict C1 in paper/NUMBER_CHECK.md. | Yes. Conflict C1 and errata table row 3. PAPER uses 67 + 51 + 2. |
| 4 | `RESULTS.md` §4 | A5 overall Clopper–Pearson lower bound 0.908 | 0.907487… rounds half-up to 0.907 | Yes. MISMATCH at RESULTS.md:48, token 0.908. MATCH text: logged as C6; PAPER uses 0.907. | Yes. Conflict C6 and errata table row 4. PAPER uses 0.907. |
| 5 | `depth/E1_RESULTS.md` header | CI upper bound 0.129 | Registered `e1_results.json` hi is 0.1303, which rounds to 0.130 | Yes. MISMATCH at depth/E1_RESULTS.md:4, token 0.129. MATCH text: Critic's separate bootstrap recompute; registered hi 0.1303 → 0.130, reproduced exactly; already logged as C7. | Yes. Conflict C7 and errata table row 5. PAPER uses the official JSON interval [0.0416, 0.1303] and the rounded form 0.085 [0.042, 0.130], not 0.129. |

**Count note.** The packaging brief asked for "544 of 623" and described the fifth erratum as "whatever the fifth is in MATCH.md." Engineer’s `repro/MATCH.md` and `repro/REPRO.md` report **545 MATCH / 623** result tokens, with five MISMATCH tokens covering the five rows above (items 1 and 2 are the same L103 fact at two line numbers). The paper and this bundle use 545, not 544.

**Paper body.** The confirmatory gate text uses 1/120 (L103) and 67 + 51 + 2 notes. The A5 overall interval is [0.907, 1.000]. The official E1 interval is [0.0416, 0.1303], rounded 0.085 [0.042, 0.130].

## E4 same-commit check interval (not a RESULTS.md erratum; E4_RESULTS.md not silently edited)

`depth/E4_followup_window/E4_RESULTS.md` §2 describes the same-commit check as "equals the confirmatory" and prints $0.141$ $[0.112, 0.169]$. That interval is the half-up 3-decimal rounding of `e4_results.json` `sensitivities.y` $0.141015$ $[0.11190277, 0.16909180]$, from the E4 bootstrap with seed 20261122. The official confirmatory interval in `out/results.json` is $[0.1125, 0.1697]$, rounded $[0.113, 0.170]$, seed 20261119. The paper uses the E4 JSON for the E4 check and states that it is a re-estimate, not the official confirmatory interval. `E4_RESULTS.md` was not edited.

## Wording fix (not a RESULTS erratum) — PAPER.md:166, 22 November 2026, 10:19 PM ET

Critic approved a wording-only change. The Results paragraph that reports Critic's independent recompute of the primary no longer says that $[0.113, 0.169]$ and SE 0.0141 were "matching the official interval $[0.113, 0.170]$ and official standard error 0.0146 to the reported precision." It now says they are "close to the official interval $[0.113, 0.170]$ and official standard error 0.0146 (different seed and $B = 1000$)." No numbers were changed. Applied to `paper/PAPER.md`, `paper/PAPER.tex`, and the bundle copies; PDF rebuilt under `nice -n 19`.
