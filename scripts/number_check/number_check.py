#!/usr/bin/env python3
"""number_check.py -- scripted paper-number checker (Analyst, 28 Nov 2026, America/New_York). Stdlib only.

Replaces hand-maintained number_check.md files. Every number in the paper source (md or tex) is tokenised and classified
against the result JSONs named in a per-paper config. No status is hard-coded: each MATCH/MISMATCH is decided by comparing the
printed token with a value read from the JSONs (or a derived value defined in the config).

usage:
  number_check.py CONFIG.json [--paper P] [--root R] [--perturb D] [--write-lock] [--report OUT.md] [--tsv OUT.tsv]
    discover mode (default): classify every token; prints MATCH / MISMATCH / UNMAPPED / EXCLUDED counts.
    --write-lock          : write the lock file (config "lock", per paper) pinning each MATCH token to its JSON path(s).
    lock mode is automatic when the lock exists: every pinned token must still equal >=1 pinned path at printed precision
                            (else MISMATCH); tokens in the paper but not in the lock are NEW, locked tokens absent are GONE.
    --perturb D           : mutation control: add D to every numeric JSON leaf (and derived value) before matching.
    --perturb-path P      : single-leaf control: move only pool path P (v -> v + 0.137 + 0.5|v|) before pooling and deriving.
 Pins: a MATCH's candidates are ordered by config "pin_prefer" (first rule whose section_re matches the token's section; rank =
    index of the first of its path_re regexes (string or ordered list) the path matches, unmatched last), then closeness, then path;
    the lock pins the first. pin_audit.py audits them.
  exit 0 iff (lock mode) MISMATCH == NEW == GONE == 0, or (discover mode) MISMATCH == 0.

Rules per token (in order):
 R0 tokens: maximal numbers with optional thousands commas and decimals; '-', U+2212 or '+' is a sign only if the previous char is
    not alphanumeric. Printed decimals d are kept. Text inside `code` / \\texttt{} / URLs / paths is removed first.
 R1 EXCLUDED(structural): heading lines, glued to a letter or one of _^:/#\\ (labels D9, E1, P10, H2), ISO dates, dotted versions,
    years 1900-2099 (and 'YYYY-YY' tails), day-of-month next to a month name, DOI/zenodo ids, the 95 of '95% CI'.
 R2 EXCLUDED(external): tokens in sections whose heading matches config "external_sections" (intro / references / prior art).
 R3 triplets 'est [lo, hi]', 'est (95% CI [lo, hi])', 'est | [lo, hi]', 'est (95% CI lo to hi)': MATCH if one numeric list in the
    pool has est, lo, hi equal at printed precision (scale 1 or 100). If some list matches the point but not the interval, or the
    interval but not the point, all three tokens are MISMATCH (expected = that list).
 R4 scalars: |x - v*s| <= 0.5*10^-d + 1e-9 against any pool value, s = 1, or s in {1,100} when '%'/'pp' follows; integers exact,
    except an integer followed by '%'/'pp' may also match a non-integer pool fraction at s = 100 (e.g. '65%' from 0.6502); such matches are MATCH_WEAK.
 R5 EXCLUDED(small-int): integers with |x| < 10 (count words; a pool match for them cannot fail meaningfully). A scalar MATCH
    with one significant digit, or after about/roughly/~, is counted as MATCH_WEAK. Config "scope" restricts which result files
    a section's tokens may match (first section_re that matches the current heading; derived values are always in scope).
 R5b DECLARED: config "declared_nonjson" entries (printed forms + a line regex + a reason) mark figures whose source is not a
    result JSON (e.g. a .npz, a pre-registered threshold). They are reported, never matched, and cannot become MATCH.
 R6 TEXT: an unmatched token whose unsigned printed form appears verbatim as a number in one of the config "text_sources"
    (PREREG / RESULTS / review docs). A weak, non-numeric check: it says only that the figure is printed in a named doc.
 R7 else UNMAPPED (no source found by the script; listed in the TSV for a reader).
 Pool: numeric leaves of the config "results" files (keys in "exclude_keys", e.g. cpu_s/wall_s/mem, are dropped: machine fields
    cannot fail meaningfully), numeric lists of length >= 3 and dicts holding a config "triplet_keys" triple (default est/lo/hi,
    est/ci_lo/ci_hi, rho/ci_lo/ci_hi, point/lo/hi, mean/lo/hi) as triplet candidates, and config "derived" expressions
    (may read config "aux" JSONs and "aux_csv" CSVs, which are not pooled themselves).
A MATCH is a value match at printed precision; the discover mode is permissive (a token may match an unrelated leaf). The lock
pins ONE path per token (the closest value; triplets: the first full-match list; ties by path name) and lock mode checks only
that path, so a later change of either the paper or the JSON fails the check. Tokens with >1 candidate path are counted as
'ambiguous'; their pin may be an unrelated leaf with the same rounded value (see the TSV).
"""
import json, re, sys, os, hashlib, argparse, csv, math

DEFAULT_TRIPLE_KEYS = [['est', 'lo', 'hi'], ['est', 'ci_lo', 'ci_hi'], ['rho', 'ci_lo', 'ci_hi'], ['point', 'lo', 'hi'], ['mean', 'lo', 'hi']]

MONTHS = r'(?:January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)'

def load_cfg(p):
    c = json.load(open(p)); c['_dir'] = os.path.dirname(os.path.abspath(p)); return c

def resolve_path(o, rest):
    """(container, key) for a pool path tail like 'a.b[1]' (keys may contain '.'), or None."""
    if rest == '': return None
    if rest.startswith('['):
        i = int(rest[1:rest.index(']')]); r = rest[rest.index(']') + 1:]
        return (o, i) if r == '' else resolve_path(o[i], r.lstrip('.'))
    if not isinstance(o, dict): return None
    for k in sorted(o, key=len, reverse=True):
        if rest == k: return (o, k)
        if rest.startswith(k) and rest[len(k)] in '.[':
            return resolve_path(o[k], rest[len(k):].lstrip('.')) if rest[len(k)] == '.' else resolve_path(o[k], rest[len(k):])
    return None

def leaf_bump(v):
    return v + 0.137 + 0.5 * abs(v)      # breaks rounding at any printed precision and scale (x1, x100, integers)

def build_pool(cfg, root, D, perturb_path=None):
    J = {}; scal = []; lists = []
    ex = set(cfg.get('exclude_keys', []))
    for lab, rel in cfg['results'].items():
        J[lab] = json.load(open(os.path.join(root, rel)))
    if perturb_path:                                      # single-leaf control: move one JSON leaf before pooling/deriving
        lab, _, rest = perturb_path.partition('.')
        m = re.fullmatch(r'(.*)\{(\w+),(\w+),(\w+)\}', rest)
        targets = [f'{m.group(1)}.{k}' for k in m.groups()[1:]] if m else [rest]
        for tp in targets:
            h = resolve_path(J.get(lab), tp)
            if h is None: sys.exit(f'--perturb-path: cannot resolve {perturb_path}')
            c, k = h
            if isinstance(c[k], list): c[k] = [leaf_bump(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else x for x in c[k]]
            else: c[k] = leaf_bump(c[k])
    TK = cfg.get('triplet_keys', DEFAULT_TRIPLE_KEYS)
    isnum = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    def walk(o, p):
        if isinstance(o, dict):
            for a_, b_, c_ in TK:                         # dict-shaped intervals {est, lo, hi} are triplet candidates too
                if all(k in o and isnum(o[k]) for k in (a_, b_, c_)):
                    lists.append((f'{p}{{{a_},{b_},{c_}}}', [o[a_] + D, o[b_] + D, o[c_] + D]))
            for k, v in o.items():
                if k in ex: continue
                walk(v, f'{p}.{k}')
        elif isinstance(o, list):
            nums = [x for x in o if isinstance(x, (int, float)) and not isinstance(x, bool)]
            if len(o) >= 3 and len(nums) >= 3 and all(isnum(x) for x in o[:3]):
                lists.append((p, [o[0] + D, o[1] + D, o[2] + D]))
            for i, v in enumerate(o): walk(v, f'{p}[{i}]')
        elif isinstance(o, (int, float)) and not isinstance(o, bool):
            if not math.isfinite(o): return             # NaN/inf leaves (e.g. an undefined CI) can't be a printed number
            scal.append((p, o + D))
    for lab, d in J.items(): walk(d, lab)
    for lab, rel in cfg.get('aux', {}).items():          # loaded for derived expressions only, not pooled
        J[lab] = json.load(open(os.path.join(root, rel)))
    for lab, rel in cfg.get('aux_csv', {}).items():      # CSV rows (list of dicts of strings), for derived expressions only
        J[lab] = list(csv.DictReader(open(os.path.join(root, rel), newline='')))
    for rel in cfg.get('text_sources', []):
        tx = open(os.path.join(root, rel), encoding='utf-8', errors='replace').read()
        for m in re.finditer(r'(?<![\w.])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(?![\w])', tx):
            TEXTNUMS.setdefault(m.group(1).replace(',', ''), rel)
    env = {'J': J, 'abs': abs, 'min': min, 'max': max, 'len': len, 'set': set, 'sum': sum, 'sorted': sorted, 'float': float, 'int': int, '__builtins__': {}}
    for name, expr in cfg.get('derived', {}).items():
        v = eval(expr, env)
        if isinstance(v, (list, tuple)): lists.append((f'derived.{name}', [x + D for x in v[:3]]))
        else: scal.append((f'derived.{name}', v + D))
    return J, scal, lists

def get_path(J, scal, lists, path):
    for p, v in scal:
        if p == path: return v
    for p, l in lists:
        if p == path: return l
    return None

def detex(s):
    s = re.sub(r'(?<!\\)%.*', '', s)      # tex comments: strip BEFORE '\\%' becomes '%' (else everything after '44.6\\%' was dropped)
    s = re.sub(r'\\texttt\{[^}]*\}|\\url\{[^}]*\}|\\href\{[^}]*\}|\\path\{[^}]*\}|\\(?:label|ref|cite[tp]?|eqref|includegraphics)(?:\[[^\]]*\])?\{[^}]*\}', ' ', s)
    s = s.replace('{,}', ',').replace('\\%', '%').replace('\\,', '').replace('\\;', ' ').replace('~', ' ').replace('---', '\u2014').replace('--', '\u2013')
    s = re.sub(r'\$([^$]*)\$', lambda m: m.group(1).replace('-', '\u2212'), s)
    s = s.replace('\\times', '\u00d7').replace('\\le', '\u2264').replace('\\ge', '\u2265')
    s = s.replace('&', '|').replace('\\\\', ' ')
    return s

def norm(s):
    return s.replace('\u2212', '-').replace('\u2013', '\u2013')

NUM = re.compile(r'(?<![\w.])([-+\u2212]?)(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)(?![\w])')

def tokens(text, is_tex, ext_re):
    """yield dicts: line, col, sign, raw, value, d, unit_text, excluded reason or None, section"""
    out = []; sec = ''; in_ext = False
    lines = text.split('\n')
    fm_end = 0; fm_abs = False                                            # markdown YAML front matter (--- ... ---) is preamble
    if not is_tex and lines and lines[0].strip() == '---':
        for j in range(1, len(lines)):
            if lines[j].strip() in ('---', '...'): fm_end = j + 1; break
    for ln, line in enumerate(lines, 1):
        raw = line
        if ln <= fm_end:                                  # YAML 'abstract:' block (indented lines) is section 'Abstract', scanned as body text
            if re.match(r'abstract:\s*[|>]?[-+]?\s*$', line): fm_abs = True; out.extend(_scan(line, ln, sec, 'preamble')); continue
            if fm_abs and line.strip() and not line[:1].isspace(): fm_abs = False
            if not fm_abs or ln == fm_end:
                out.extend(_scan(line, ln, sec, 'preamble')); continue
            line = re.sub(r'`[^`]*`', lambda m: ' ' * len(m.group(0)), line)
            line = re.sub(r'https?://\S+|doi:\S+|10\.\d{4,}/\S+|\S+/\S+\.(?:json|py|md|tex|csv|sha256|txt|npz|npy|log|pdf)\b', lambda m: ' ' * len(m.group(0)), line)
            out.extend(_scan(line, ln, 'Abstract', None)); continue
        if is_tex:
            if re.match(r'\s*\\begin\{abstract\}', line): sec = 'Abstract'; in_ext = False
            if re.match(r'\s*\\end\{abstract\}', line): sec = ''
            if re.match(r'\s*\\(?:sub)*section\*?\{', line):
                sec = re.sub(r'.*?\{', '', line, count=1); in_ext = bool(ext_re and re.search(ext_re, sec, re.I))
                out.extend(_scan(line, ln, sec, 'heading')); continue
            if re.match(r'\s*\\(?:documentclass|usepackage|bibliographystyle|bibliography|newcommand|renewcommand|setlength|geometry|hypersetup|setstretch|linespread)', line):
                out.extend(_scan(line, ln, sec, 'preamble')); continue
            line = detex(line)
        else:
            if line.startswith('#'):
                sec = line.lstrip('#').strip(); in_ext = bool(ext_re and re.search(ext_re, sec, re.I))
                out.extend(_scan(line, ln, sec, 'heading')); continue
            line = re.sub(r'`[^`]*`', lambda m: ' ' * len(m.group(0)), line)
        line = re.sub(r'https?://\S+|doi:\S+|10\.\d{4,}/\S+|\S+/\S+\.(?:json|py|md|tex|csv|sha256|txt|npz|npy|log|pdf)\b', lambda m: ' ' * len(m.group(0)), line)
        out.extend(_scan(line, ln, sec, 'external' if in_ext else None))
    return out

def _scan(line, ln, sec, forced):
    res = []
    for m in NUM.finditer(line):
        sgn, body = m.group(1), m.group(2)
        st = m.start(2)
        if sgn and m.start(1) > 0 and line[m.start(1) - 1].isalnum(): sgn = ''   # '2020-25', '1.6-1.8'
        prev = line[m.start(1) - 1] if m.start(1) > 0 else ' '
        nxt = line[m.end():m.end() + 1]
        v = float(body.replace(',', '')); d = len(body.split('.')[1]) if '.' in body else 0
        if sgn in ('-', '\u2212'): v = -v
        t = {'line': ln, 'col': st, 'printed': (sgn.replace('\u2212', '-') + body), 'value': v, 'd': d, 'section': sec,
             'after': line[m.end():m.end() + 14], 'before': line[max(0, m.start() - 60):m.start()], 'status': None, 'why': '', 'paths': [],
             'span': (m.start(), m.end()), 'value_str': body.replace(',', '')}
        r = forced
        if r is None:
            if prev.isalpha() or prev in '_^:/#\\@' : r = 'structural:label'
            elif nxt in ('.',) and re.match(r'\.\d', line[m.end():m.end() + 2] or ''): r = 'structural:version'
            elif re.search(r'\d{4}-\d{2}-\d{2}', line[max(0, st - 8):m.end() + 8]): r = 'structural:date'
            elif d == 0 and 1900 <= abs(v) <= 2099 and not sgn and ',' not in body: r = 'structural:year'
            elif d == 0 and re.search(r'(?:19|20)\d\d[\u2013\u2212-]$', line[max(0, st - 5):st]): r = 'structural:year-tail'
            elif d == 0 and (re.match(r'\s*' + MONTHS, line[m.end():m.end() + 12]) or re.search(MONTHS + r'\s*$', line[max(0, st - 12):st])): r = 'structural:day'
            elif body == '95' and re.match(r'\s*%\s*(?:CI|confidence|interval)', line[m.end():m.end() + 16]): r = 'structural:95CI'
            elif re.search(r'(?:zenodo|records?|Notes?|Table|Figure|Fig\.|Section|Sect\.|§|Part|Errata|E-|Appendix|line|lines|round|R|Board|#)\s*$', line[max(0, st - 14):st]) and d == 0:
                r = 'structural:ref'
        if r:
            t['status'] = 'EXCLUDED'; t['why'] = r
        res.append(t)
    return res

def eq(t, v, scale=1):
    return abs(t['value'] - v * scale) <= 0.5 * 10 ** (-t['d']) + 1e-9

PCT_AFTER = r'\s*(?:(?:\u2013|--|-|to|\\textendash\{\})\s*[-+\u2212]?\d+(?:\.\d+)?\s*)?\\?(?:%|pp\b|percent|percentage|-?points?\b|pts?\b)'
PCT_BEFORE = r'(?:95\s*\\?%\s*)?\bCI\s*(?:[-+\u2212]?\d+\s*(?:\u2013|--|-|to|\\textendash\{\})\s*)?$'
def scales(t):                                           # percent context: '65%', '9 points', the first end of '4-13 points' / '18-29%',
    nxt = _TEXT['lines'][t['line']] if _TEXT.get('lines') and t['line'] < len(_TEXT['lines']) else ''
    after = t['after'] if t['after'].strip() else t['after'] + ' ' + nxt      # tex wraps: '13--16' / 'points' on the next line
    after = after if not re.match(r'\s*(?:\u2013|--|-|to|\\textendash\{\})\s*[-+\u2212]?\d+(?:\.\d+)?\s*$', after) else after + ' ' + nxt
    prv = _TEXT['lines'][t['line'] - 2] if _TEXT.get('lines') and t['line'] >= 2 else ''
    before = prv + ' ' + t['before']                                       # tex wraps: '95\\% CI' / '1--5)' on the next line
    pct = re.match(PCT_AFTER, after) or (t['d'] == 0 and re.search(PCT_BEFORE, before))   # and bare-integer ends of '95% CI 15-24'
    return (1, 100) if pct and t['d'] >= 0 else (1,)

TRIP_SEP = r'\s*(?:\||\(|,)?\s*(?:\(?\s*95\s*%\s*CI[:,]?\s*)?'

def in_scope(cfg, sec, path):
    for pre, sre in cfg.get('derived_scope', {}).items():   # optional: a derived value usable only in sections matching sre
        if path.startswith('derived.' + pre) and not re.search(sre, sec or '', re.I): return False
    for sc in cfg.get('scope', []):
        if re.search(sc['section_re'], sec or '', re.I):
            lab = path.split('.')[0].split('[')[0]
            return lab == 'derived' or lab in sc['labels']
    return True

def classify(text, is_tex, cfg, scal0, lists0):
    toks = tokens(text, is_tex, cfg.get('external_sections'))
    lines = _TEXT['lines']
    for dcl in cfg.get('declared_nonjson', []):          # can only DOWNGRADE a token to DECLARED (never to MATCH); context = previous + current line
        for t in toks:
            if t['status'] is None and t['printed'].lstrip('+') in dcl['printed'] and re.search(dcl['context_re'], ' '.join(lines[max(0, t['line'] - 2):t['line']])):
                t['status'] = 'DECLARED'; t['why'] = dcl['why']
    for t in toks:
        if t['status'] is None and t['d'] == 0 and abs(t['value']) < 10:
            if cfg.get('small_int_pct_sections') and re.search(cfg['small_int_pct_sections'], t['section'] or '', re.I) and len(scales(t)) > 1:
                continue                                 # opt-in: small percent/points integers in these sections are checked (fraction x100 only)
            t['status'] = 'EXCLUDED'; t['why'] = 'small-int'
    PP = cfg.get('pin_prefer', [])                       # hand pin fixes: [{section_re, path_re}], first rule matching the section wins
    def ruleok(r, t):                                    # optional context_re on the token's line + context_back previous lines (tex: context_back_tex)
        if 'after_re' in r and not re.match(r['after_re'], t['after']): return False
        if 'context_re' not in r: return True
        back = r.get('context_back_tex', r.get('context_back', 1)) if _TEXT.get('tex') else r.get('context_back', 1)
        return bool(re.search(r['context_re'], ' '.join(lines[max(0, t['line'] - 1 - back):t['line']])))
    def pref(t, p):                                      # context rules (with context_re) rank first when p matches one of their regexes,
        sec = t['section']                               # otherwise fall through to the first plain rule matching the section
        for r in PP:
            if not (re.search(r['section_re'], sec or '', re.I) and ruleok(r, t)): continue
            pr = r['path_re'] if isinstance(r['path_re'], list) else [r['path_re']]
            k = next((i for i, x in enumerate(pr) if re.search(x, p)), None)
            if 'context_re' in r:
                if k is not None: return (0, k)
                continue
            return (1, k if k is not None else len(pr))
        return (1, 0)
    SC = {}
    def pools(sec):
        if sec not in SC:
            SC[sec] = ([(p, v) for p, v in scal0 if in_scope(cfg, sec, p)], [(p, l) for p, l in lists0 if in_scope(cfg, sec, p)])
        return SC[sec]
    byline = {}
    for t in toks: byline.setdefault(t['line'], []).append(t)
    # R3 triplets: est, then lo, hi as the next two live tokens on the line with only separators between
    for ln, ts in byline.items():
        live = [t for t in ts if t['status'] is None]
        i = 0
        while i + 2 < len(live):
            a, b, c = live[i], live[i + 1], live[i + 2]
            g1 = text_between(a, b); g2 = text_between(b, c)
            ok1 = re.fullmatch(r'\s*(?:pp|%)?\s*[\(\|,;]?\s*(?:95\s*%\s*CI[:,]?\s*)?\(?\s*\[\s*|\s*(?:pp|%)?\s*[\(,]?\s*95\s*%\s*CI[:,]?\s*', g1 or '') is not None
            ok2 = re.fullmatch(r'\s*(?:pp|%)?\s*(?:,|to|\u2013|\u2014)\s*', g2 or '') is not None
            if ok1 and ok2 and a['d'] > 0:
                scal, lists = pools(a['section'])
                sc = scales(a) if scales(c) == (1,) else (1, 100)
                full = [p for p, l in lists for s in sc if eq(a, l[0], s) and eq(b, l[1], s) and eq(c, l[2], s)]
                if full:
                    full = sorted(set(full), key=lambda p: (pref(a, p), p))
                    for t, k in ((a, 0), (b, 1), (c, 2)): t['status'] = 'MATCH'; t['why'] = f'triplet[{k}]'; t['paths'] = full[:16]; t['trip'] = k
                else:
                    part = [(p, l) for p, l in lists for s in sc if (eq(a, l[0], s) and not (eq(b, l[1], s) and eq(c, l[2], s))) or (not eq(a, l[0], s) and eq(b, l[1], s) and eq(c, l[2], s))]
                    if part:
                        p, l = part[0]
                        for t, k in ((a, 0), (b, 1), (c, 2)):
                            t['status'] = 'MISMATCH'; t['why'] = f'triplet partial vs {p} = [{l[0]:.6g}, {l[1]:.6g}, {l[2]:.6g}]'; t['paths'] = [p]; t['trip'] = k
                    else:
                        i += 1; continue
                i += 3; continue
            i += 1
    for t in toks:
        if t['status'] is not None: continue
        scal, lists = pools(t['section'])
        if t['d'] == 0:
            if 100 in scales(t):                         # integer percent printed from a fraction ('65%' from 0.6502): weak.
                hit = [p for p, v in scal if float(v) != int(v) and eq(t, v, 100)]; t['pctint'] = bool(hit)
                # (2026-11-29) in percent context an integer leaf is never accepted: '13 points' is not a count of 13
            else:
                hit = [p for p, v in scal if float(v) == t['value']]
        else:
            hit = [p for p, v in scal for s in scales(t) if eq(t, v, s)]
        if hit:
            vals = dict(scal); hit = sorted(set(hit), key=lambda p: (pref(t, p), min(abs(t['value'] - vals[p] * s) for s in scales(t)), p))
            t['status'] = 'MATCH'; t['why'] = 'scalar'; t['paths'] = hit[:16]; continue
        if t['value_str'] in TEXTNUMS:
            t['status'] = 'TEXT'; t['why'] = 'verbatim in ' + TEXTNUMS[t['value_str']]; continue
        t['status'] = 'UNMAPPED'; t['why'] = ''
    for t in toks:
        if t['status'] == 'MATCH' and t['why'] == 'scalar':
            sig = len(t['value_str'].replace('.', '').lstrip('0'))
            if sig <= 1 or t.get('pctint') or re.search(r'(?:about|roughly|approximately|nearly|around|~|\u2248)\s*[-+\u2212]?$', t['before'][-16:], re.I):
                t['why'] = 'scalar-weak'
    return toks

_TEXT = {}
TEXTNUMS = {}
def text_between(a, b):
    line = _TEXT['lines'][a['line'] - 1]
    if not _TEXT['tex']:
        line = re.sub(r'`[^`]*`', lambda m: ' ' * len(m.group(0)), line)
    else:
        line = detex(line)
    line = re.sub(r'https?://\S+|doi:\S+|10\.\d{4,}/\S+|\S+/\S+\.(?:json|py|md|tex|csv|sha256|txt|npz|npy|log|pdf)\b', lambda m: ' ' * len(m.group(0)), line)
    return line[a['span'][1]:b['span'][0]]

def key_tokens(toks):
    seen = {}; keys = []
    for t in toks:
        k = f"{t['printed']}|{t['section'][:40]}"
        seen[k] = seen.get(k, 0) + 1; keys.append(f'{k}|{seen[k]}')
    return keys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('config'); ap.add_argument('--paper'); ap.add_argument('--root'); ap.add_argument('--perturb', type=float, default=0.0); ap.add_argument('--perturb-path')
    ap.add_argument('--write-lock', action='store_true'); ap.add_argument('--no-lock', action='store_true')
    ap.add_argument('--report'); ap.add_argument('--tsv')
    a = ap.parse_args()
    cfg = load_cfg(a.config)
    root = a.root or os.path.normpath(os.path.join(cfg['_dir'], cfg.get('root', '.')))
    papers = [a.paper] if a.paper else cfg['papers']
    J, scal, lists = build_pool(cfg, root, a.perturb, a.perturb_path)
    rc = 0; allsumm = []
    for paper in papers:
        pp = os.path.join(root, paper); text = open(pp, encoding='utf-8').read(); is_tex = paper.endswith('.tex')
        _TEXT['lines'] = text.split('\n'); _TEXT['tex'] = is_tex
        toks = classify(text, is_tex, cfg, scal, lists)
        keys = key_tokens(toks)
        lockp = os.path.join(cfg['_dir'], cfg.get('lock_prefix', 'LOCK') + '_' + re.sub(r'\W', '_', paper) + '.tsv')
        mode = 'discover'
        cnt = {'MATCH': 0, 'MATCH_WEAK': 0, 'MISMATCH': 0}
        if a.write_lock:
            with open(lockp, 'w') as f:
                f.write('# key\tline\tprinted\tstatus\twhy\tpaths\n')
                for k, t in zip(keys, toks):
                    f.write(f"{k}\t{t['line']}\t{t['printed']}\t{t['status']}\t{t['why']}\t{';'.join(t['paths'])}\n")
        elif os.path.exists(lockp) and not a.no_lock:
            mode = 'lock'
            lock = {}
            for row in open(lockp):
                if row.startswith('#'): continue
                k, ln, pr, st, why, paths = row.rstrip('\n').split('\t')
                lock[k] = (st, why, [p for p in paths.split(';') if p])
            cur = dict(zip(keys, toks))
            for k, t in cur.items():
                if k not in lock:
                    t['lock'] = 'NEW'; continue
                st, why, paths = lock[k]
                if st == 'MATCH':
                    ok = False
                    for p in paths[:1]:            # strict: only the pinned (closest) path counts
                        v = get_path(J, scal, lists, p)
                        if v is None: continue
                        if isinstance(v, list):
                            kk = int(re.search(r'\[(\d)\]', why).group(1)) if 'triplet' in why else 0
                            ok = ok or any(eq(t, v[kk], s) for s in (1, 100))
                        else:
                            ok = ok or (eq(t, v, 1) if t['d'] > 0 else float(v) == t['value']) or \
                                (100 in scales(t) and (t['d'] > 0 or float(v) != int(v)) and eq(t, v, 100))
                    t['lock'] = 'MATCH' if ok else 'MISMATCH'
                else:
                    t['lock'] = st
            gone = [k for k in lock if k not in cur]
            for t in toks:
                s = 'MATCH_WEAK' if (t['lock'] == 'MATCH' and t['why'] == 'scalar-weak') else t['lock']
                cnt[s] = cnt.get(s, 0) + 1
            cnt['GONE'] = len(gone); cnt.setdefault('NEW', 0)
            bad = cnt.get('MISMATCH', 0) + cnt.get('NEW', 0) + cnt['GONE']
            rc |= 1 if bad else 0
        if mode == 'discover':
            for t in toks:
                s = 'MATCH_WEAK' if t['why'] == 'scalar-weak' else t['status']
                cnt[s] = cnt.get(s, 0) + 1
            rc |= 1 if cnt.get('MISMATCH', 0) else 0
        ex = {}
        for t in toks:
            if t['status'] == 'EXCLUDED': ex[t['why']] = ex.get(t['why'], 0) + 1
        amb = sum(1 for t in toks if (t.get('lock', t['status']) == 'MATCH') and len(t['paths']) > 1)
        summ = {'paper': paper, 'paper_sha256': hashlib.sha256(text.encode()).hexdigest(), 'mode': mode, 'perturb': a.perturb, 'tokens': len(toks),
                'counts': cnt, 'excluded_by_reason': ex, 'ambiguous_matches': amb}
        allsumm.append(summ)
        print(json.dumps(summ))
        if a.tsv:
            tp = a.tsv if len(papers) == 1 else os.path.splitext(a.tsv)[0] + '_' + re.sub(r'\W', '_', paper) + '.tsv'
            with open(tp, 'w') as f:
                f.write('line\tprinted\tstatus\tlock\twhy\tpaths\tcontext\tsection\n')
                for t in toks:
                    ctx = t['before'][-40:].replace('\t', ' ')
                    f.write(f"{t['line']}\t{t['printed']}\t{t['status']}\t{t.get('lock','')}\t{t['why']}\t{';'.join(t['paths'])}\t{ctx}\t{(t['section'] or '')[:60]}\n")
    if a.report:
        with open(a.report, 'w') as f:
            f.write(f"# NUMBER_CHECK (scripted) -- {cfg.get('name','')}\n\nGenerated by `number_check.py` (sha256 {hashlib.sha256(open(__file__,'rb').read()).hexdigest()}),"
                    f" config sha256 {hashlib.sha256(open(a.config,'rb').read()).hexdigest()}. Do not edit by hand; rerun the script.\n\n")
            for s in allsumm:
                f.write(f"## {s['paper']} (sha256 {s['paper_sha256']})\n\nmode {s['mode']}, perturb {s['perturb']}, tokens {s['tokens']}\n\n")
                for k, v in sorted(s['counts'].items()): f.write(f"- {k}: {v}\n")
                f.write(f"- ambiguous MATCH (more than one JSON path): {s['ambiguous_matches']}\n- excluded by reason: {json.dumps(s['excluded_by_reason'])}\n\n")
            f.write(f"exit code {rc}\n")
    sys.exit(rc)

if __name__ == '__main__':
    main()
