"""Outcome-blind repo -> OSV ecosystem map (E2 cells). Reads only OSV advisory metadata (../c_vfc_tests/data/osv_*.zip) and
the case list (repo, n_ctrl_issue) of ../out/matched.json; never reads y. Modal ecosystem = ecosystem with the most distinct
fix-commit prefixes referencing the repo; ties broken alphabetically. Writes out/eco_map.json and out/e2_cells.json (counts)."""
import collections, glob, json, re, zipfile, os
HERE = os.path.dirname(os.path.abspath(__file__))
_FIX = re.compile(r'https://github\.com/([^/]+/[^/]+)/commit/([0-9a-f]{7,40})')
def repo_ecosystems(osv_dir=f'{HERE}/../../c_vfc_tests/data'):
    cnt = collections.defaultdict(lambda: collections.defaultdict(set))
    for f in sorted(glob.glob(f'{osv_dir}/osv_*.zip')):
        eco = os.path.basename(f)[4:-4]; z = zipfile.ZipFile(f)
        for n in z.namelist():
            d = json.loads(z.read(n))
            if d.get('withdrawn'): continue
            for r in d.get('references', []):
                m = _FIX.match(r.get('url', ''))
                if m and r.get('type') in ('FIX', 'WEB', 'PACKAGE'):
                    cnt[m.group(1).lower().removesuffix('.git')][eco].add(m.group(2).lower()[:12])
    return {r: {e: len(s) for e, s in d.items()} for r, d in cnt.items()}
def modal(ecos): return sorted(ecos.items(), key=lambda x: (-x[1], x[0]))[0][0] if ecos else 'UNMAPPED'
if __name__ == '__main__':
    E = repo_ecosystems(); M = json.load(open(f'{HERE}/../out/matched.json'))
    emap = {r: modal(E.get(r.lower(), {})) for r in sorted({c['repo'] for c in M['cases']})}
    cells = collections.defaultdict(lambda: {'cases': 0, 'repos': set()})
    for c in M['cases']:
        if c['n_ctrl_issue'] > 0: e = emap[c['repo']]; cells[e]['cases'] += 1; cells[e]['repos'].add(c['repo'])
    out = {e: {'cases': v['cases'], 'repos': len(v['repos'])} for e, v in sorted(cells.items())}
    multi = sum(len(E.get(r.lower(), {})) > 1 for r in emap)
    json.dump(emap, open(f'{HERE}/out/eco_map.json', 'w'), indent=0)
    json.dump({'cells': out, 'repos_with_multiple_ecosystems': multi}, open(f'{HERE}/out/e2_cells.json', 'w'), indent=1)
    print(json.dumps(out), 'multi-ecosystem repos', multi)
