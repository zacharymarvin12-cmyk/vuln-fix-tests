# REFERENCES_CHECK.md — c_vfc_tests_confirm paper v2

Internal packaging check. Every bibliography URL or DOI in `references.bib` was re-opened on **22 November 2026, 11:09–11:10 AM ET (America/New_York)** with `curl -sIL` (User-Agent: lab-reference-check/1.0, 30 s timeout). Status is the HTTP status chain from that request. An entry is **opened** if a listed URL or DOI resolved to a final HTTP 200. An entry is **blocked** if every listed locator failed to return 200, or if a listed DOI/URL returned 403.

A WebFetch retry of the blocked ACM DOI `10.1145/3663533.3664036` timed out the same morning and is also recorded as not opened.

| Key | URL or DOI opened this check | HTTP status chain (`curl -sIL`) | Final | Status | Notes |
|---|---|---|---|---|---|
| li2017patches | URL https://www.icir.org/vern/papers/patch-study.ccs17.pdf | 200 | 200 | opened | Author PDF opened. The bibliographic DOI https://doi.org/10.1145/3133956.3134072 redirected (302) to https://dl.acm.org/doi/10.1145/3133956.3134072 and returned **403** (ACM/Cloudflare blocked). |
| hanna2026hotfix | https://arxiv.org/abs/2604.26892 | 200 | 200 | opened | No DOI in the bib entry. |
| zhang2026onesinotenough | URL https://arxiv.org/abs/2609.07224 | 200 | 200 | opened | arXiv abstract opened. The bibliographic DOI https://doi.org/10.1145/3832783.3837455 redirected (302) to https://dl.acm.org/doi/10.1145/3832783.3837455 and returned **403** (ACM/Cloudflare blocked). |
| almeida2025vfc | https://doi.org/10.5753/jbcs.2025.4675 | 302, 200 | 200 | opened | Redirected to https://journals-sol.sbc.org.br/index.php/jbcs/article/view/4675. |
| osvdata | https://google.github.io/osv.dev/data/ | 200 | 200 | opened | `howpublished` URL in the bib entry; no DOI. |
| akhoundali2024morefixes | https://doi.org/10.1145/3663533.3664036 | 302, 403 | 403 | **blocked / not opened** | Only locator in the bib is this ACM DOI, which redirected to https://dl.acm.org/doi/10.1145/3663533.3664036 and returned **403**. A WebFetch of the same DOI timed out. The landing page was not opened this check. |
| morefixesv4 | URL https://zenodo.org/records/20776007 | 200 | 200 | opened | Record page opened. DOI https://doi.org/10.5281/zenodo.20776007 also opened: 302, 302, 200, landing at the same record URL. |
| morefixesdict | https://github.com/JafarAkhondali/Morefixes | 200 | 200 | opened | `howpublished` URL; no DOI. |
| reis2021patches | https://arxiv.org/abs/2110.09635 | 200 | 200 | opened | |
| li2025cleanvul | https://arxiv.org/pdf/2411.17274 | 200 | 200 | opened | |
| cheng2025fixseeker | https://arxiv.org/pdf/2503.20265 | 200 | 200 | opened | |
| wei2025patcheval | https://arxiv.org/pdf/2511.11019 | 200 | 200 | opened | |
| bui2022vul4j | https://cuong.buiquang.com/papers/msr22.pdf | 200 | 200 | opened | |
| bhandari2021cvefixes | https://arxiv.org/pdf/2107.08760 | 200 | 200 | opened | |

**Summary.** 14 bib entries. 13 opened this check (final HTTP 200 on at least one listed URL or DOI). **1 blocked and not opened: `akhoundali2024morefixes` (ACM DOI 10.1145/3663533.3664036, HTTP 403).** Two further ACM DOIs (`li2017patches`, `zhang2026onesinotenough`) also returned 403, but each entry also has a non-ACM URL that opened 200.

