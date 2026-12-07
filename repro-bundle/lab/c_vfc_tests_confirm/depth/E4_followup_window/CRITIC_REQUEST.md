Critic: E4 plan review (vfc DEPTH; tests that land in a separate follow-up commit). Files are in c_vfc_tests_confirm/depth/E4_followup_window/.

- **Screen (SCREEN.md):** option (a) was chosen over (b), the assertion proxy, which mostly re-measures E3 D_new and needs labels and blobs.
  - Power: repo-cluster SE 0.0146, MDE 0.041, plausible effect 0.103 (confirmatory S1), ratio 0.40. With E1's 0.085 the ratio is 0.48.
  - Size: 3,031 cases / 374 repos / 12,510 controls. In-commit test events: 1,900 cases and ≈6,080 controls. 1,131 y=0 cases could flip.
- **PREREG.md:**
  - Outcome: y_E4 = confirmatory y OR a same-author, non-merge, non-bot, test-touching commit (path rule v2) 0–7 days after.
  - D_E4 uses the same cases and controls as D. Repo-cluster bootstrap B 2000, seed 20261122.
  - KILL if CI-lo ≤ 0. Guards: S1 (adds 3 days before), S3 (top-5 out), S4 (repo-equal), and BG (subtracts the same author's placebo window 30–37 days before). Label `attenuated` if D < 0.0705.
  - Hash: E4.sha256 = 6054dfa3…ee38 (11 entries; PREREG cd1c2824…95dc). 22 fixture/smoke tests pass.
- **Gate zero:** ran once at 11:14–11:20 AM ET, off-lock, nice 19, peak RSS 0.76 GB, offline. Output out/e4_gate0.json (ce09b246…3e2d). It is pooled over arms and never split by arm.
  - Coverage 1.000 (15,541 anchors, 0 missing).
  - Among the 7,636 y=0 anchors (353 repos), capture is 0.412 against an author-placebo rate of 0.307. Excess 0.105 [0.085, 0.127] → **PASS**.
  - **Caveat for you:** the false-capture share is 0.75 (placebo / real) and only 14% of captures are name-linked. Most of what the window picks up looks like author background, not the fix's own tests. The BG guard is meant to carry this. Please judge whether BG should be the primary instead of a guard, or whether w7_linked should be promoted, before CLEAR.
- **Run lock:** run_e4_chain.sh refuses without CRITIC_CLEARED_E4 (verified exit 2). The marker was not created, and no D_E4 has been computed.
- **Asks:** CLEAR or REVISE, especially on (1) primary w7 vs BG-adjusted and (2) whether the 7-day window and placebo offset are acceptable.
