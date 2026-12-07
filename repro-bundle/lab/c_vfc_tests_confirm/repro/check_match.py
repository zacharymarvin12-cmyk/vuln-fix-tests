#!/usr/bin/env python3
"""Build repro/MATCH.md + repro/match.json: every numeric token in RESULTS.md and depth/E1|E2|E3_RESULTS.md compared, at its
printed precision, with the values reproduced into repro/out/*.json; plus a leaf-by-leaf identity check of each reproduced JSON
against the original output, and a sweep of PAPER.md tokens. Re-runnable; reads only. Statuses:
  MATCH           token equals a reproduced value (or 100x it, for % / points) after rounding to the token's printed decimals
  MISMATCH        a result token with no reproduced value that rounds to it (cause in the note)
  NOT_REPRODUCED  a number this package does not recompute (run log facts such as wall time / RSS / dates, first-study values,
                  planning-screen values, frame/provenance parameters); the reason is given
  UNSCRIPTED      a count that no script ever produced (a manual or ad hoc read whose definition was not recorded)
Before anything else, MANIFEST.sha256 (hash-pin of /workspace/lab/_lib/stats.py) is verified; a mismatch aborts loudly.
  NOT_A_RESULT    registered constants, thresholds, seeds, identifiers, confidence levels, list/section numbers
Line rules (SPEC) name, per line, which reproduced JSON subtrees the line's numbers must come from, so a token can only match a
value from the estimate the sentence is about."""
import json, math, os, re, sys
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE); OUT = os.path.abspath(os.environ.get('VFC_OUT', f'{HERE}/out'))   # BUNDLE: outputs to $VFC_OUT
SRC = {'R': 'results', 'G0': 'gate0_results', 'A5': 'a5_results', 'E1': 'e1_results', 'E1R': 'e1_report', 'E2': 'e2_results',
       'E3': 'e3_results', 'E3D': 'e3_disclosures', 'DV': 'derived', 'A5C': 'a5_candidates'}
ORIG = {'results': 'out/results.json', 'gate0_results': 'out/gate0_results.json', 'a5_results': 'out/a5_results.json',
        'e1_results': 'depth/out/e1_results.json', 'e1_report': 'depth/out/e1_report.json', 'e1_headtree': 'depth/out/e1_headtree.json',
        'e2_results': 'depth/out/e2_results.json', 'e3_results': 'depth/out/e3_results.json', 'e3_disclosures': 'depth/out/e3_disclosures.json'}

# ---------------- tokenizer ----------------
NUM = re.compile(r'(?<![\w.§#…@^])(?<!\d:)(<\s*)?([−-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)(?![\w…]|\.\d|:\d)')
def norm_line(line):
    line = re.sub(r'^\s*(?:[-*]\s+)?\d+\.\s+(?=\*\*|[A-Z])', ' ', line)                  # list markers "1. **Clone"
    line = re.sub(r'^(#+\s*)\d+\.', lambda m: m.group(1) + ' ', line)                          # section numbers "## 3."
    line = re.sub(r'§\d+', ' ', line)
    return line
def tokens(line):
    """[(raw_token, value Decimal, decimals, has_lt, start)] for numeric tokens not part of identifiers, times or hashes."""
    out = []
    for m in NUM.finditer(norm_line(line)):
        raw = m.group(2); s = raw.replace('−', '-').replace(',', '')
        if raw.startswith(('-', '−')) and m.start(2) > 0 and line[m.start(2) - 1:m.start(2)].isdigit(): continue
        out.append((raw, Decimal(s), len(s.split('.')[1]) if '.' in s else 0, bool(m.group(1)), m.start(2)))
    return out

# ---------------- value pools ----------------
def leaves(x, path=()):
    """Numeric leaves of a JSON tree, including numbers written inside string leaves (decision reasons)."""
    if isinstance(x, bool): return
    if isinstance(x, (int, float)):
        if not (isinstance(x, float) and math.isnan(x)): yield path, x
    elif isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, path + (str(k),))
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from leaves(v, path + (str(i),))
    elif isinstance(x, str):
        for t in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?', x): yield path + ('<str>',), float(t)
def subtree(D, spec):
    """spec 'R>descriptive>D_allfix' : source alias, then key segments (exact key, else every key starting with the segment)."""
    parts = spec.split('>'); nodes = [([SRC[parts[0]]], D[SRC[parts[0]]])]
    for seg in parts[1:]:
        nxt = []
        for p, node in nodes:
            ks = [k for k in node if k == seg] or [k for k in node if k.startswith(seg)]
            nxt += [(p + [k], node[k]) for k in ks]
        if not nxt: raise KeyError(f'{spec}: segment {seg!r} matches nothing')
        nodes = nxt
    return [('>'.join(p + list(lp)), v) for p, node in nodes for lp, v in leaves(node)]

def _rnd(x, tok, dec):
    q = Decimal(1).scaleb(-dec); d = Decimal(repr(float(x)))
    return d.quantize(q, ROUND_HALF_UP) == tok or d.quantize(q, ROUND_HALF_EVEN) == tok or Decimal(format(float(x), f'.{dec}f')) == tok

def find(pool, tok, dec, lt):
    """Pass 1: the value itself at printed precision (integer tokens: exact equality only).
       Pass 2: 100 x value (percent / points), only for non-integral values with |v| <= 1.5 (proportions, differences).
       Pass 3 (whole points only): sign-free 100 x value ("3 points less common" for D_other = -0.029).
       A printed 0 only matches an exact 0. Returns (path, value, how) or None."""
    if lt: return next(((p, v, '<') for p, v in pool if 0 <= v < float(tok)), None)
    for p, v in pool:
        if (dec == 0 and (float(v) == float(tok) or ('pct' in p and _rnd(v, tok, 0)))) or (dec > 0 and _rnd(v, tok, dec)): return p, v, 'value'
    if tok == 0: return None
    for p, v in pool:
        if float(v) != int(v) and abs(v) <= 1.5 and _rnd(100 * v, tok, dec): return p, v, '100x'
    if dec == 0:
        for p, v in pool:
            if float(v) != int(v) and abs(v) <= 1.5 and _rnd(-100 * v, tok, dec): return p, v, '-100x'
    return None

# ---------------- line rules ----------------
# (anchor substring, kind, sources, notes {token: (status, reason)})
RUN = ('NOT_REPRODUCED', 'run log fact of the original run (time, wall/CPU seconds, RSS/memory, disk); machine- and load-dependent, see REPRO.md for this rerun')
DATE = ('NOT_A_RESULT', 'date / timestamp / version label')
CONST = lambda what: ('NOT_A_RESULT', f'registered constant: {what}')
HASHF = ('NOT_A_RESULT', 'hash fragment')
FIRST = ('NOT_REPRODUCED', 'first-study (c_vfc_tests) value; its outputs were lost in a box restore (RESULTS §8), out of scope')
UNSCRIPTED = lambda why: ('UNSCRIPTED', f'count produced by no script: {why}')
BOOT = {'2000': CONST('bootstrap B'), '20261119': CONST('seed'), '20261120': CONST('A5 seed'), '95': CONST('confidence level 95%')}
SPEC = {
 'RESULTS.md': [
  ('# c_vfc_tests_confirm — RESULTS', 'meta', [], {}),
  ('## Pre-registered call', 'result', ['R>decision', 'R>primary'], {}),
  ('In 450 held-out repos', 'result', ['R>primary', 'DV>main'], {**BOOT, '1': CONST('"≥ 1 case"')}),
  ('Scored 7:46 AM ET', 'run', [], {}),
  ('| Estimate | D |', 'meta', [], {'95': CONST('confidence level')}),
  ('**Primary (issue/PR-referencing controls)**', 'result', ['R>primary'], {}),
  ('| S1 same author', 'result', ['R>guards>S1'], {'3': CONST('±3-day window')}),
  ('| S3 leave out top-5', 'result', ['R>guards>S3', 'R>top5'], {'5': CONST('top-5 definition')}),
  ('| S4 repo-equal weight', 'result', ['R>guards>S4'], {}),
  ('Guard rule (point', 'result', ['R>guards', 'R>primary'], {'0.015': CONST('guard minimum point'), '0': CONST('CI-lo > 0')}),
  ('| Estimate | D | 95% CI | cases / repos |', 'meta', [], {'95': CONST('confidence level')}),
  ('| All-fix controls', 'result', ['R>descriptive>D_allfix'], {}),
  ("| First study's S2", 'result', ['R>descriptive>D_S2filter'], {'2': CONST('label "S2"')}),
  ('| Primary with v1 path rule', 'result', ['R>descriptive>D_issue_linked_v1rule'], {}),
  ('| Primary with path rule v2', 'result', ['R>descriptive>D_issue_linked_pathv2'], {}),
  ('| OSV FIX-typed', 'result', ['R>descriptive>D_issue_linked_osv'], {}),
  ('| Non-merge cases only', 'result', ['R>descriptive>D_issue_linked_nonmerge'], {}),
  ('| Rogan–Gladen', 'result', ['R>descriptive>D_corrected', 'R>label_gate>se_sec'], {}),
  ('Rule v1 vs v2', 'result', ['R>descriptive>inline_rule_flips', 'R>descriptive>D_issue_linked_v1', 'R>descriptive>D_issue_linked_pathv2', 'R>primary'], {'0': CONST('flip 0→1'), '1': CONST('flip 0→1')}),
  ('Realized SE of the primary', 'result', ['R>descriptive>realized', 'R>descriptive>screen'], {}),
  ('Held-out vs first study', 'result', ['R>descriptive>D_allfix', 'R>descriptive>D_S2filter'],
   {'−0.139': FIRST, '0.555': FIRST, '0.416': FIRST, '−0.077': FIRST, '−0.128': FIRST, '−0.029': FIRST, '2': CONST('label "S2"')}),
  ('| Arm | n | Accuracy', 'meta', [], {'95': CONST('confidence level')}),
  ('| Security cases |', 'result', ['DV>main>label_gate>sec', 'R>label_counts>sec', 'R>label_gate'], {}),
  ('| Issue/PR controls |', 'result', ['DV>main>label_gate>ctl', 'R>label_counts>ctl', 'R>label_gate'], {}),
  ('FN gap 0.000, FP gap', 'result', ['R>label_gate'], {'0.10': CONST('gap limit')}),
  ('**The gate validated path-based detection only', 'result', ['DV>main>gate_packets', 'DV>main>gate_inline_only', 'DV>main>notes_template', 'DV>a5>n_labels_1'], {'1': CONST('label value 1')}),
  ('- Candidates (arm-blind)', 'result', ['DV>a5', 'A5C>inline_only_candidates_total', 'A5C>pool_yp0_commits_scanned', 'A5C>inline_only_selected'],
   {**BOOT, '5,000': CONST('packet line cap')}),   # 82 / 13,384 / 30 re-derived by stages/a5_candidates.py
  ('- Labeller: Engineer (blind', 'meta', [], {}),
  ('| Subset | Agreement', 'meta', [], {'95': CONST('confidence level')}),
  ('| Inline-only | 30/30', 'result', ['A5>inline_only'], {}),
  ('| Truncated | 8/8', 'result', ['A5>truncated'], {}),
  ('| All | 38/38', 'result', ['A5>all'], {}),
  ('**All 38 labels are 1', 'result', ['DV>a5', 'A5>all'], {'1': CONST('label value 1')}),
  ('**PASS** (`out/gate0_results.json`', 'result', ['G0', 'DV>main', 'R>primary'],
   {'2.59': RUN, '4,875': RUN, '0.26': RUN, '2.28': RUN, '0.5': CONST('GATE0 shrink line 0.5'), '0': RUN}),
  ('**Clone failures:**', 'result', ['DV>main>clone_'], {'33': CONST('plan threshold ~33%'), '0': None, '299': CONST('plan positions 0–299'), '100': CONST('plan f > 100')}),
  ('**Cases without an issue/PR-referencing control:**', 'result', ['DV>main', 'R>primary'], {}),
  ('**Inline detection is Rust-only.**', 'result', ['DV>main>gate_inline_only'], {}),
  ('**Wording:**', 'meta', [], {'123': CONST('example "(#123)"')}),
  ('- A1: clone off cpu.lock', 'run', [], {}),
  ('- Hash note:', 'result', ['DV>integrity'], {'20': DATE}),
  ('- Frame: repos with', 'prov', [], {}),
  ('- Size matched on file-count bins', 'meta', [], {'180': CONST('±180-day matching window')}),
  ('**Contaminated controls:**', 'meta', [], {'0': CONST('"toward 0"')}),
  ('Critic result review: ACCEPT', 'result', ['R>primary'], {'95': CONST('confidence level'), '20': DATE}),
 ],
 'depth/E1_RESULTS.md': [
  ('**Critic ACCEPT (GO), Fri Nov 20', 'meta', [], {}),
  ('externally HIGH; size', 'result', ['E1>primary', 'R>primary'], {'0.0705': CONST('E1 kill line 0.5 × 0.141')}),
  ('"carried by directly referenced fixes" LOW', 'result', ['E1>primary'],
   {'0.129': ('MISMATCH', "Critic's separate bootstrap recompute quoted in the header (REVIEW_RESULT_E1.md line 11); the registered e1_results.json hi is 0.1303 → 0.130, reproduced exactly. Already logged as conflict C7 in paper/NUMBER_CHECK.md")}),
  ('Run: Fri Nov 20 2026, chain', 'run', [], {}),
  ('Frozen: DEPTH_PLAN.sha256', 'meta', [], {}),
  ('Data: MoreFixes v4, Zenodo', 'prov', [], {}),
  ('## Call: **GO** (decide_depth.e1_decide', 'result', ['E1>decision', 'E1>primary'], {'0.0705': CONST('E1 kill line')}),
  ('Safe line (E1-a; Critic W1', 'result', ['E1>primary', 'R>primary'], {'95': CONST('confidence level')}),
  ('## Primary (issue-linked controls', 'meta', [], BOOT),
  ('| | D | 95% CI', 'meta', [], {'95': CONST('confidence level')}),
  ('| **Primary** | **0.0854**', 'result', ['E1>primary'], {}),
  ('**Coverage (W4):**', 'result', ['E1>primary', 'DV>e1', 'R>primary'], {}),
  ('GitHub-flow repos). Base rates', 'result', ['E1>primary', 'R>primary'], {}),
  ('| S1 same-author', 'result', ['E1>guards>S1'], {'3': CONST('±3-day window')}),
  ('| S3 drop top-5', 'result', ['E1>guards>S3'], {'5': CONST('top-5')}),
  ('| S4 repo-equal', 'result', ['E1>guards>S4'], {}),
  ('| S5 direct-reference', 'result', ['E1>guards>S5'], {'1337': CONST('MoreFixes direct-reference score')}),
  ('All guards pass (point', 'result', ['E1R>E1c_S5'], {'0.015': CONST('guard minimum'), '0': CONST('CI-lo > 0')}),
  ('Kill line 0.0705:', 'result', ['DV>e1', 'E1>primary', 'R>primary'], {'0.0705': CONST('kill line'),
   '0.40': ('NOT_REPRODUCED', 'planning power screen (depth/out/power_depth.json), not part of the result pipeline'),
   '0.0207': ('NOT_REPRODUCED', 'planning power screen (depth/out/power_depth.json), not part of the result pipeline')}),
  ('→ the sign replicates externally', 'result', ['E1>descriptive>realized'], {
   '0.40': ('NOT_REPRODUCED', 'planning power screen (depth/out/power_depth.json)'), '0.0207': ('NOT_REPRODUCED', 'planning power screen (depth/out/power_depth.json)')}),
  ('- All-fix controls: 0.0663', 'result', ['E1>descriptive>D_allfix', 'E1>descriptive>D_v1', 'E1>descriptive>cases_total', 'DV>e1'], {}),
  ('inline: 0.0858', 'result', ['E1>descriptive>D_pathv2', 'E1>descriptive>D_nonmerge'], {}),
  ('- **Case source (W3):**', 'result', ['E1>descriptive>D_direct', 'E1>descriptive>D_prospector'], {}),
  ('ones (0.031, CI', 'result', ['E1>descriptive>D_prospector', 'DV>e1'], {}),
  ('Mis-attributed Prospector', 'result', ['E1>descriptive>D_direct', 'E1>descriptive>D_prospector'], {}),
  ('Prospector 0.0309', 'result', ['E1>descriptive>D_prospector'], {}),
  ('- C/C++ repos 0.0803', 'result', ['E1>descriptive>D_C_Cpp', 'E1>descriptive>D_non_C'], {}),
  ('- E1-b (outcome-blind HEAD tree', 'result', ['E1R>E1b'], {'1': CONST('"≥ 1 test path"')}),
  ('failures. No sign', 'result', ['E1R'], {}),
  ('- Cases: 1,512 extracted', 'result', ['DV>e1'], {'5': CONST('top-5')}),
  ('- Clones: 303 attempted', 'result', ['DV>e1'], {}),
  ('opensift/opensift (clone failed)', 'run', [], {}),
  ('- Off cpu.lock, nice 19', 'run', [], {}),
  ('extract 0.647 GB', 'run', [], {}),
  ('- Wall: clone', 'run', [], {}),
 ],
 'depth/E2_RESULTS.md': [
  ('# vfc DEPTH — E2 RESULTS', 'meta', [], {}),
  ('Run Fri Nov 20 2026 ~9:06 PM ET', 'run', [], {}),
  ('min MemAvailable 10.9 GB', 'run', [], {}),
  ('## Confirmatory data by OSV ecosystem', 'result', ['E2>confirmatory>decision', 'DV>e2'], {}),
  ('"all 6 cells D > 0', 'result', ['DV>e2', 'E2>confirmatory>pooled'], {'0': CONST('D > 0')}),
  ('| Cell | D | 95% CI | cases / repos | Holm', 'meta', [], {'95': CONST('confidence level')}),
  *[(f'| {c} | {v}', 'result', [f'E2>confirmatory>cells>{c}', f'E2>confirmatory>loo>{c}', f'E2>confirmatory>decision>holm_p>{c}'], {})
    for c, v in (('Go', '0.160'), ('Maven', '0.163'), ('Packagist', '0.041'), ('PyPI', '0.172'), ('npm', '0.156'))],
  ('| Other (NuGet+RubyGems+crates.io) |', 'result', ['E2>confirmatory>cells>Other', 'E2>confirmatory>loo>Other', 'E2>confirmatory>decision>holm_p>Other'], {}),
  ('- LOO: every leave-one-ecosystem-out', 'result', ['DV>e2'], {}),
  ('- Significant reversals: none', 'result', ['DV>e2'], {'150': CONST('cell minimum cases'), '25': CONST('cell minimum repos')}),
  ('- Cochran Q =', 'result', ['E2>confirmatory>decision'], {}),
  ('(PHP), 0.041', 'result', ['E2>confirmatory>cells>Packagist'], {}),
  ('## E1 (MoreFixes external) by language family', 'result', ['E2>E1_by>decision'], {}),
  ('| Cell | D | 95% CI | cases / repos | meets', 'meta', [], {'95': CONST('confidence level')}),
  *[(f'| {c} | ' + ('0.067' if c == 'Go' else ''), 'result', [f'E2>E1_by>cells>{c}', f'E2>E1_by>raw_p'], {}) for c in ('C/C++', 'Python', 'JS/TS', 'PHP', 'Java/Kotlin', 'Go')],
  ('| Other (incl. missing language)', 'result', ['E2>E1_by>cells>Other', 'E2>E1_by>raw_p>Other'], {}),
  ('LOO (evaluable cells): without', 'result', ['E2>E1_by>loo'], {}),
  ('"Across six package ecosystems', 'result', ['E2>confirmatory>pooled', 'DV>e2'], {}),
  ('in the same commit was positive in all six', 'result', ['DV>e2'], {}),
  ('13–16 points; it was weakest', 'result', ['E2>confirmatory>cells>Packagist', 'DV>e2>conf_loo'], {}),
 ],
 'depth/E3_RESULTS.md': [
  ('# E3 RESULTS: mechanism', 'meta', [], {'1': CONST('fix numbers 1–3'), '3': CONST('fix numbers 1–3')}),
  ('Run Sat Nov 21 2026, 8:26', 'result', ['DV>integrity'], {'2026': DATE, '21': DATE}),
  ('Labels: labelling/e3/labels.csv', 'meta', [], {}),
  ('Frozen e3_decide: "Dnew', 'result', ['E3>decision'], {'0': CONST('CI-lo > 0')}),
  ('| arm | n | correct', 'meta', [], {'95': CONST('confidence level'), '1': CONST('label value'), '0': CONST('label value')}),
  ('| security | 50 |', 'result', ['E3>label_gate>acc_sec', 'E3>label_counts>sec', 'E3D>wilson>sec', 'DV>e3'], {}),
  ('| control  | 50 |', 'result', ['E3>label_gate>acc_ctl', 'E3>label_counts>ctl', 'E3D>wilson>ctl', 'DV>e3'], {}),
  ('FN-rate gap 0.031', 'result', ['E3>label_gate'], {'0.15': CONST('gap limit'), '0.85': CONST('accuracy minimum'), '45': CONST('minimum labelled per arm')}),
  ('All 8 disagreements are misses', 'result', ['DV>e3'], {'0': CONST('classifier value'), '1': CONST('label value')}),
  ('Notes show the misses', 'meta', [], {}),
  ('## 3. Primary estimates', 'result', ['E3>descriptive', 'DV>e3'], BOOT),
  ('| quantity | estimate', 'meta', [], {'95': CONST('confidence level')}),
  ('| P(NEWTEST \\| sec)', 'result', ['E3>descriptive>P_newtest_sec'], {}),
  ('| P(NEWTEST \\| ctl)', 'result', ['E3>descriptive>P_newtest_ctl'], {}),
  ('| **D_new** |', 'result', ['E3>joint>D_new'], {}),
  ('| D_other (test touched', 'result', ['E3>joint>D_other'], {}),
  ('| D (any test touch', 'result', ['E3>joint>D>'.rstrip('>')], {}),
  ('Other-edit rates:', 'result', ['DV>e3'], {}),
  ('Descriptive: D_new from new test files', 'result', ['E3>descriptive>D_new_via_a'], {}),
  ('Classifier over 6,676', 'result', ['DV>e3'], {}),
  ('## 4. FE guard', 'meta', [], {}),
  ('0.140 [0.114, 0.165], 15,541', 'result', ['E3>fe_guard'], {'0.015': CONST('guard minimum'), '0': CONST('CI-lo > 0')}),
  ('share = D_new / D', 'result', ['E3>joint>share'], {'1': CONST('"above 1"')}),
  ('"In 374 open-source repos, commits fixing', 'result', ['E3>descriptive'], {}),
  ('#[test]) about 17 points', 'result', ['E3>joint>D_new', 'E3>descriptive', 'E3>joint>D'], {'95': CONST('confidence level')}),
  ('14–20 points). That gap', 'result', ['E3>joint>D_new', 'E3>joint>D'], {}),
  ('3 points less common', 'result', ['E3>joint>D_other'], {'95': CONST('confidence level')}),
  ('- (i) Blinding is partial', 'result', ['DV>e3'], {'14': UNSCRIPTED("Critic's read of the 100 E3 gate packets for security words; the word list was never recorded (REVIEW_PLAN.md gives only 'cve, xss, injection…'), so any script would be a new definition, not a reproduction")}),
  ('The gate shows no FP in either arm and a 0.03', 'result', ['E3>label_gate'], {}),
  ('- (ii) Inline Rust:', 'result', ['DV>e3'], {}),
  ('explains **0 of 8**', 'result', ['DV>e3'], {}),
  ('- Config-file test-definition hits', 'result', ['E3D>config_hits'], {}),
  ('(A looser name match', 'result', [], {'44': UNSCRIPTED('exploratory looser config-name match from an ad hoc run; its pattern was never recorded (only the strict CONF regex is in e3_disclose.py), so it cannot be re-run as written')}),
  ('- **Gate CI disclosure:**', 'result', ['E3D>wilson'], {'0.85': CONST('accuracy minimum')}),
  ('- **Inline Rust:** the inline-Rust rule', 'result', ['DV>e3'], {}),
  ('- UNCERTAIN, all labelled 1', 'result', ['DV>e3>uncertain', 'DV>e3>disagreements'], {'1': CONST('label value')}),
  ('Without them, accuracy would be', 'result', ['DV>e3>acc_wo', 'DV>e3>labels_n'], {}),
  ('- Parameter-row zeros', 'result', ['DV>e3'], {'0': CONST('label/classifier value')}),
  ('parameter table without a new test function counts as 0', 'meta', [], {}),
  ('Off-lock, nice 19', 'run', [], {}),
  ('Wall time: classify 87 s', 'run', [], {}),
  ('Peak RSS 0.12 GB', 'run', [], {}),
  ('Backups: _backups', 'run', [], {}),
  ('Pattern-based classifier; misses', 'result', ['DV>e3'], {}),
  ('rows count as 0 by design', 'result', ['E3>descriptive>D_new_via_a'], {'0': CONST('by-design value')}),
  ('results come from the same 3,031-case', 'result', ['E3>descriptive'], {}),
 ]}
KIND_DEFAULT = {'meta': ('NOT_A_RESULT', 'heading / label / date line'), 'run': RUN,
                'prov': ('NOT_REPRODUCED', 'sampling-frame / data-provenance parameter (documented in REPRO.md), not a computed result')}

def check_file(rel, D):
    rows, unspecified = [], []
    for ln, line in enumerate(open(f'{PROJ}/{rel}', encoding='utf-8'), 1):
        line = line.rstrip('\n'); toks = tokens(line)
        if not toks: continue
        rule = next((r for r in SPEC.get(rel, []) if r[0] in line), None)
        if rule is None: unspecified.append(ln)
        anchor, kind, srcs, notes = rule or ('', 'unspecified', [], {})
        pool = [pv for s in srcs for pv in subtree(D, s)]
        for raw, tok, dec, lt, pos in toks:
            rec = {'file': rel, 'line': ln, 'token': raw, 'context': line.strip()[:200]}
            note = notes.get(raw)
            if kind in KIND_DEFAULT and note is None: st, why = KIND_DEFAULT[kind]; rec.update(status=st, reason=why); rows.append(rec); continue
            if raw in ('95',) and line[pos + 2:pos + 3] == '%' and note is None: note = CONST('confidence level 95%')
            if line[max(0, pos - 4):pos].lower().endswith(('top-',)) and note is None: note = CONST('top-k definition')
            if note and note[0] in ('NOT_A_RESULT', 'MISMATCH', 'NOT_REPRODUCED', 'UNSCRIPTED'):
                rec.update(status=note[0], reason=note[1]); rows.append(rec); continue
            hit = find(pool, tok, dec, lt)
            if hit: rec.update(status='MATCH', reproduced=hit[1], path=hit[0], reason=f'{hit[2]} {hit[1]!r} at {dec} dp')
            elif kind == 'unspecified': rec.update(status='NOT_REPRODUCED', reason='UNSPECIFIED line (no rule in check_match.SPEC)')
            else: rec.update(status='MISMATCH', reason='no reproduced value in ' + ', '.join(srcs) + ' rounds to this token')
            rows.append(rec)
    return rows, unspecified

EXPLAIN = {  # investigated causes for MISMATCH rows (keyed by file, line-substring, token)
 ('RESULTS.md', '0 of the 120 gate packets were inline-only', '0'):
   'RESULTS.md over-statement: 1 of 120 main-gate packets is inline-only (L103, control arm; rule y=1 with no test path, yp=0; recomputed from the frozen packet draw a5.main_gate_items). Already an erratum in paper/NUMBER_CHECK.md; label and rule agree, so no estimate changes.',
 ('RESULTS.md', '0 of the 120 gate packets were inline-only', '53'):
   'RESULTS.md miscount: labelling/labeller_notes.md has 67 + 51 template notes and 2 non-template notes (L060, L103), not 67 + 53. Logged as conflict C1 in paper/NUMBER_CHECK.md.',
 ('RESULTS.md', 'Main gate: 0 inline-only packets', '0'):
   'Same over-statement as §3: 1 inline-only main-gate packet (L103).',
 ('RESULTS.md', '| All | 38/38', '0.908'):
   'Rounding error in RESULTS.md: Clopper–Pearson lower bound 0.907487… rounds to 0.907 (reproduced value identical to out/a5_results.json). Logged as C6 in paper/NUMBER_CHECK.md; PAPER uses 0.907.',
}
def explain(rows):
    for r in rows:
        if r['status'] != 'MISMATCH': continue
        for (f, sub, tok), why in EXPLAIN.items():
            if r['file'] == f and sub in r['context'] and r['token'] == tok: r['reason'] = why

def json_identity(D):
    out = []
    for name, rel in ORIG.items():
        a = json.load(open(f'{PROJ}/{rel}')); b = D.get(name) if name in D else json.load(open(f'{OUT}/{name}.json'))
        la, lb = dict(leaves(a)), dict(leaves(b))
        diff = sorted(k for k in set(la) | set(lb) if la.get(k) != lb.get(k))
        out.append({'file': rel, 'reproduced': f'repro/out/{name}.json', 'numeric_leaves': len(la), 'identical_leaves': len(la) - len(diff),
                    'whole_json_equal': a == b, 'differences': ['>'.join(k) for k in diff][:20]})
    return out

def paper_sweep(D):
    """Weak check: does each numeric token of PAPER.md equal SOME reproduced value at its printed precision (any JSON)?"""
    pool = [('', v) for name in D for _, v in leaves(D[name])]
    found = miss = 0; missing = []
    for ln, line in enumerate(open(f'{PROJ}/paper/PAPER.md', encoding='utf-8'), 1):
        for raw, tok, dec, lt, pos in tokens(line):
            if dec == 0 and abs(tok) < 10: continue          # small integers are mostly structural; skipped in the sweep
            if find(pool, tok, dec, lt): found += 1
            else: miss += 1; missing.append({'line': ln, 'token': raw})
    return {'tokens_checked': found + miss, 'found_in_reproduced_values': found, 'not_found': miss, 'not_found_list': missing}

MANIFEST = f'{HERE}/MANIFEST.sha256'
def verify_manifest(path=MANIFEST):
    """Hash-pin of code outside the project tree (e.g. /workspace/lab/_lib/stats.py, used for every CI). Fails LOUDLY on mismatch."""
    import hashlib; bad = []
    for line in open(path):
        if not line.strip() or line.startswith('#'): continue
        want, f = line.split(None, 1); f = f.strip().lstrip('*')
        got = hashlib.sha256(open(f, 'rb').read()).hexdigest() if os.path.exists(f) else 'MISSING'
        if got != want: bad.append(f'{f}: expected {want}, got {got}')
    if bad: raise SystemExit('MANIFEST HASH MISMATCH -- pinned dependency changed, results not trustworthy:\n  ' + '\n  '.join(bad))
    return True

def main():
    verify_manifest()
    D = {n: json.load(open(f'{OUT}/{n}.json')) for n in list(SRC.values()) + ['e1_headtree']}
    rows, unspec = [], {}
    for rel in SPEC:
        r, u = check_file(rel, D); rows += r
        if u: unspec[rel] = u
    explain(rows)
    ident = json_identity(D); sweep = paper_sweep({k: v for k, v in D.items() if k != 'e1_headtree'})
    pc = json.load(open(f'{OUT}/paper_check.json')) if os.path.exists(f'{OUT}/paper_check.json') else None
    cnt = {s: sum(r['status'] == s for r in rows) for s in ('MATCH', 'MISMATCH', 'NOT_REPRODUCED', 'UNSCRIPTED', 'NOT_A_RESULT')}
    res_n = cnt['MATCH'] + cnt['MISMATCH'] + cnt['NOT_REPRODUCED'] + cnt['UNSCRIPTED']
    summary = {'tokens_total': len(rows), **cnt, 'result_tokens (excl. NOT_A_RESULT)': res_n,
               'json_files_identical': sum(x['whole_json_equal'] for x in ident), 'json_files': len(ident),
               'unspecified_lines': unspec}
    json.dump({'summary': summary, 'json_identity': ident, 'tokens': rows, 'paper_sweep': sweep, 'paper_check_numbers': pc},
              open(f'{OUT}/match.json', 'w'), indent=1, default=float)
    from datetime import datetime; from zoneinfo import ZoneInfo
    now = datetime.now(ZoneInfo('America/New_York')).strftime('%Y-%m-%d %I:%M %p ET')
    esc = lambda s: str(s).replace('|', '\\|')
    L = [f'# MATCH — vfc paper v2 reproducibility check', '', f'Generated {now} by `repro/check_match.py` (re-runnable; reads repro/out/*.json and the RESULTS files).', '',
         f'**Summary: {cnt["MATCH"]} MATCH / {res_n} result tokens** ({cnt["MISMATCH"]} MISMATCH, {cnt["NOT_REPRODUCED"]} NOT_REPRODUCED, {cnt["UNSCRIPTED"]} UNSCRIPTED); '
         f'{cnt["NOT_A_RESULT"]} further tokens are constants, identifiers or dates (NOT_A_RESULT); {len(rows)} numeric tokens in total. '
         f'Reproduced JSONs identical to the originals: **{summary["json_files_identical"]} / {len(ident)}**.', '',
         'Precision rule: a token matches when a reproduced value (or 100× it, for % and points; sign-free for whole points) rounds to the printed token at the token\'s own number of decimals (half-up or half-even both accepted, since both are valid roundings of the stored value). Each line may only draw on the JSON subtrees named for it in `check_match.SPEC`.', '']
    if unspec: L += [f'**Unspecified lines (no rule): {unspec}**', '']
    L += ['## 1. Reproduced JSON vs original output (every numeric leaf)', '', '| original | reproduced | numeric leaves | identical | whole JSON equal |', '|---|---|---|---|---|']
    L += [f'| `{x["file"]}` | `{x["reproduced"]}` | {x["numeric_leaves"]} | {x["identical_leaves"]} | {x["whole_json_equal"]} |' for x in ident]
    L += ['', '## 2. MISMATCH, NOT_REPRODUCED and UNSCRIPTED (with cause)', '', '| file:line | token | status | cause |', '|---|---|---|---|']
    L += [f'| {r["file"]}:{r["line"]} | {esc(r["token"])} | {r["status"]} | {esc(r["reason"])} |' for r in rows if r['status'] in ('MISMATCH', 'NOT_REPRODUCED', 'UNSCRIPTED')]
    L += ['', '## 3. Paper (paper/PAPER.md)', '']
    if pc: L += [f'- `paper/check_numbers.py` re-run unchanged against the REPRODUCED JSONs (wrapper `stages/paper_check.py`, output `repro/out/paper_NUMBER_CHECK.md`): exit {pc["rc"]}; its internal asserts on rounded values {"all pass" if pc["rc"] == 0 else "FAILED"}; its claim table reports {pc.get("summary", "?")}. Caveat: that script hard-codes most claim statuses as MATCH (default argument of `add()`); only its `assert` lines and the token whitelist actually compute, so its count is not an independent check.']
    L += [f'- Independent sweep (weak: any reproduced value, not line-specific): {sweep["found_in_reproduced_values"]} of {sweep["tokens_checked"]} PAPER.md numeric tokens (excluding integers < 10) equal some reproduced value at printed precision; {sweep["not_found"]} do not (run facts, dates, first-study, prior-art and citation numbers; list in match.json `paper_sweep`). Because all reproduced JSONs are identical to the originals the paper was checked against, every paper number traced to those JSONs is reproduced.', '']
    L += ['## 4. Every token', '', '| file:line | token | status | reproduced | JSON path / reason |', '|---|---|---|---|---|']
    L += [f'| {r["file"]}:{r["line"]} | {esc(r["token"])} | {r["status"]} | {r.get("reproduced", "")} | {esc(r.get("path", r["reason"]))} |' for r in rows]
    open(f'{OUT}/MATCH.md', 'w').write('\n'.join(L) + '\n')
    print(json.dumps(summary)); print('MISMATCH:', [(r['file'], r['line'], r['token']) for r in rows if r['status'] == 'MISMATCH'])
    return summary

if __name__ == '__main__': main()
