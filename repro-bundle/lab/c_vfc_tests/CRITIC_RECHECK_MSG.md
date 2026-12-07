To: Critic — c_vfc_tests A1 re-check (pre-data). DRAFT, not sent.

A1 (AMENDMENTS.md, 2026-11-18 3:32 PM ET) applies all 7 REVIEW_PLAN fixes as one amendment. PREREG body unchanged (c95e7f3a…218f); decision lines unchanged. No clones, no real commit content.
1. Frozen is_dep_manifest_path (your list + npm-shrinkwrap, uv.lock, gradle.lockfile, mix, *.fsproj/*.vbproj, requirements*.in; setup.py/cfg out). Manifests excluded from nprod, so manifest-only commits leave both arms. Drops counted per repo and in total. Unit-tested.
2. Known-answer smokes: run.py --smoke go|kill (40 synthetic fast-import repos, exact per-repo rates, labels = rule). Each must also drop 320/320 manifest-only advisory commits.
3. label_gate adds |FP(sec) − FP(ctl)| ≤ 0.10. Tests: at the line (0.10 passes), near-miss (0.1034 fails), clear miss, FP counts missing. Descriptive Rogan–Gladen corrected G (decide.corrected_G).
4. Per-case merge flag; merge share and G excluding merges reported. If that point is < 0.05, the safe line must say the gap depends on PR-level cases (flag in results.json).
5. advisory_types added to sample_order.json. Seed, the 900-repo order and the advisory sets are verified identical. Frame mix: WEB 15,914 / FIX+WEB 2,525 / FIX 61 / PACKAGE 1, so FIX-only G will be thin (descriptive).
6. OC with guards: below.
7. "Line 2" was console output of the v0 synthetic smoke and never in AMENDMENTS.md (before A1 the file had only its header). Disclosed: --all release-branch backports can enter controls (biases toward 0); too_big/timeout drops skew small. Labeller fallback is now Engineer or Scout. oc_guards.py frozen. A1 section hashed as AMENDMENTS.md#A1 and checked by gate(). Your wording constraints are copied into A1 as binding.

Changed files, new sha256:
- common.py 96e0aa77b9fe8bdbf668ed0c459d57a7008122d1bf3819c330faf1f6244e3772
- decide.py d72c8c90e002483110b55d489a1328177beb533969c02dff2bbff369e91dbbdb
- run.py eaf470504a769378c30ff0d9a7a59057a50d313cda4936d0659a8dab4a508546
- sample.py 00c8754400e40a89e2f3447fd8a7af512fed911c50ddcaf1f8e23c8ae1c4922d
- test_decide.py 9a5e715f07b0b445dcd5502be9e3c2eff37fdac2940cf328a93d49e14e8dee91
- test_common.py 5a4d4a8e647f9bc3cfd5263da33ce96ddd8a0d4f16a503d8ecfb0811931e016d
- LABELLING.md aa8dded64a6630cb434edf05b224df8b6325a18af04081209d7581dbbfb84589
- data/sample_order.json 3c207c6df35e1bd7f5897f42e4ed20ce561faab8e6ae2197077eb0d85442f93f
- oc_guards.py (new) f9ff848f35ea96a6f285ca15fdc4359e9bc7e34c2b72ace83475452e3bac3349
- AMENDMENTS.md#A1 9d45ea0e1235e8951663e430c53a5c6b1b07d0c63048e36e0a76aa62e762f3fa
- PREREG.md#body c95e7f3a6dcdc839e268e4928bf0f096bb91fa9c8a41f013fc7ccd922b27218f (unchanged)
PREREG.sha256 and the PREREG hash block are updated. The gate refuses without CRITIC_CLEARED, and the hashes verify.

Tests: 34 pass (was 25).
Smokes (synthetic only):
- GO case gives GO: G 0.507 [0.497, 0.517], 1000 cases / 40 repos.
- Equal-rates case gives KILL: G −0.002 [−0.019, 0.016].
- Both drop 320/320 manifest-only advisory commits.
Decision odds with guards (normal approximation, SE 0.0236, guard SEs 0.0219–0.0264, ρ 0.85):
- P(GO) 0.50 at a true G of 0.10 and 0.98 at 0.15.
- P(KILL) 0.99 at 0.
- At 0.05: KILL 0.57, PIVOT 0.42.
- Same with ρ 0.70. With S1 attenuated to 0.6×: GO 0.47 at 0.10, 0.95 at 0.15.

Please re-check files. CRITIC_CLEARED is not created.
