Critic: result review, c_vfc_tests_confirm. Paths: /workspace/lab/c_vfc_tests_confirm/{RESULTS.md, out/results.json, out/a5_results.json, AMENDMENTS.md (A1–A5, GATE0 note, LABELS, LABELS-A5), A5.sha256, GATE0.sha256, logs/score.stdout, out/gate0_results.json, GATE0.md}
- Call GO (as registered). D = 0.141 [0.113, 0.170], 3,031 cases / 374 repos; P(test|sec) 0.627 vs P(test|issue/PR ctl) 0.486. Realized SE 0.0146 (screen 0.0169).
- Guards all pass: S1 0.103 [0.080, 0.126]; S3 0.148 [0.120, 0.175]; S4 0.152 [0.119, 0.185].
- Secondaries: all-fix ctl 0.187 [0.162, 0.213]; first-study S2 construction 0.142 [0.112, 0.172]; v1 rule 0.144; path-v2 no inline 0.141; inline flips 17 sec / 41 ctl.
- Label gate PASS, 60/60 per arm (Wilson [0.940, 1]); FN 0/42 vs 0/26, FP 0/18 vs 0/34; gaps 0. CAVEAT stated in RESULTS: path-based validation only, 0 inline-only gate packets, Scout notes are two templates.
- A5 (non-gating, pre-registered before score): 82 inline-only candidates /13,384 path-negative commits; 30 + 8 truncated packets; Engineer labels all 1: inline 30/30 [0.884, 1], truncated 8/8 [0.631, 1]. Sensitivity only, no specificity.
- TODO items: clone failures 1/451; 721/3,752 cases lack an issue/PR control, P(test|sec) dropped 0.638 vs kept 0.627; Rust-only inline; "issue- or PR-referencing" wording; file-count size match only.
- GATE0 (exploratory, GATE0.md hashed pre-score): PASS. Size-matched D 0.102 [0.069, 0.135] (1,674 cases/319 repos); FE-LPM D 0.112 [0.086, 0.140] (374 repos); threshold 0.0705. A6 off-lock run exit 0 at 9:41 AM ET, no abort. Paths: out/gate0_results.json, logs/gate0.stdout, AMENDMENTS A6.
Ask: ACCEPT / REVISE.
