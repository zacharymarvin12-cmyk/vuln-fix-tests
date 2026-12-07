"""E1 sample frame (outcome-blind). Streams the MoreFixes v4 dump (Zenodo 10.5281/zenodo.20776007, dump-2026-06-20.sql.gz,
md5 bdff6120f1e65626c77d42656162316e) and keeps ONLY: fixes(cve_id, hash, repo_url, rel_type, score),
commits(hash, repo_url, author_date, merge) and repository(repo_url, repo_language, commits_count).
file_change / method_change (file paths, diffs) are never parsed, so no test-touch information is read.
Writes data/e1_fixes.json (compact) and data/e1_frame.json (exclusions, eligible repos, seeded order, counts)."""
import collections, gzip, json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); CONF = os.path.dirname(HERE); FIRST = '/workspace/lab/c_vfc_tests'
DUMP = f'{HERE}/data/raw/morefixes_dump-2026-06-20.sql.gz'
SEED_E1 = 20261120; MIN_SCORE = 65          # MoreFixes' own reliability threshold (env.sample MIN_COMMIT_SCORE=65; 1337 = direct)
MIN_FIXES_E1 = 3; MIN_CASE_DATE = '2016-07-01'
KEEP = {'fixes': ('cve_id', 'hash', 'repo_url', 'rel_type', 'score'), 'commits': ('hash', 'repo_url', 'author_date', 'merge'),
        'repository': ('repo_url', 'repo_language', 'commits_count')}

def norm_repo(url):
    u = (url or '').strip().lower().removesuffix('/').removesuffix('.git')
    return u.split('github.com/', 1)[1] if 'github.com/' in u and u.count('/') >= 4 else None

def stream_tables(path=DUMP, keep=KEEP):
    out = {t: [] for t in keep}; cur = None; idx = None
    with gzip.open(path, 'rt', encoding='utf-8', errors='replace') as f:
        for line in f:
            if cur is None:
                if line.startswith('COPY public.'):
                    t = line[12:line.index(' ', 12)]
                    if t in keep:
                        cols = line[line.index('(') + 1:line.index(')')].split(', '); idx = [cols.index(c) for c in keep[t]]; cur = t
                    else: cur = '#skip'
                continue
            if line.startswith('\\.'): cur = None; continue
            if cur == '#skip': continue
            v = line.rstrip('\n').split('\t'); out[cur].append([None if v[i] == '\\N' else v[i] for i in idx])
    return out

def frame_exclusions():
    S1 = json.load(open(f'{FIRST}/data/sample_order.json'))                   # 900-repo OSV frame of both earlier studies
    repos = {r.lower() for r in S1['order']}
    prefixes = {a.lower()[:12] for r in S1['order'] for a in S1['advisory_commits'][r]}
    M = json.load(open(f'{CONF}/out/matched.json'))
    cases = {c['h'].lower() for c in M['cases']}                               # the 3,752 confirmatory cases (hash only)
    return repos, prefixes, cases

def build(tables, excl_repos, excl_prefixes, excl_cases, min_fixes=MIN_FIXES_E1, seed=SEED_E1):
    date = {}; lang = {}
    for h, u, d, m in tables['commits']:
        r = norm_repo(u)
        if r: date[(r, h.lower())] = (d or '')[:10]
    for u, l, n in tables['repository']:
        r = norm_repo(u)
        if r: lang[r] = l
    rel = collections.defaultdict(dict); allfix = collections.defaultdict(set); n_rows = collections.Counter()
    for cve, h, u, rt, sc in tables['fixes']:
        r = norm_repo(u); n_rows['rows'] += 1
        if not r or not h: n_rows['non_github_or_nohash'] += 1; continue
        h = h.lower(); allfix[r].add(h)
        if int(sc or 0) >= MIN_SCORE: rel[r].setdefault(h, {'direct': int(sc or 0) == 1337, 'cves': set()})['cves'].add(cve)
    counts = collections.Counter(); elig = {}
    for r, hs in sorted(rel.items()):
        counts['repos_reliable'] += 1
        if r in excl_repos: counts['repos_excluded_in_osv_frame'] += 1; continue
        keep = {}
        for h, v in hs.items():
            if h in excl_cases or h[:12] in excl_prefixes: counts['commits_excluded_osv_or_case'] += 1; continue
            d = date.get((r, h))
            if d and d < MIN_CASE_DATE: counts['commits_before_2016_07'] += 1; continue
            keep[h] = {'direct': v['direct'], 'cves': sorted(v['cves']), 'date': d}
        if len(keep) >= min_fixes: elig[r] = keep
        else: counts['repos_below_min_fixes'] += 1
    order = sorted(elig); random.Random(seed).shuffle(order)
    counts['repos_eligible'] = len(elig); counts['fix_commits_eligible'] = sum(len(v) for v in elig.values())
    counts['fix_commits_eligible_capped30'] = sum(min(30, len(v)) for v in elig.values())
    return {'seed': seed, 'min_score': MIN_SCORE, 'min_fixes': min_fixes, 'counts': dict(counts), 'rows': dict(n_rows),
            'order': order, 'fixes': elig, 'all_listed_fixes': {r: sorted(allfix[r]) for r in elig},
            'language': {r: lang.get(r) for r in elig}}

if __name__ == '__main__':
    T = stream_tables(); print({t: len(v) for t, v in T.items()}, flush=True)
    json.dump(T, open(f'{HERE}/data/e1_tables_min.json', 'w'))
    F = build(T, *frame_exclusions()); json.dump(F, open(f'{HERE}/data/e1_frame.json', 'w'))
    print(json.dumps({'counts': F['counts'], 'rows': F['rows']}, indent=1))
