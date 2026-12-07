"""Outcome-blind structure: OSV (GHSA/PYSEC/GO/RUSTSEC...) entries with a github.com fix-commit URL. No commit content is read."""
import zipfile, json, re, glob, collections
pat = re.compile(r'https://github\.com/([^/]+/[^/]+)/commit/([0-9a-f]{7,40})')
fixes = set(); per_eco = collections.Counter(); adv = 0
for f in glob.glob('data/osv_*.zip'):
    eco = f[9:-4]; z = zipfile.ZipFile(f)
    for n in z.namelist():
        d = json.loads(z.read(n)); hit = False
        if d.get('withdrawn'): continue
        for r in d.get('references', []):
            m = pat.match(r.get('url', ''))
            if m and r.get('type') in ('FIX', 'WEB', 'PACKAGE'):
                fixes.add((m.group(1).lower(), m.group(2)[:12])); hit = True
        adv += 1; per_eco[eco] += hit
repos = collections.Counter(r for r, _ in fixes)
out = {'advisories': adv, 'advisories_with_fix_commit_by_eco': dict(per_eco), 'distinct_fix_commits': len(fixes),
       'distinct_repos': len(repos), 'repos_ge3': sum(v >= 3 for v in repos.values()), 'repos_ge5': sum(v >= 5 for v in repos.values()),
       'commits_in_repos_ge3': sum(v for v in repos.values() if v >= 3), 'top_repo_share': round(repos.most_common(1)[0][1] / len(fixes), 4),
       'top5': repos.most_common(5)}
w = [v for v in repos.values()]; s = sum(w); out['kish_neff_repos'] = round(s * s / sum(x * x for x in w), 1)
print(json.dumps(out, indent=1)); json.dump(out, open('logs_structure.json', 'w'), indent=1)
