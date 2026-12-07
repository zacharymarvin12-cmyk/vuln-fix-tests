# vfc DEPTH — AMENDMENTS (append-only; each entry timestamped ET; operational only unless stated; never edit earlier entries)

## A1 — Fri Nov 20 2026 8:21 PM ET (reporting-only; Critic REVIEW_PLAN.md E1-a/b/c; before any E1 clone/extract/score)
- Hashes frozen in DEPTH_PLAN.sha256 (sha256 of that file: 27946ceea666f0812efaffb5d762afb71424f6df5095334c12b4251673843b6f). CRITIC_CLEARED_E1 present. No frozen file is changed by this entry.
- New reporting script e1_report.py (sha256 adc1d54e6216aa4603ab04a27d77e90c87cc140892294b441b5057aa06bb6809) and its test
  test_e1_report.py (sha256 139561a7f4e185ee9fcb7ff842e8f60c2e80fc9254381c4f29517faefce7ea1e; 8 tests pass). It never changes the call:
  - E1-a: a KILL is reported as KILL-null (CI-lo <= 0) or KILL-attenuated (CI-lo > 0 and D < 0.0705), each with its own safe line
    (attenuated: the direction replicated, the size did not; null: the gap did not replicate externally).
  - E1-b: outcome-blind, tree-only check (git ls-tree -r HEAD) of whether rule v2 finds >= 1 test path in each cloned repo's HEAD
    tree, split C/C++ (MoreFixes repo_language C or C++) vs other. Descriptive; no rescue.
  - E1-c: S5's realized n (cases, repos), SE = CI width / 3.92, and share of primary cases.
- Operational: each phase runs in its own session (setsid) so the in-process watchdog's process-group kill cannot hit the chain;
  the chain (run_e1_chain.sh) runs clone -> e1_report --headtree -> extract -> score -> e1_report --report, backs up after each
  output, and writes logs/e1_done.txt. Off cpu.lock (<= 1 core; RSS expected <= 1.2 GB); on a watchdog abort the phase is rerun
  once under cpu.lock (flock on a read-only fd), never off-lock again.
- ../backup.sh (not frozen) excludes depth/repos and depth/data/raw (raw dump re-downloadable, md5 in DEPTH_PLAN.md).

## A2 — Fri Nov 20 2026 8:34 PM ET (operational)
- First clone attempt crashed at 8:21:54 PM ET after 27 OK repos (0 failures): run.du raced on a vanishing git lock file
  (vim__vim.git/refs/tags/*.lock), the same bug as confirmatory run 1 (AMENDMENTS there). The partial vim__vim.git was deleted;
  the 27 complete clones are kept and skipped (clone() follows the frozen order unchanged).
- Clone phase now runs via e1_clone_nolock.py (sha256 2d0efe2e6caaf5f243b02e016234219a2b04d1c77520759abda05bb91e2848d7): frozen e1.gate() + e1.clone() unchanged, run.du patched to skip vanished
  files, same watchdog. No change to sample, order, limits, estimand or rule. Chain relaunched.

## A3 — Fri Nov 20 2026 9:05 PM ET (operational, E2)
- E2 cleared by Critic in REVIEW_PLAN.md (E2 CLEAR); no CRITIC_CLEARED_E2 marker exists (not required by any gate; noted).
  DEPTH_PLAN.sha256 verified OK before the run.
- E2 runner e2.py (sha256 86ec15ccc6c5c5849a4147cc623460db37e451b1ec59943d1168e2ad485c5ea5) written now: implements the registered E2 procedure (cells, minimums,
  per-cell and LOO repo-cluster bootstrap B=2000 seed 20261119, Holm, Cochran Q) and calls frozen decide_depth.e2_decide.
  Confirmatory "Other" = NuGet + RubyGems + crates.io as registered; E1 cells by MoreFixes repo_language family (C/C++, PHP,
  Java/Kotlin, Python, JS/TS, Go, Other incl. missing language). Existing data only; no clones. Off-lock, nice 19, watchdog.

## A4 — Sat Nov 21 2026 8:21 AM ET (E3 phase E3-1; operational / preparation; E3.sha256 NOT written)
- Written: e3.py (sha256 cce803222d09dfade34caeeaab619b061ebc06fd4ddfd7143fffde7b72d3d50d), test_e3.py (d70fc2686c38849df74177ab7c77aaed240caa56aa7902fa02897803395344ae; 85 tests pass),
  E3_LABEL_INSTRUCTIONS.md (42f8b68fb0afe49d630a110487ea8164e60bbda9103fa5efad3503a46acd6417); implementation notes appended to E3_PLAN.md.
- Blind packets: labelling/e3/packet/P001–P100 (50 sec + 50 ctl, seed 20261121); sealed key out/e3_key.SEALED.json sha256
  f1541d680d0ff4d2ffd16af99cff95ecc308f7b85896827d6196fd965898c37b. No E3 result, D_new or classifier rate on real data computed or viewed.
- DEPTH_PLAN.sha256 files untouched.
- Correction (08:17 AM ET): A4's heading time should read ~8:17 AM ET (clock read from box UTC); content unchanged.
## E3 HASH (2026-11-21 08:19 AM ET): CRITIC_CLEARED_E3 present (code check CLEAR 8:19 AM ET); E3.sha256 written, sha256 a62ff147c7a9d9ac…; e3.gate() OK. Packets to Scout next.

## LABELS-E3 — Sat Nov 21 2026 08:26 AM ET
- Scout's labels delivered 8:25 AM ET: labelling/e3/labels.csv, 100 rows (70 ones, 30 zeros), sha256 f883d9229c4c660d5179dbc443c2f5e17c8fef11311a053205b49d73123ee725 (verified).
  Scout flags: UNCERTAIN (all labelled 1) P007, P048, P056; 'parameter-row' rule (new table row = 0) on P001, P018, P028, P030, P042, P060, P062.
  Scout reports opening nothing under out/ or SEALED. Labels used as delivered; no relabelling. Frozen files untouched; e3.gate() OK.
- Next: e3.py --classify then --score (off-lock, nice 19, watchdog), chain run_e3_chain.sh -> logs/e3_done.txt.

## E3 RESULTS — Sat Nov 21 2026 08:34 AM ET
- e3.py --classify/--score ran via run_e3_chain.sh (off-lock, nice 19, watchdog; 144 s; peak RSS 0.12 GB). Call GO (frozen e3_decide). Gate PASS.
- Post-hoc descriptive disclosure script e3_disclose.py (sha256 3f718ea25d92eafe…) -> out/e3_disclosures.json; not registered, does not affect the call.
- E3_RESULTS.md written. Frozen files untouched.

## E4 HASH — Sun Nov 22 2026 11:11 AM ET (new extension E4, follow-up test window; no E1–E3 file changed)
- Assigned by Lead Innovator 11:05 AM ET. Screen: E4_followup_window/SCREEN.md (option (a); power PASS, MDE 0.041 vs plausible 0.103, ratio 0.40).
- E4_followup_window/PREREG.md sha256 cd1c2824e81bb447a86da4e4176d225914a95b335f47ead6adf89fd3ab2595dc; E4.sha256 (11 entries: PREREG, e4.py, e4_decide.py, tests, watchdog, run_e4_chain.sh, pinned matched.json/results.json/common_confirm.py/_lib/stats.py) sha256 6054dfa37a6875e307d330ace0e73fcfc606277d7dbdadaf59af15d8fc17ee38. 22 tests pass.
- No E4 outcome computed. Next: gate zero only (e4.py --gate0; pooled over arms). Main run refuses without CRITIC_CLEARED_E4 (not created).

## E4 GATE0 — Sun Nov 22 2026 11:20 AM ET (operational; pooled over arms, not the outcome)
- e4.py --gate0 ran once 11:14–11:20 AM ET (333 s; off-lock, nice 19, watchdog peak RSS 0.755 GB; GIT_NO_LAZY_FETCH=1). out/e4_gate0.json sha256 ce09b2468ddfd9ec69642f99337cf6eabf497479441f5dc4c99a1a08f5803e2d.
- Coverage 1.000 (15,541 anchors). y=0 anchors 7,636 / 353 repos: capture 0.412 vs placebo 0.307; excess 0.105 [0.085, 0.127]; gate PASS. False-capture share 0.75; linked share 0.14 (reported, non-gating).
- E4.sha256 re-verified after the run (all OK). CRITIC_CLEARED_E4 not created; run_e4_chain.sh refused (exit 2). CRITIC_REQUEST.md written for the plan review.

## A-E4-1 — Sun Nov 22 2026 11:24 AM ET (Critic CLEAR WITH CHANGES, E4_followup_window/REVIEW_PLAN.md, ruled 11:22 AM ET; applied before any outcome)
- (1) BG formula: per-anchor y_BG = y + (1−y)(cap_real − placebo), D_BG = mean_i[y_BG(case) − mean_j y_BG(ctl)]; replaces D(y_E4 − placebo). Guard rule unchanged (point ≥ 0.015, CI-lo > 0). D_BG = magnitude estimate.
- (2) Dilution expectation registered: c = 0.41199580932425356 (pooled capture_real among 7,636 y=0 anchors, out/e4_gate0.json sha256 ce09b246…3e2d), D = 0.141 (out/results.json) → D·(1−c) = 0.08290859. 'attenuated' (< 0.0705) now applies to D_BG, not raw w7; raw w7 reported next to 0.0829.
- (3) Descriptive per-arm cap_real / placebo / excess among y=0 anchors (per_arm_y0). (4) Non-gating multi-window placebo sensitivity (−30/−60/−90 d, ybg_multi). (5) Fixture: y=1 anchor → y_BG = 1 regardless of placebo.
- Ruling recorded: raw w7 stays the KILL primary (CI-lo ≤ 0 → KILL); w7_linked not promoted; D_E4 reported as bracket [w7, w7_linked].
- Files changed: PREREG.md, e4.py, e4_decide.py, test_e4.py, test_e4_decide.py (watchdog.py, run_e4_chain.sh, pinned inputs unchanged). 26 tests pass.
- PREREG.md sha256 3d84c9d40ae8700fe70a194800eb53aa2aad09306685cb86173937cac449d288; E4.sha256 re-written (11 entries, all verify) sha256 13f825224ece8b9fba255ca87e1cac61546c876b2186f9cf742f0641d528682b. Diff vs the 20261122-1120 backup: E4_followup_window/E4_A1.diff sha256 1e8cc7a7b14d2f8ae01a2f610e8db6d4c0b5f4f7e9747318c740601a686fd77a.
- Gate zero not re-run (gate0 path unchanged); no outcome computed; CRITIC_CLEARED_E4 not created. Note: REVIEW_PLAN.md header reads "~11:35 AM ET"; the ruling was relayed at 11:22 AM ET.

## E4 RESULTS — Sun Nov 22 2026 11:53 AM ET
- run_e4_chain.sh ran once 11:25:08–11:37:52 AM ET (off-lock, nice 19, watchdog peak RSS 0.775 GB). Frozen e4_decide: GO (D_E4 0.1168 CI-lo 0.0923; all guards pass; attenuated False, D_BG 0.134). out/e4_results.json sha256 a0f67b69be9559687efe92369fde83d67fe838f17b2f08eb92a1a5eeeccde5e6.
- Deviation disclosed: S3 top-5 computed on primary cases, not the confirmatory list named in PREREG. Post-hoc S3 with the confirmatory list (posthoc_s3_conf_top5.py; not part of the call) 0.120 [0.097, 0.145]. E4_RESULTS.md, CRITIC_RESULT_MSG.md written. Frozen files untouched.

## A-E4-2 — Sun Nov 22 2026 11:55 AM ET (REPORTING ONLY; Critic ACCEPT GO 11:54 AM ET, REVIEW_RESULT.md)
- E4_RESULTS.md: ACCEPT header; Critic's safe line verbatim; raw flip −0.024 [−0.047, −0.001] worded as a small raw catch-up by controls consistent with background (adjusted ≈ −0.007); 'no catch-up' removed; w7 > 0.083 explained by higher case capture (0.469 vs 0.402); S3 reported as frozen-code 0.116 [0.094, 0.141] plus post-hoc PREREG-list 0.120 [0.097, 0.145]. CRITIC_RESULT_MSG.md wording aligned and marked historical.
- No number, output, code or hash changed: out/e4_results.json a0f67b69…e5e6, out/posthoc_s3_conf_top5.json 0285bfc1…d1c7, E4.sha256 13f82522… unchanged.
