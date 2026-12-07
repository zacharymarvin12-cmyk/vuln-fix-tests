"""Provenance facts for REPRO.md (reads cached inputs only): which OSV source databases (ID prefix) reference the commits used as
cases, file dates/sizes/hashes of the cached data, HEAD snapshot info, clone counts."""
import os, sys, json, re, glob, zipfile, hashlib, collections, datetime; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
from zoneinfo import ZoneInfo
ET = ZoneInfo('America/New_York')
def mt(p): return datetime.datetime.fromtimestamp(os.path.getmtime(p), ET).strftime('%Y-%m-%d %H:%M ET')
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
URL = re.compile(r'github\.com/([^/\s]+)/([^/\s#?]+)/commit/([0-9a-fA-F]{7,40})')
with Timer('provenance'):
    M = json.load(open(f'{PROJ}/out/matched.json')); E1M = json.load(open(f'{DEPTH}/out/e1_matched.json'))
    want = collections.defaultdict(set)
    for k in M['cases']: want[k['repo'].lower()].add(k['h'].lower())
    src = collections.Counter(); per_case = collections.defaultdict(set); zips = {}
    for f in sorted(glob.glob(f'{LAB}/c_vfc_tests/data/osv_*.zip')):
        zips[os.path.basename(f)] = {'bytes': os.path.getsize(f), 'mtime': mt(f), 'sha256': sha(f)}
        z = zipfile.ZipFile(f)
        for n in z.namelist():
            pre = n.split('-')[0]
            if pre == 'MAL': continue                       # malicious-package reports carry no fix commits; skipped for speed
            txt = z.read(n).decode('utf-8', 'replace')
            for o, r, h in URL.findall(txt):
                repo = f'{o}/{r}'.lower().removesuffix('.git'); h = h.lower()
                for ch in want.get(repo, ()):
                    if ch.startswith(h): per_case[(repo, ch)].add(pre)
    for v in per_case.values():
        for p in v: src[p] += 1
    heads = json.load(open(f'{PROJ}/data/heads.json'))
    prov = {'osv_zips': zips, 'cases_total': len(M['cases']), 'cases_with_osv_reference_found': len(per_case),
            'cases_by_osv_source_prefix (a case can have several)': dict(src.most_common()),
            'cases_only_non_GHSA': sum(1 for v in per_case.values() if 'GHSA' not in v),
            'heads_json': {'when_utc': heads['when_utc'], 'n_repos': len(heads['heads']), 'sha256': sha(f'{PROJ}/data/heads.json')},
            'cloned_repos': len(json.load(open(f'{PROJ}/data/cloned_repos.json'))), 'e1_cloned': len(json.load(open(f'{DEPTH}/data/e1_cloned.json'))),
            'morefixes_dump': {'bytes': os.path.getsize(f'{DEPTH}/data/raw/morefixes_dump-2026-06-20.sql.gz'),
                               'mtime': mt(f'{DEPTH}/data/raw/morefixes_dump-2026-06-20.sql.gz'), 'md5_file': open(f'{DEPTH}/data/raw/md5.txt').read().strip()},
            'cached_inputs_sha256': {p: sha(f'{PROJ}/{p}') for p in ('out/matched.json', 'out/label_key.SEALED.json', 'labelling/labels.csv',
                                     'out/a5_key.SEALED.json', 'labelling/a5_labels.csv', 'out/gate0_lines.json', 'depth/out/e1_matched.json',
                                     'depth/out/eco_map.json', 'depth/data/e1_frame.json', 'depth/out/e3_classified.json',
                                     'depth/out/e3_key.SEALED.json', 'depth/labelling/e3/labels.csv', 'data/heads.json', 'data/sample_order_confirm.json')},
            'repos_du_note': 'repos/ 8.8 GB (450 bare blobless clones, --shallow-since 2016), depth/repos 3.4 GB (300)'}
    print(json.dumps({k: v for k, v in prov.items() if k not in ('cached_inputs_sha256', 'osv_zips')}))
    dump(prov, 'provenance.json')
