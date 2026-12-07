"""Record per-clone HEADs from the CACHED clones (read-only: `git rev-parse HEAD`, `git log -1 --format=%cI HEAD`).
Recorded AFTER the runs (2026-11-21), not at clone time. Writes repro/clone_heads.tsv and repro/out/clone_heads.json
(agreement with data/heads.json, the 2026-11-19T03:10:47Z `git ls-remote HEAD` snapshot of the 900-repo OSV frame)."""
import datetime, json, os, subprocess, sys, zoneinfo
sys.path.insert(0, os.path.dirname(__file__)); from _common import PROJ, DEPTH, REPRO, Timer, dump
ET = zoneinfo.ZoneInfo('America/New_York')

def git(d, *a):
    p = subprocess.run(['git', '-C', d, *a], capture_output=True, text=True, timeout=60)
    return p.stdout.strip() if p.returncode == 0 else f'ERROR:{p.stderr.strip()[:80]}'

def rows():
    for study, base, listf in (('main', f'{PROJ}/repos', f'{PROJ}/data/cloned_repos.json'),
                               ('depth', f'{DEPTH}/repos', f'{DEPTH}/data/e1_cloned.json')):
        names = {r.replace('/', '__') + '.git': r for r in json.load(open(listf))}
        for dn in sorted(os.listdir(base)):
            d = f'{base}/{dn}'
            if not os.path.isdir(d): continue
            repo = names.get(dn, dn[:-4].replace('__', '/', 1) if dn.endswith('.git') else dn)
            sha = git(d, 'rev-parse', 'HEAD'); date = git(d, 'log', '-1', '--format=%cI', 'HEAD')
            mt = datetime.datetime.fromtimestamp(os.stat(d).st_mtime, ET).strftime('%Y-%m-%d %H:%M ET')
            yield study, repo, os.path.relpath(d, PROJ), sha, date, mt, dn in names

if __name__ == '__main__':
    with Timer('clone_heads'):
        R = list(rows())
        H = json.load(open(f'{PROJ}/data/heads.json'))
        with open(f'{REPRO}/clone_heads.tsv', 'w') as f:
            now = datetime.datetime.now(ET).strftime('%Y-%m-%d %H:%M ET')
            f.write(f'# recorded {now} from the cached clones AFTER all runs (not at clone time); read-only git rev-parse HEAD\n')
            f.write('study\trepo\tpath\thead_sha\thead_commit_date\tdir_mtime (dir mtime, not clone date)\n')
            for s, r, p, sha, dt, mt, _ in R: f.write(f'{s}\t{r}\t{p}\t{sha}\t{dt}\t{mt}\n')
        cmp = {}
        for study in ('main', 'depth'):
            rr = [x for x in R if x[0] == study]
            inh = [x for x in rr if x[1] in H['heads']]
            agree = [x for x in inh if H['heads'][x[1]] == x[3]]
            cmp[study] = {'clones': len(rr), 'listed_in_cloned_json': sum(x[6] for x in rr), 'errors': sum(x[3].startswith('ERROR') for x in rr),
                          'in_heads_json': len(inh), 'agree': len(agree),
                          'differ': sorted(x[1] for x in inh if H['heads'][x[1]] != x[3])}
            anc = {}
            for x in inh:
                if H['heads'][x[1]] == x[3]: continue
                old, d = H['heads'][x[1]], f'{PROJ}/{x[2]}'
                have = subprocess.run(['git', '-C', d, 'cat-file', '-e', old + '^{commit}'], capture_output=True).returncode == 0
                ok = have and subprocess.run(['git', '-C', d, 'merge-base', '--is-ancestor', old, x[3]], capture_output=True).returncode == 0
                anc[x[1]] = 'heads.json sha is an ancestor of clone HEAD (repo advanced before cloning)' if ok else \
                            ('heads.json sha present but NOT an ancestor' if have else 'heads.json sha not in clone (history rewritten / default branch changed / outside shallow window)')
            cmp[study]['differ_explained'] = anc
            cmp[study]['differ_counts'] = dict(__import__('collections').Counter(anc.values()))
        mts = sorted(x[5] for x in R)
        dump({'heads_json_when_utc': H['when_utc'], 'rows': len(R), 'compare': cmp, 'dir_mtime_range': [mts[0], mts[-1]]}, 'clone_heads.json')
        print(json.dumps(cmp)[:1500])
