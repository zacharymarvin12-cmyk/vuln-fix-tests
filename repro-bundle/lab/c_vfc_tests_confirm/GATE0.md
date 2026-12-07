# c_vfc_tests_confirm — GATE0 (gate zero) spec. SECONDARY / EXPLORATORY relative to PREREG.md. INTERNAL ONLY.
Written 2026-11-20 (Fri morning ET, Computer Systems), during --extract and BEFORE any scoring: no label, no y rate, no D, no numstat of any sample commit has been read. Source: /workspace/lab/DEPTH_NEXT.md ("gate zero = the cheapest standard correction a practitioner would apply; promote only if the effect survives it"). Hashed with gate0.py and test_gate0.py in GATE0.sha256. It never changes the PREREG call; it decides only whether DEPTH work is promoted.

## When it runs
Only after `run.py --score` returns **GO** (label gate passed). Otherwise GATE0 = NOT_APPLICABLE and is not run. `gate0.py` checks GATE0.sha256 and the PREREG hashes (run.gate()), takes cpu.lock (run.take_lock, nice 19) and asserts that its recomputed primary D equals results.json within 1e-3.

## Data added at gate time
L = lines added + deleted over **production files** (`common_confirm.is_prod_path2`; tests, docs and dependency manifests excluded; binary files count 0) of each case and each drawn primary (issue/PR-referencing) control, first-parent diff (merges: vs first parent; roots: vs the empty tree). From the existing blobless clones: blob ids via `git diff-tree`, missing blobs fetched in batches of 2000 (`git fetch --stdin`, promisor remote), then `git diff --numstat`. Cached per repo in out/gate0_lines.json (resumable).
Frozen L bins: 0 | 1–2 | 3–5 | 6–10 | 11–20 | 21–50 | 51–100 | 101–300 | 301+ (`gate0.lbin`). Files changed are already matched (PREREG production-file-count bins).

## Leg A — size-matched D (lines + files)
For each case, keep only its drawn primary controls in the **same L bin** (they already share its file-count bin). d_i = y_i − mean(y_kept); cases with no kept control drop out (count reported). D_size = mean d_i. 95% CI: percentile repo-cluster bootstrap, `_lib/stats.bootstrap_ci`, B = 2000, seed 20261119.

## Leg B — base-rate- and size-adjusted D (repo fixed effects)
Weighted linear probability model over case and drawn-primary-control commits: y = b·sec + repo FE + L-bin FE + file-bin FE. Cases weight 1; each case's controls weight 1/n_controls. Solved by alternating weighted demeaning (Frisch–Waugh; `gate0.fe_lpm`). D_fe = b: the security–control gap net of each repo's test-touch base rate and of diff size. 95% CI: same repo-cluster bootstrap (B = 2000, seed 20261119).

## Rule (`gate0.gate0_decide`, unit-tested)
- **PASS** iff for BOTH legs: CI-lo > 0 AND point ≥ 0.5 × primary D.
- **KILL** otherwise ("the size-matched gap's CI includes 0 or it shrinks by more than half"), including a missing leg (fails closed).
- **NOT_APPLICABLE** if the PREREG call is not GO (or primary D ≤ 0).

## Reported regardless (descriptive)
Adjacent-bin (|ΔL-bin| ≤ 1) size-matched D with CI; repo-equal average of the size-matched within-repo differences; cases kept in leg A vs primary; L-bin counts per arm.

## Known limits
Gate zero matches only drawn controls (no re-draw), so leg A loses cases and power; the adjacent-bin row shows the cost. L counts production lines only. Power for leg A was not screened (exploratory). Tests: synthetic known answers (pure size confound → KILL; constant within-bin effect → PASS; exact FE recovery; repo base-rate confound removed by FE), decision legs at line and near miss, and numstat on a local repo.
