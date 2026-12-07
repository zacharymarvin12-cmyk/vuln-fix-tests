"""Outcome-blind SE for D = P(test file touched | security fix) - P(test touched | same-repo matched bug fix).
Uses only per-repo security-fix COUNTS from OSV (no commit contents). p and tau are labelled assumptions."""
import zipfile, json, re, glob, collections, math, random
pat = re.compile(r'https://github\.com/([^/]+/[^/]+)/commit/([0-9a-f]{7,40})'); fx = set()
for f in glob.glob('data/osv_*.zip'):
    z = zipfile.ZipFile(f)
    for n in z.namelist():
        d = json.loads(z.read(n))
        if d.get('withdrawn'): continue
        for r in d.get('references', []):
            m = pat.match(r.get('url', ''))
            if m and r.get('type') in ('FIX', 'WEB', 'PACKAGE'): fx.add((m.group(1).lower(), m.group(2)[:12]))
cnt = collections.Counter(r for r, _ in fx); frame = sorted(r for r, v in cnt.items() if v >= 5)
random.seed(20261118); out = {'frame_repos_ge5': len(frame)}
for R in (100, 200):
    S = random.sample(frame, R); ns = [min(cnt[r], 30) for r in S]
    for p in (0.3, 0.5):
        for tau in (0.15, 0.25):
            W = sum(ns); var = sum(n * n * (p * (1 - p) * (1 / n + 1 / (5 * n)) + tau ** 2) for n in ns) / W ** 2
            # equal-repo weights alternative
            var_eq = sum((p * (1 - p) * (1 / n + 1 / (5 * n)) + tau ** 2) for n in ns) / R ** 2
            out[f'R{R}_p{p}_tau{tau}'] = {'n_sec_commits': W, 'SE_commitweighted': round(math.sqrt(var), 4), 'SE_repoequal': round(math.sqrt(var_eq), 4)}
print(json.dumps(out, indent=1)); json.dump(out, open('logs_power.json', 'w'), indent=1)
