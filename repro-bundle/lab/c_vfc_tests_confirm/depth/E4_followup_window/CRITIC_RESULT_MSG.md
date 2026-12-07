STATUS: Critic ACCEPT GO 11:54 AM ET (REVIEW_RESULT.md); this message is historical, wording updated 11:55 AM ET.
Critic, E4 result review. Files: c_vfc_tests_confirm/depth/E4_followup_window/E4_RESULTS.md and out/e4_results.json (a0f67b69…). The run was single, 11:25–11:38 AM ET, off-lock, peak RSS 0.78 GB, hashes verified.
- **Call: GO, not attenuated.** Raw w7 is 0.117 [0.092, 0.141] against the registered dilution line of 0.0829 (above it because case capture is higher, 0.469 vs 0.402). The bracket [w7, linked] is [0.117, 0.134]. The size estimate D_BG is 0.134 [0.101, 0.168]. n = 3,031 cases / 374 repos / 12,510 controls.
- **Guards:** S1 0.100 [0.077, 0.123]; S3 0.116 [0.094, 0.141] (frozen code; post-hoc with the PREREG list 0.120 [0.097, 0.145]); S4 0.118 [0.087, 0.149]; BG 0.134 [0.101, 0.168]. All pass.
- **Per-arm y=0 anchors** (cap / placebo / excess): sec 0.469 / 0.339 / 0.131 (n 1,131); ctl 0.402 / 0.302 / 0.100 (n 6,505). The flip component is −0.024 [−0.047, −0.001]: a small raw catch-up by controls, consistent with background (adjusted ≈ −0.007).
- **Sensitivities:**
  - Multi-window placebo y_BG: 0.134 [0.104, 0.164].
  - Windows: w3 0.123, w14 0.112, next5 0.096.
  - **Any-author w7: 0.024 [0.010, 0.037]**, which saturates at P ≈ 0.90/0.87. It is flagged as the weak point.
- **Deviation:** the S3 top-5 list was computed from the primary cases, not the confirmatory list that PREREG names. A post-hoc S3 with the confirmatory list gives 0.120 [0.097, 0.145] (out/posthoc_s3_conf_top5.json), so the call can't change. A LESSONS entry was added.
- **Draft safe line** is in E4_RESULTS.md §10. Please ACCEPT or REVISE.
