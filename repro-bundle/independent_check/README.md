# independent_check/ — Analyst's independent number check (#18), 22 Nov 2026 (America/New_York)

This folder is new and is not part of MANIFEST.sha256 (that covers `lab/`, `tools/`, `provenance/` and `requirements.lock`), so it changes no shipped file.
```
./run_all.sh --out-dir ./out_rerun                                                       # regenerate the outputs first
.venv/bin/python independent_check/indep_number_check.py --outputs ./out_rerun           # -> INDEP_NUMBER_CHECK.md + indep_number_check.csv
.venv/bin/python independent_check/mutation_test.py independent_check/indep_number_check.py . ./out_rerun <workdir> 300   # positive control
#   (mutation_test expects <workdir>/base/indep_number_check.csv from a prior run)
```
The rules R0–R9 are listed in the script's docstring. There are no hard-coded statuses, and it does not use check_numbers.py, NUMBER_CHECK.md, check_match.py or match.json.
The shipped 22 Nov 2026 7:19 PM ET report was run on the pre-wording-fix PAPER.md (1,701 tokens, 531 UNMAPPABLE).
Re-run 23 November 2026, 9:19 AM ET (America/New_York) by `indep_number_check.py` on the current canonical PAPER.md
(sha256 `12ece74fe7156d987f9a992ccec4b9f1d66e41246374d9987863f945d9dd46fe`), same outputs directory:
- **1,170/1,170 MATCH over checkable tokens, 0 MISMATCH, 532 UNMAPPABLE of 1,702 tokens.** The extra token is the second `$B = 1000$` on PAPER.md:166; the MATCH count is unchanged.
- Medium confidence: 54% of those MATCH tokens are bare-value R6 matches (627/1,170 = 279 exact integer + 240 scalar + 108 percent/points); mutation catch 80% (`MUTATION_TEST.md`: 194/242 flagged). Treat as “no mismatches found”, not “every number verified”.
