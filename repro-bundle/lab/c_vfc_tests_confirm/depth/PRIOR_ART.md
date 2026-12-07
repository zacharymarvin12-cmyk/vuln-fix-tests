# vfc DEPTH — prior art (Computer Systems, Fri Nov 20 2026, ~8:15 PM ET). INTERNAL ONLY.
Question: has anyone reported that security / vulnerability-fixing commits change test files in the same commit MORE (or less)
often than other (non-security) fix commits, within the same repos?

**Verdict: no such comparison found in 8 targeted searches** (WebSearch; Google Scholar is not reachable from the box, so arXiv,
ACM/USENIX and publisher pages were reached via WebSearch/WebFetch/curl). The closest work (a) compares security patches with
general bug fixes on size/complexity, not tests, or (b) reports test-file shares inside security commits only, with no
non-security comparison. Do not write "first"; write "not found in 8 targeted searches (Nov 20, 2026)".

## Searches run (all Nov 20, 2026 ET)
1. vulnerability fixing commits test files co-change empirical study security patches tests
2. "security patches" "test" empirical study regression tests added vulnerability fix commits arXiv
3. Li Paxson "A Large-Scale Empirical Study of Security Patches" security patches vs bug fixes
4. Vul4J vulnerability fix commits proportion include test cases proof of vulnerability tests
5. do developers add tests when fixing vulnerabilities empirical study "vulnerability-fixing commits" test changes proportion
6. security fix commits versus non-security bug fix commits test code modification comparison mining software repositories
7. security patches include test cases less often than non-security patches empirical ... 2023 2024
8. arXiv vulnerability fix commits "test files" "bug-fixing commits" comparison co-evolution production test code security
(+2 dataset searches: CVEfixes / MoreFixes, and the MoreFixes score threshold.)

## Sources actually opened (full text saved in prior_art/*.pdf|*.txt; full-text grep for "test" recorded per LESSONS rule 9)
| Source | URL | What it reports (relevant part) |
|---|---|---|
| Li & Paxson, "A Large-Scale Empirical Study of Security Patches" (CCS 2017; ;login: Spring 2018 summary) | https://files.usenix.org/s3fs-public/cdn/login_spring18_03_li.pdf | 4,080 security commits / 682 repos vs general bug fixes: security fixes are smaller (median 7 vs 16 LOC), more localized, fewer files/functions; ~7% incomplete, ~5% regressive. Test inclusion is **not** compared (grep "test": only permutation tests, follow-on "testing" commits, and a call for more testing). |
| Reis & Abreu, "A ground-truth dataset of real security patches" (arXiv 2110.09635) | https://arxiv.org/abs/2110.09635 | 8,057 security commits, 33,866 files: **19.99% of changed files are test files** (Table 3). Ships 110k non-security commits from the same projects, but reports **no** test-share comparison with them. |
| Wen et al., CleanVul (arXiv 2411.17274) | https://arxiv.org/pdf/2411.17274 | In manually reviewed VFCs, the non-vulnerability changes are mostly **test-related (41.2%)** and bug fixes (38.2%); motivates filtering test edits out of VFCs. No non-security comparison. |
| Fixseeker (arXiv 2503.20265) | https://arxiv.org/pdf/2503.20265 | 11,900 VFCs, 6 languages: "some commits include modifications to test files" — excluded from analysis. No rate, no comparison. |
| PatchEval (arXiv 2511.11019) | https://arxiv.org/pdf/2511.11019 | 1,000 CVEs (Go/JS/Python); cites prior work that vulnerability-exposing tests "often appear in the same or a nearby Git commit as the corresponding fix"; manual review for PoC tests. No rate vs non-security fixes. |
| Bui et al., Vul4J (MSR 2022) | https://cuong.buiquang.com/papers/msr22.pdf | 1,803 fix commits of 912 Java vulns (Project KB) → 79 reproducible with a PoV test (some PoV tests written by the authors). Selection criterion, not a rate of test co-change; no comparison. |
| Bhandari et al., CVEfixes (PROMISE 2021, arXiv 2107.08760) | https://arxiv.org/pdf/2107.08760 | Dataset paper (schema: commits, file_change with filename/old_path/new_path/diff). No test analysis. |
| MoreFixes data dictionary + env.sample (GitHub) | https://github.com/JafarAkhondali/Morefixes (raw Doc/DataDictionary.md, env.sample) | fixes.score: 1337 = direct reference, 1–240 = Prospector; tool default MIN_COMMIT_SCORE=65. |
| Vul4Py (arXiv 2608.00692) — search snippet only | https://arxiv.org/html/2608.00692 | Builds a benchmark from fixes "that add or modify test files" (selection, no rate). Not opened beyond the snippet. |
Seen in result lists, NOT opened (cannot be cited for content): "Unveiling the Characteristics and Impact of Security Patch
Evolution" (ASE 2024, doi 10.1145/3691620.3695488); "Exploring Security Commits in Python" (arXiv 2307.11853; downloaded, grep
shows it excludes "test case" commits from its non-security set, no test-share comparison); Is SATD Tested? (ESEM 2026, a
different change type: 12.5% of SATD-removal commits co-add tests — a useful non-security reference rate only).

## Implications for DEPTH
- The novelty claim is limited to "not found in 8 targeted searches". The closest neighbours are Li & Paxson (security vs bug-fix
  patch *size*) and Reis & Abreu (test-file share inside security commits only). A reviewer will cite both; E1 should report
  P(test|sec) and P(test|ctl) separately so they are comparable with Reis & Abreu's file-level 20% (a different unit: files, not commits).
- CleanVul / Fixseeker treat test edits in VFCs as noise to strip: our result is a direct, quantified version of that observation.
- Li & Paxson's "security fixes are smaller" is exactly the size confound GATE0 addressed (FE-LPM 0.112 survives).
