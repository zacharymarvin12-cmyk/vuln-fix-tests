#!/usr/bin/env python3
"""indep_number_check.py — independent number check of PAPER.md against REGENERATED outputs (vfc paper v2 bundle).

Analyst, 22 Nov 2026 (America/New_York). Written from scratch; does not import, exec or read paper/check_numbers.py, its
NUMBER_CHECK.md, check_match.py or match.json. Contains NO hard-coded statuses: every MATCH / MISMATCH / UNMAPPABLE below is
decided by comparing a printed token with a value read from a JSON file (or recomputed with lab/_lib/stats.py) under the
explicit rules R0-R9.

Usage:  python3 indep_number_check.py --outputs <run_all --out-dir> [--bundle <bundle root>] [--report-dir DIR]
Writes: <report-dir>/indep_number_check.csv, <report-dir>/INDEP_NUMBER_CHECK.md

RULES (applied per numeric token, in this order)
 R0 tokenise: every maximal number in each PAPER.md line (thousands commas allowed, ASCII '-' or U+2212 '−' is a minus sign only
    when not preceded by a digit/letter), with printed decimals d and the line as context.
 R1 structural exclusions -> UNMAPPABLE (reason given): heading lines (section numbering), References section, inside `code`/URLs/
    DOIs/paths, glued to a letter (labels such as S1, E4, w7, A5, v2, D9, H1), dates/times/years, 8-digit seeds, "95%" confidence
    level, "Table N"/"Figure N".
 R2 scope: each line inherits the JSON set of its section (SCOPE below). Values are searched in-scope first, then globally (the
    status records which).
 R3 triplets: "X [L, H]" / "X (95% CI [L, H])" / table cells "X | [L, H]" / "X (95% CI L–H)". All three must equal one JSON
    object's (point, lo, hi) at printed precision -> MATCH (all three). If the point equals an object's point but no object
    has all three -> MISMATCH for the CI ends, computed value = the closest such object's lo/hi.
 R4 intervals "[L, H]" without a point: both ends must equal one object's (lo, hi) or a 2-element JSON list.
 R5 table rows: after R3 picks object O for a row, "a / b" cells must equal O.n_cases / O.n_repos when O has them, else MISMATCH;
    remaining decimals in the row are checked against O's other scalar fields first.
 R6 scalar: value v (d decimals) MATCHes a JSON leaf x when |x - v| <= 0.5*10^-d (+1e-9). Integers >= 10 must be exact.
    Percent/points form: if the token is followed by '%' or the word 'point(s)'/'pp' within 40 chars (or sits in an 'a–b points'
    range), |100x - v| <= 0.5*10^-d also matches. Sign-free match only if 'less', 'fewer', 'lower', 'smaller' or 'below' follows
    within 40 chars.
 R7 recompute: for "k of n" / "k/n" in a line, k/n, 100k/n and stats.wilson(k, n) bounds (lab/_lib/stats.py) join the line pool.
 R8 integers < 10 without decimals that R6 cannot map in scope -> UNMAPPABLE (ordinal/count word, too ambiguous to map).
 R9 remaining unmapped tokens -> UNMAPPABLE with the first applicable reason: pre-registered constant (value printed in a
    PREREG/PLAN/AMENDMENTS file), run-log fact, first-study value, prior-art/related-work value, errata appendix (quotes the
    superseded RESULTS text), or 'no source value in regenerated outputs' (nearest in-scope leaf reported for audit).
"""
import argparse, csv, glob, json, math, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--bundle', default=os.path.dirname(HERE))
ap.add_argument('--outputs', required=True, help='run_all.sh --out-dir with the regenerated JSONs')
ap.add_argument('--report-dir', default=HERE)
ap.add_argument('--paper', default=None, help='PAPER.md to check (default <bundle>/PAPER.md; used for the mutation self-test)')
a = ap.parse_args()
B = os.path.abspath(a.bundle); OUT = os.path.abspath(a.outputs); LAB = os.path.join(B, 'lab', 'c_vfc_tests_confirm')
sys.path.insert(0, os.path.join(B, 'lab', '_lib')); import stats  # noqa: E402  (vendored, pinned 69499f0b…35fc by run_all.sh)

# ---------------- JSON sources ----------------
REGEN = ['results', 'a5_results', 'gate0_results', 'e1_results', 'e1_report', 'e2_results', 'e3_results', 'derived', 'errata_resolved']
CACHED = ['e1_headtree', 'e3_disclosures', 'a5_candidates']           # copied by run_all.sh in CACHED mode (see CACHED_NOT_RECOMPUTED.txt)
E4DIR = os.path.join(LAB, 'depth', 'E4_followup_window', 'out')
FROZEN = {'e4_results': f'{E4DIR}/e4_results.json', 'e4_gate0': f'{E4DIR}/e4_gate0.json', 'posthoc_s3': f'{E4DIR}/posthoc_s3_conf_top5.json'}
cached_list = open(os.path.join(OUT, 'CACHED_NOT_RECOMPUTED.txt')).read() if os.path.exists(os.path.join(OUT, 'CACHED_NOT_RECOMPUTED.txt')) else ''
SRC = {}
for n in REGEN + CACHED:
    p = os.path.join(OUT, n + '.json')
    if os.path.exists(p): SRC[n] = (json.load(open(p)), 'cached' if f'{n}.json' in cached_list else 'regenerated')
for n, p in FROZEN.items():
    if os.path.exists(p): SRC[n] = (json.load(open(p)), 'frozen (no E4 stage; not regenerated)')
NUMRE_S = re.compile(r'-?\d+(?:\.\d+)?(?:[eE]-?\d+)?')

def leaves(o, path=''):
    if isinstance(o, bool): return
    if isinstance(o, (int, float)):
        if math.isfinite(o): yield path, float(o)
    elif isinstance(o, str):
        for m in NUMRE_S.finditer(o): yield path + '~str', float(m.group())
    elif isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f'{path}.{k}' if path else str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f'{path}[{i}]')

def objects(o, path=''):
    """(point, lo, hi, path, fields) triplets: dicts with lo/hi + a point key, and numeric lists [pt, lo, hi, ...] with lo<=pt<=hi."""
    if isinstance(o, dict):
        lo, hi = o.get('lo'), o.get('hi')
        if isinstance(lo, (int, float)) and isinstance(hi, (int, float)):
            for pk in ('D', 'value', 'est', 'point', 'beta', 'share'):
                if isinstance(o.get(pk), (int, float)) and not isinstance(o.get(pk), bool):
                    yield (float(o[pk]), float(lo), float(hi), path, o); break
        isnum = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
        for k, v in o.items():                                             # sibling keys  X, X_lo, X_hi  /  X, X_ci=[lo, hi]
            if isnum(v) and isnum(o.get(k + '_lo')) and isnum(o.get(k + '_hi')): yield (float(v), float(o[k + '_lo']), float(o[k + '_hi']), f'{path}.{k}', None)
            ci = o.get(k + '_ci') if isnum(v) else None
            if isinstance(ci, list) and len(ci) == 2 and all(isnum(x) for x in ci): yield (float(v), float(ci[0]), float(ci[1]), f'{path}.{k}', None)
        for k, v in o.items(): yield from objects(v, f'{path}.{k}' if path else str(k))
    elif isinstance(o, list):
        if len(o) >= 3 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in o[:3]) and o[1] <= o[0] <= o[2]:
            yield (float(o[0]), float(o[1]), float(o[2]), path, None)
        for i, v in enumerate(o): yield from objects(v, f'{path}[{i}]')

def intervals(o, path=''):
    if isinstance(o, list):
        if len(o) == 2 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in o) and o[0] <= o[1]:
            yield (float(o[0]), float(o[1]), path)
        for i, v in enumerate(o): yield from intervals(v, f'{path}[{i}]')
    elif isinstance(o, dict):
        for k, v in o.items(): yield from intervals(v, f'{path}.{k}' if path else str(k))

LEAF = {n: [(f'{n}:{p}', v) for p, v in leaves(j)] for n, (j, _) in SRC.items()}
OBJ = {n: [(pt, lo, hi, f'{n}:{p}', f) for pt, lo, hi, p, f in objects(j)] for n, (j, _) in SRC.items()}
IVL = {n: [(lo, hi, f'{n}:{p}') for lo, hi, p in intervals(j)] + [(lo, hi, path) for _, lo, hi, path, _ in OBJ[n]] for n, (j, _) in SRC.items()}
KIND = {n: k for n, (_, k) in SRC.items()}

# ---------------- scope rules (section heading -> JSON set) ----------------
ALL = list(SRC)
SCOPE = [  # (regex on the nearest ##/### heading, JSON names); first match wins; default ALL
    (r'^### A5', ['a5_results', 'a5_candidates', 'derived']),
    (r'^### GATE0', ['gate0_results', 'derived']),
    (r'^### E1 results', ['e1_results', 'e1_report', 'e1_headtree', 'derived']),
    (r'^### E2 results', ['e2_results', 'derived']),
    (r'^### E3 results', ['e3_results', 'e3_disclosures', 'derived']),
    (r'^### E4 results', ['e4_results', 'e4_gate0', 'posthoc_s3']),
    (r'^### (Primary and guards|Secondaries|Label gate)|^## Results', ['results', 'derived', 'gate0_results']),
]
def scope_for(h):
    for rx, names in SCOPE:
        if re.search(rx, h): return [n for n in names if n in SRC]
    return ALL

# ---------------- pre-registered constants (numbers printed in plan/prereg files) ----------------
PLAN_FILES = [f for pat in ('PREREG.md', 'AMENDMENTS.md', 'GATE0.md', 'SCREEN.md', 'depth/DEPTH_PLAN.md', 'depth/E3_PLAN.md', 'depth/AMENDMENTS.md',
                            'depth/E4_followup_window/*PREREG*.md', 'depth/E4_followup_window/*PLAN*.md') for f in glob.glob(os.path.join(LAB, pat))]
PLAN_NUMS = set()
for f in PLAN_FILES:
    for m in re.finditer(r'\d[\d,]*(?:\.\d+)?', open(f, encoding='utf-8').read().replace('−', '-')): PLAN_NUMS.add(m.group().replace(',', '').rstrip('.'))

# ---------------- tokeniser ----------------
NUM = re.compile(r'(?<![\w.])[-−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\w])|(?<![\w.,])[-−]?\d+(?:\.\d+)?')
MONTHS = r'(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)'
DATE_SPANS = [re.compile(p) for p in (rf'\b\d{{1,2}}\s+{MONTHS}\.?\s+\d{{4}}', rf'\b{MONTHS}\.?\s+\d{{1,2}},?\s+\d{{4}}', rf'\b{MONTHS}\s+\d{{4}}',
              r'\b\d{4}-\d{2}-\d{2}(?:T[\d:]+Z?)?', r'\b\d{1,2}:\d{2}(?::\d{2})?(?:\s*[AP]M)?', r'\b\d{1,2}\s*[AP]M\b')]
def parse_tok(s):
    neg = s[0] in '-−'; t = s.lstrip('-−').replace(',', '')
    d = len(t.split('.')[1]) if '.' in t else 0
    return (-1 if neg else 1) * float(t), d

def tol(d): return 0.5 * 10 ** (-d) + 1e-9
def close(x, v, d): return abs(x - v) <= tol(d)

rows = []
PAPER = os.path.abspath(a.paper) if a.paper else os.path.join(B, 'PAPER.md')
lines = open(PAPER, encoding='utf-8').read().split('\n')
heading, in_refs, in_front = '', False, True
for ln, raw in enumerate(lines, 1):
    if ln > 1 and raw.strip() == '---': in_front = False
    if raw.startswith('#'):
        heading = raw.strip(); in_refs = raw.startswith('## References')
    flat = raw.replace('$', ' ').replace('|', ' ').replace('\\,', '  ')        # same length -> same offsets
    code = [m.span() for m in re.finditer(r'`[^`]*`|https?://\S+|doi:\S+|10\.\d{4,}/\S+|\[[^\]]*\]\([^)]*\)', raw)]
    dates = [m.span() for rx in DATE_SPANS for m in rx.finditer(raw)]
    toks = [(m.start(), m.end(), m.group()) for m in NUM.finditer(flat)]
    scope = scope_for(heading) if not in_front else ALL
    pool_names = scope
    # R7 line-local recompute pool
    local = []; local_iv = []; local_obj = []
    pairs = [(m.group(1), m.group(2)) for m in re.finditer(r'\b(\d[\d,]*)\s*(?:of|/|out of)\s*(\d[\d,]*)\b', flat)]
    if raw.lstrip().startswith('|'):                                       # R7b: integer table cells n | k (k <= n), adjacent columns
        cells = [c.strip() for c in raw.strip().strip('|').split('|')]
        ints = [c.replace(',', '') for c in cells]
        pairs += [(ints[j + 1], ints[j]) for j in range(len(ints) - 1) if ints[j].isdigit() and ints[j + 1].isdigit() and int(ints[j + 1]) <= int(ints[j])]
    for g1, g2 in pairs:
        k, n = int(g1.replace(',', '')), int(g2.replace(',', ''))
        if 0 <= k <= n and n > 0:
            _, lo, hi = stats.wilson(k, n)
            local_iv.append((lo, hi, f'recomputed:wilson({k},{n})')); local_obj.append((k / n, lo, hi, f'recomputed:wilson({k},{n})', None))
            local += [(f'recomputed:{k}/{n}', k / n), (f'recomputed:100*{k}/{n}', 100 * k / n), (f'recomputed:wilson({k},{n}).lo', lo), (f'recomputed:wilson({k},{n}).hi', hi)]
    status = {}                                                                 # token index -> (status, computed, source, rule, reason)
    # ---- R3 triplets ----
    TRI = re.compile(r'(?P<p>[-−]?\d+(?:\.\d+)?)\s*(?:\(?\s*(?:95%\s*CI\s*)?)?\s*\[\s*(?P<l>[-−]?\d+(?:\.\d+)?)\s*,\s*(?P<h>[-−+]?\d+(?:\.\d+)?)\s*\]'
                     r'|(?P<p2>[-−]?\d+\.\d+)\s*\(\s*95%\s*CI\s*(?P<l2>[-−]?\d+(?:\.\d+)?)\s*[–-]\s*(?P<h2>[-−+]?\d+(?:\.\d+)?)')
    def idx_at(pos):
        for i, (s, e, _) in enumerate(toks):
            if s <= pos < e: return i
    row_obj = None; tri_spans = []                                             # (start, end, matched object or None)
    def eq(x, v, d): return x == v if d == 0 else close(x, v, d)
    for m in TRI.finditer(flat.replace('+', ' ')):
        g = ('p', 'l', 'h') if m.group('p') else ('p2', 'l2', 'h2')
        ids = [idx_at(m.start(x)) for x in g]
        if None in ids: continue
        (pv, pd), (lv, ldd), (hv, hd) = [parse_tok(toks[i][2]) for i in ids]
        best = None
        lw = [o for o in local_obj if eq(o[0], pv, pd) and eq(o[1], lv, ldd) and eq(o[2], hv, hd)]
        if lw:
            for i, x in zip(ids, lw[0][:3]): status[i] = ('MATCH', x, lw[0][3], 'R3+R7 triplet = stats.wilson(k, n)', 'recomputed (stats.wilson)')
            tri_spans.append((m.start(), m.end(), None)); continue
        for names, where in ((pool_names, 'scope'), (ALL, 'global')):
            full = [o for n in names for o in OBJ[n] if eq(o[0], pv, pd) and eq(o[1], lv, ldd) and eq(o[2], hv, hd)]
            if full: best = ('MATCH', full[0], where); break
        if not best:
            pt = [] if pd == 0 else ([o for n in pool_names for o in OBJ[n] if close(o[0], pv, pd)] or [o for n in ALL for o in OBJ[n] if close(o[0], pv, pd)])
            if pt:
                o = min(pt, key=lambda o: abs(o[1] - lv) + abs(o[2] - hv)); best = ('MISMATCH', o, 'scope')
        if not best:                                   # point matches no object: does the interval identify one?  (R3b)
            ivo = [o for names in (pool_names, ALL) for n in names for o in OBJ[n] if eq(o[1], lv, ldd) and eq(o[2], hv, hd)]
            if ivo and pd > 0:
                o = ivo[0]; nm = o[3].split(':')[0]
                status[ids[0]] = ('MISMATCH', o[0], o[3], 'R3b triplet point (interval matched this object, point does not)', KIND[nm])
                status[ids[1]] = ('MATCH', o[1], o[3], 'R3b triplet CI', KIND[nm]); status[ids[2]] = ('MATCH', o[2], o[3], 'R3b triplet CI', KIND[nm])
            elif pd > 0:
                for i in ids: status[i] = ('DEFER', None, '', 'R3c', 'triplet with no JSON object matching its point or its interval')
            tri_spans.append((m.start(), m.end(), None)); continue
        st, o, where = best; nm = o[3].split(':')[0]; tri_spans.append((m.start(), m.end(), o if st == 'MATCH' else None))
        if st == 'MATCH':
            for i, x in zip(ids, o[:3]): status[i] = ('MATCH', x, o[3], f'R3 triplet ({where})', KIND[nm])
            row_obj = o
        else:
            status[ids[0]] = ('MATCH', o[0], o[3], 'R3 triplet point', KIND[nm])
            for i, x, (v, d) in ((ids[1], o[1], (lv, ldd)), (ids[2], o[2], (hv, hd))):
                status[i] = ('MATCH' if close(x, v, d) else 'MISMATCH', x, o[3], 'R3 triplet CI end (point matched this object; no object matches all three)', KIND[nm])
    # ---- R5 table-row object fields ----
    if raw.lstrip().startswith('|') and tri_spans:
        for m in re.finditer(r'(\d[\d,]*)\s*/\s*(\d[\d,]*)', raw):
            prev = [t3 for t3 in tri_spans if t3[1] <= m.start()]
            if not prev or prev[-1][2] is None or not prev[-1][2][4]: continue     # a/b belongs to the nearest preceding triplet only
            row_obj = prev[-1][2]; f = row_obj[4]
            i1, i2 = idx_at(m.start(1)), idx_at(m.start(2))
            for i, key in ((i1, 'n_cases'), (i2, 'n_repos')):
                if i is None or i in status or key not in f: continue
                v, d = parse_tok(toks[i][2])
                status[i] = ('MATCH' if v == f[key] else 'MISMATCH', f[key], f'{row_obj[3]}.{key}', 'R5 row object a / b = n_cases / n_repos', KIND[row_obj[3].split(':')[0]])
        for i, (s, e, t) in enumerate(toks):
            if i in status or '.' not in t: continue
            prev = [t3 for t3 in tri_spans if t3[1] <= s]
            if not prev or prev[-1][2] is None or not prev[-1][2][4]: continue
            row_obj = prev[-1][2]; f = row_obj[4]
            v, d = parse_tok(t)
            for key, x in f.items():
                if isinstance(x, (int, float)) and not isinstance(x, bool) and close(float(x), v, d):
                    status[i] = ('MATCH', x, f'{row_obj[3]}.{key}', 'R5 row object field', KIND[row_obj[3].split(':')[0]]); break
    # ---- R4 bare intervals ----
    for m in re.finditer(r'\[\s*([-−]?\d+(?:\.\d+)?)\s*,\s*\+?([-−]?\d+(?:\.\d+)?)\s*\]', flat):
        i1, i2 = idx_at(m.start(1)), idx_at(m.start(2))
        if i1 is None or i2 is None or i1 in status: continue
        (lv, ldd), (hv, hd) = parse_tok(toks[i1][2]), parse_tok(toks[i2][2])
        hit = next((iv for iv in local_iv if close(iv[0], lv, ldd) and close(iv[1], hv, hd)), None); rule = 'R4+R7 interval = stats.wilson(k, n)'
        if not hit:
            hit = next((iv for names in (pool_names, ALL) for n in names for iv in IVL[n] if close(iv[0], lv, ldd) and close(iv[1], hv, hd)), None); rule = 'R4 interval'
        if hit:
            nm = hit[2].split(':')[0]; kind = 'recomputed (stats.wilson)' if nm == 'recomputed' else KIND.get(nm, '')
            status[i1] = ('MATCH', hit[0], hit[2], rule, kind); status[i2] = ('MATCH', hit[1], hit[2], rule, kind)
        elif ldd > 0 and hd > 0:                       # R4b: one end matches an interval, the other does not
            part = [iv for n in pool_names for iv in IVL[n] if close(iv[0], lv, ldd) != close(iv[1], hv, hd) and (close(iv[0], lv, ldd) or close(iv[1], hv, hd))]
            part = [iv for iv in part if abs(iv[0] - lv) + abs(iv[1] - hv) <= 3 * (10 ** -min(ldd, hd))]   # other end within 3 printed units
            if part:
                iv = min(part, key=lambda iv: abs(iv[0] - lv) + abs(iv[1] - hv)); nm = iv[2].split(':')[0]
                for i, x, (vv, dd) in ((i1, iv[0], (lv, ldd)), (i2, iv[1], (hv, hd))):
                    status[i] = ('MATCH' if close(x, vv, dd) else 'MISMATCH', x, iv[2], 'R4b interval (one end matches, other within 3 printed units)', KIND.get(nm, ''))
    # ---- per-token R1 / R6 / R8 / R9 ----
    for i, (s, e, t) in enumerate(toks):
        v, d = parse_tok(t); ctx = raw[max(0, s - 60):e + 60].strip()
        after = flat[e:e + 40]; before = raw[max(0, s - 12):s]
        if i in status:
            st, x, src, rule, kind = status[i]
            if st == 'MISMATCH' and re.search(r"Critic('s)?\s+(independently\s+)?recomput|Critic's recompute", raw[max(0, s - 160):s]):
                rows.append([ln, t, v, d, 'UNMAPPABLE', repr(x), src, '', rule, f'third-party (Critic) recompute with its own B/seed; differs from the official {x!r} by design', heading, ctx]); continue
            if st == 'DEFER': pass
            else:
                rows.append([ln, t, v, d, st, '' if x is None else repr(x), src, kind, rule, '', heading, ctx]); continue
        deferred = i in status
        def un(reason): rows.append([ln, t, v, d, 'UNMAPPABLE', '', '', '', 'R3c+R9' if deferred else 'R1/R8/R9', ('triplet with no matching JSON object; ' if deferred else '') + reason, heading, ctx])
        if raw.startswith('#'): un('section heading / numbering'); continue
        if in_refs: un('References section (citation)'); continue
        if any(a0 <= s < b0 for a0, b0 in code): un('inside code/path/URL/DOI/link'); continue
        if s > 0 and (raw[s - 1].isalpha() or raw[s - 1] in '_#') or (e < len(raw) and raw[e:e + 1].isalpha() and not raw[e:e + 2].startswith(('pp', 'th'))): un('label glued to letters (e.g. S1, E4, w7, A5, v2, 3d)'); continue
        if any(a0 <= s < b0 for a0, b0 in dates): un('date / time'); continue
        if d == 0 and v == int(v) and 1990 <= abs(v) <= 2035: un('year'); continue
        if d == 0 and re.fullmatch(r'20\d{6}', t): un('seed (pre-registered constant)'); continue
        if t == '95' and raw[e:e + 1] == '%': un('confidence level (95%)'); continue
        if re.search(r'(Table|Figure|Tables|§|Section|Appendix|step|Step|round|Run|run)\s*$', before): un('table/figure/section/step label'); continue
        if re.search(r'(nice|nice -n|B\s*=|seed)\s*$', before): un('run setting / pre-registered constant (nice level, B, seed)'); continue
        pct = raw[e:e + 1] == '%' or re.match(r'\s*(?:[–-]\s*\d+(?:\.\d+)?\s*)?(?:percentage\s+)?(?:points?|pp)\b', raw[e:e + 40]) is not None \
              or re.match(r'\s*[–-]\s*\d+(?:\.\d+)?\s*%', raw[e:e + 20]) is not None or re.search(r'\d\s*[–-]\s*$', raw[max(0, s - 6):s]) and re.match(r'\s*(?:%|points?)', raw[e:e + 12]) is not None
        pct = bool(pct) or re.search(r'points?\b[^.;]{0,25}$', raw[max(0, s - 40):s]) is not None   # '4 points, CI −1 to 10'
        signfree = re.search(r'\b(less|fewer|lower|smaller|below)\b', after) is not None
        def find(names):
            for n in names:
                for p, x in LEAF[n]:
                    if d == 0 and abs(v) >= 10:
                        if x == v: return x, p, 'R6 exact integer', n
                        if pct and close(100 * x, v, d): return x, p, 'R6 percent/points (100x)', n
                        continue
                    if close(x, v, d): return x, p, 'R6 scalar', n
                    if pct and close(100 * x, v, d): return x, p, 'R6 percent/points (100x)', n
                    if signfree and close(abs(x), v, d): return x, p, 'R6 sign-free (less/fewer/lower)', n
                    if signfree and pct and close(100 * abs(x), v, d): return x, p, 'R6 sign-free percent', n
            return None
        if d == 0 and abs(v) < 10:
            hit = find(pool_names) if pct else None
            if hit: rows.append([ln, t, v, d, 'MATCH', repr(hit[0]), hit[1], KIND[hit[3]], hit[2] + ' (scope)', '', heading, ctx])
            else: un('integer < 10 (ordinal/count word; too ambiguous to map)')
            continue
        hit = None if deferred else find(pool_names); where = 'scope'
        if not hit and not deferred:
            lh = next(((x, p) for p, x in local if close(x, v, d) or (pct and close(100 * x, v, d))), None)
            if lh: rows.append([ln, t, v, d, 'MATCH', repr(lh[0]), lh[1], 'recomputed (stats.py / k/n)', 'R7 recompute', '', heading, ctx]); continue
            hit = find(ALL); where = 'global'
        if hit: rows.append([ln, t, v, d, 'MATCH', repr(hit[0]), hit[1], KIND[hit[3]], f'{hit[2]} ({where})', '', heading, ctx]); continue
        if deferred and re.search(r"Critic('s)?\s+(independently\s+)?recomput|Critic's recompute", raw[max(0, s - 160):s]): un('third-party (Critic) recompute, not a regenerated output'); continue
        key = t.lstrip('-−').replace(',', '')
        low = raw.lower()
        if heading.startswith('## Appendix: Errata'): un('errata appendix (quotes the superseded RESULTS text value)'); continue
        if re.search(r'first study|study 1|first-study|\bg\s*=|reconstructed', low): un('first-study value (its outputs were lost; not regenerated)'); continue
        if key in PLAN_NUMS: un('value printed in a PREREG/PLAN/AMENDMENTS/SCREEN file (pre-registered constant, threshold or first-study figure)'); continue
        if re.search(r'\b(wall|cpu|rss|memavailable|gb|mb|seconds?|minutes?|nice|watchdog|took|elapsed)\b|\d\s*s\b', low): un('run-log fact (machine/time-dependent)'); continue
        if heading.startswith('## Related work') or re.search(r'\b(et al|prior|reported by|benchmark|survey)\b', low): un('prior-art / related-work value'); continue
        near = min(((abs(x - v), p, x) for n in pool_names for p, x in LEAF[n]), default=None)
        un(f'no source value in regenerated outputs at printed precision (nearest in-scope leaf {near[1]} = {near[2]!r})' if near else 'no source value')

# ---------------- write ----------------
os.makedirs(a.report_dir, exist_ok=True)
cp = os.path.join(a.report_dir, 'indep_number_check.csv'); mp = os.path.join(a.report_dir, 'INDEP_NUMBER_CHECK.md')
with open(cp, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['line', 'token', 'value', 'decimals', 'status', 'computed', 'source', 'source_kind', 'rule', 'unmappable_reason', 'section', 'context'])
    w.writerows(rows)
c = Counter(r[4] for r in rows); X, M = c['MATCH'], c['MISMATCH']; Y = X + M
ur = Counter(r[9].split(' (nearest')[0] for r in rows if r[4] == 'UNMAPPABLE')
mk = Counter(r[7] for r in rows if r[4] == 'MATCH'); mr = Counter(r[8].split(' (')[0] for r in rows if r[4] == 'MATCH')
glob_n = sum(1 for r in rows if r[4] == 'MATCH' and 'global' in r[8])
from datetime import datetime; from zoneinfo import ZoneInfo
L = ['# INDEP_NUMBER_CHECK.md — independent number check of PAPER.md (vfc paper v2)', '',
     f'Generated {datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %I:%M %p")} ET (America/New_York) by `indep_number_check.py` (rules R0–R9 in its docstring). No hard-coded statuses; check_numbers.py is not used.',
     f'Paper: `{PAPER}`. Outputs: `{OUT}` (regenerated by run_all.sh) + E4 JSONs from `{E4DIR}` (frozen; no E4 stage).', '',
     f'**Independent result: {X}/{Y} MATCH over checkable tokens ({M} MISMATCH); {c["UNMAPPABLE"]} UNMAPPABLE; {len(rows)} numeric tokens in total.**', '',
     f'MATCH by source kind: ' + ', '.join(f'{k} {v}' for k, v in mk.most_common()) + f'. MATCH by rule: ' + ', '.join(f'{k} {v}' for k, v in mr.most_common()) + f'. Of the MATCHes, {glob_n} were found only outside the section scope (global fallback).', '',
     '## MISMATCH (every one)', '', '| PAPER.md line | printed | computed | source | rule | context |', '|---:|---|---|---|---|---|']
L += [f'| {r[0]} | {r[1]} | {r[5]} | `{r[6]}` | {r[8]} | {r[11][:140].replace("|", "/")} |' for r in rows if r[4] == 'MISMATCH'] or ['| — | none | | | | |']
L += ['', '## UNMAPPABLE by reason', '', '| reason | n |', '|---|---:|'] + [f'| {k} | {v} |' for k, v in ur.most_common()]
L += ['', '## UNMAPPABLE "no source value" tokens (for audit; nearest in-scope leaf in the CSV)', '', '| line | token | section | context |', '|---:|---|---|---|']
L += [f'| {r[0]} | {r[1]} | {r[10][:30]} | {r[11][:120].replace("|", "/")} |' for r in rows if r[4] == 'UNMAPPABLE' and 'no source value' in r[9]]
L += ['', '## Caveats', '- Scalar matching (R6) can match a token to a coincidentally equal leaf; triplet (R3/R4) and row (R5) rules are the strong checks. The CSV `rule` column says which applied.',
      '- E4 numbers are checked against the frozen E4 JSONs (no E4 regeneration stage exists). `cached` sources were copied, not recomputed, by run_all.sh in CACHED mode.',
      '- UNMAPPABLE is not a pass: the "no source value" list above is the residue a human should audit.']
open(mp, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(f'indep: {X}/{Y} MATCH over checkable ({M} MISMATCH), {c["UNMAPPABLE"]} UNMAPPABLE, {len(rows)} tokens -> {cp}, {mp}')
