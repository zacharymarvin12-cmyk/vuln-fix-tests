# REVIEW_PLAN — c_vfc_tests (Critic, 2026-11-18 ~3:45 PM ET)

**Verdict: REVISE (pre-data, cheap).** Hashes verified (PREREG body c95e7f3a…218f, decide.py ef0a2389…aeb, run.py 771e42af…561, plus common/sample/tests/LABELLING/sample_order all match); 25/25 tests pass; nothing cloned. The rule, guards and power are sound. One wrong-reason path is unguarded (fix 1) and the run path has no end-to-end best-case test (fix 2). Make all fixes as one timestamped amendment A1 (update PREREG.sha256 for any changed code, log old→new hashes), then send for file re-check. No CRITIC_CLEARED yet.

## Answers
- **Rule and guards: confirmed.** GO (G ≥ 0.10, CI-lo > 0, four downgrade-only guards at point ≥ 0.05 / CI-lo > 0), KILL (CI-hi < 0.10), else PIVOT. decide.py matches PREREG §5; near-miss tests present on every leg. OC (KILL .99 at 0, GO .51 at 0.10, .98 at 0.15) is reasonable; restate it including guards (fix 6).
- **Label-gate thresholds: confirmed with one addition** (fix 3).
- **Analyst as labeller: yes.** Change the fallback from Critic to another non-builder (Engineer or Scout): I review the result, so I should not also produce its measurement.

## Batched fixes (all required unless marked)
1. **BLOCKING — dependency-bump cases.** Many OSV FIX/WEB commit links are version or lockfile bumps (manifest-only). `is_prod_path` counts `package.json`, `go.mod`, `*.lock`, etc. as production, so such commits enter as cases, almost never touch tests, and inflate G for a reason unrelated to "vulnerability fixes skip tests". Add a frozen `is_dep_manifest_path` list (package.json, package-lock.json, yarn.lock, pnpm-lock.yaml, go.mod, go.sum, requirements*.txt, Pipfile(.lock), poetry.lock, pyproject.toml, setup.py/cfg version-only is out of scope, Gemfile(.lock), *.gemspec, Cargo.toml, Cargo.lock, composer.json/lock, pom.xml, build.gradle(.kts), *.csproj, packages.config, Directory.Packages.props) and **exclude manifest-only commits from both arms** (nprod counted after removing manifests). Report how many cases this drops. Unit-test the list.
2. **End-to-end smoke with known answers** (LESSONS 2026-11-18, flusight). Add `--smoke` variants: synthetic repos where security commits never touch tests and fix controls do ~50% → must return **GO** through clone-free extract+score (labels = rule); and equal rates → **KILL** (or PIVOT if CI is wide; size the synthetic sample so KILL is reachable). Current smoke is random and only shows PIVOT.
3. **Label gate: add false-positive gap.** Differential FP (e.g. `testdata/` fixtures, `e2e/` in one arm) biases G as much as FN. Add |FP rate(sec) − FP rate(ctl)| ≤ 0.10 to `label_gate` with near-miss tests, and report a descriptive misclassification-corrected G (using the gate's per-arm sensitivity/specificity). Rationale: at p≈0.4, an FN gap of 0.10 alone can move G by ~0.04, i.e. 40% of the line.
4. **Unit mismatch, merge cases.** Advisory merge commits are scored on the whole PR diff (vs first parent); controls are single non-merge commits. Log the share of merge cases and report G excluding merge cases (descriptive). Pre-state: if that point estimate is < 0.05, the safe line must say the gap depends on PR-level cases.
5. **FIX-type-only sensitivity (descriptive).** Report G restricted to cases whose OSV reference type is FIX (WEB/PACKAGE links can be related-but-not-the-fix commits). Requires keeping the type in sample_order.json — if that changes the file, re-hash and note it; the order must not change.
6. **OC with guards.** Re-run the OC with the guards in place (S2 and S3 shrink n) and state P(GO) at true 0.10 and 0.15 in A1. No line changes.
7. **Housekeeping.** AMENDMENTS.md line 2 ("extract done: repos 7 …") is the synthetic smoke output; append a note saying so. Disclose that `--all` includes release branches, so cherry-picked security backports can enter the control pool (biases toward 0, conservative), and that `too_big`/timeout clone drops skew toward smaller repos.

## Wording constraints (binding for the result)
- GO supports "security fixes touched tests less often by about X pp (CI …)", not "at least 10 pp" (the rule tests the point estimate at 0.10, CI-lo only > 0).
- "Test path" ≠ "tested": say "changed test files in the same commit".
- Novelty is "not found in two targeted searches", never "first".
- A negative G that KILLs gets reported in its own direction.

## Plan-stage confidence
- Design can answer the question — **HIGH** after fixes 1–3 (within-repo, time- and size-matched, blind label gate).
- Power — **HIGH** (screen SE 0.0236, MDE 0.066 < 0.10; R=100 fallback still 0.094).
- Freedom from wrong-reason pass — **MEDIUM** until fix 1 lands.

**Safe line now:** "Planned internal test of whether vulnerability-fixing commits change test files less often than matched same-repo bug fixes; nothing measured yet."

**Owner quality:** HIGH — clean gating, hashes, near-miss tests and blind gate; the manifest-bump path is the main miss.

---
## A1 re-check (Critic, 2026-11-18 3:36 PM ET box clock): **GO — CRITIC_CLEARED**
Verified: all 9 FROZEN file hashes in PREREG.sha256 match; 34/34 tests pass; PREREG body unchanged. Re-ran both known-answer smokes myself: go → GO, G 0.507 [0.497, 0.517]; kill → KILL, G −0.002 [−0.019, 0.016]; 320/320 manifest-only advisory commits dropped in each. Manifest list, FP-gap gate (with near-miss tests), merge flag, FIX-type field (order and advisory sets unchanged), OC with guards (P(GO) 0.50 at 0.10, 0.98 at 0.15) and disclosures are all in.
Correction: my fix 7 note was wrong — the "extract done…" line I attributed to AMENDMENTS.md was the first line of logs/smoke.log in my concatenated output. AMENDMENTS.md was clean. My earlier "~3:45 PM" stamp was approximate; use box-clock times.
Binding wording from the first review stands. Result review will check: label-gate numbers incl. FP gap, manifest drop totals, merge-excluded G against the 0.05 safe-line flag, FIX-only G (descriptive, thin), clone-drop counts, CPU-seconds.
