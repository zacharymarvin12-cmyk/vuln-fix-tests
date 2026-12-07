"""A5 (secondary, NON-GATING; AMENDMENTS.md A5): blind check of the frozen v2 detector on (i) inline-only candidates and (ii) the 8
main-gate packets whose diff was truncated at 800 lines. Does not affect GO/KILL.
  python3 a5.py --build   select + build packets labelling/a5_packet/Axx.txt and sealed key out/a5_key.SEALED.json (no outcomes read:
                          selection uses only the path-rule flag yp and the commit diffs; arm and rule_y go only into the sealed key)
  python3 a5.py --score   needs labelling/a5_labels.csv (id,label): agreement of rule_y with labels, Clopper-Pearson 95% CI,
                          per subset (inline_only, truncated) and overall -> out/a5_results.json
Inline-only candidate: a case or drawn control (issue-linked or all-fix pool; deduplicated by repo+hash) with NO test-path change under
path rule v2 (yp == 0) whose first-parent diff restricted to *.rs files has >= 1 ADDED line matching RUST_TEST_RE. Capped at 30 by
random.Random(20261120).sample over the candidates sorted by (repo, hash). Truncated subset: the 8 main-gate packets re-built with a
5,000-line cap (same rule for every A5 packet). Packets: same format as LABELLING.md (repo line, message and hash withheld,
`git show --first-parent --no-renames --format= --stat=200 --patch`), ids A01.. shuffled with random.Random(20261120)."""
import argparse, csv, hashlib, json, os, random, re, subprocess, sys
HERE = '/workspace/lab/c_vfc_tests_confirm'
RUST_TEST_RE = re.compile(r'#\[\s*(?:cfg\s*\(\s*test\s*\)|(?:[A-Za-z_]\w*::)*test)\s*\]')
A5_SEED = 20261120; CAP_INLINE = 30; PACKET_LINES = 5000; MAIN_SEED = 20261119; MAIN_LABEL_N = 60
EMPTY_TREE = '4b825dc642cb6eb9a060e54bf8d69288fbee4904'

def git(repo, *a, timeout=900):
    return subprocess.run(['git', '-C', repo, *a], capture_output=True, text=True, timeout=timeout, errors='replace')
def rp(repo): return f'{HERE}/repos/{repo.replace("/", "__")}.git'

def added_rs_test_lines(diff_text):
    """Number of ADDED lines ('+', not '+++') in a diff that match RUST_TEST_RE."""
    return sum(1 for l in diff_text.split('\n') if l.startswith('+') and not l.startswith('+++') and RUST_TEST_RE.search(l))

def rs_diff(repo, h):
    par = git(repo, 'rev-parse', '-q', '--verify', f'{h}^1').stdout.strip() or EMPTY_TREE
    return git(repo, 'diff', '-U0', '--no-renames', '--no-color', par, h, '--', '*.rs').stdout

def select_inline(commits, has_hit, seed=A5_SEED, cap=CAP_INLINE):
    """commits: list of (repo, h) with yp == 0 (arm-blind). has_hit(repo, h) -> bool. Returns (all candidates sorted, selection)."""
    cand = sorted({c for c in commits if has_hit(*c)})
    return cand, (cand if len(cand) <= cap else sorted(random.Random(seed).sample(cand, cap)))

def main_gate_items(M):
    """Replays run.extract's frozen packet draw (seed 20261119) to map L001..L120 -> commit. Same code path as run.py."""
    rng = random.Random(MAIN_SEED); cases, ctrl_i = M['cases'], M['controls_issue']
    pc = [x for x in cases if x['n_ctrl_issue'] > 0]
    a = rng.sample(pc, min(MAIN_LABEL_N, len(pc))); b = rng.sample(ctrl_i, min(MAIN_LABEL_N, len(ctrl_i)))
    items = [('sec', x) for x in a] + [('ctl', x) for x in b]; rng.shuffle(items)
    return {f'L{j:03d}': (arm, x) for j, (arm, x) in enumerate(items, 1)}

def clopper_pearson(k, n, alpha=0.05):
    from scipy.stats import beta
    if n == 0: return (float('nan'),) * 3
    lo = 0.0 if k == 0 else float(beta.ppf(alpha / 2, k, n - k + 1)); hi = 1.0 if k == n else float(beta.ppf(1 - alpha / 2, k + 1, n - k))
    return k / n, lo, hi

def build():
    os.chdir(HERE); M = json.load(open('out/matched.json'))
    info = {}                                   # (repo,h) -> (arm, rule_y, yp); arm used ONLY for the sealed key
    for x in M['cases']: info[(x['repo'], x['h'])] = ('sec', x['y'], x['yp'])
    for x in M['controls_issue'] + M['controls_allfix']: info.setdefault((x['repo'], x['h']), ('ctl', x['y'], x['yp']))
    pool = [k for k, v in info.items() if v[2] == 0]
    cand, sel = select_inline(pool, lambda r, h: added_rs_test_lines(rs_diff(rp(r), h)) > 0)
    # main gate truncated packets (identified by the packet header only), mapped via the frozen draw replay
    items = main_gate_items(M)                 # the main sealed key is NOT opened; replay is checked against packet repo lines
    for lid, (_, x) in items.items():
        assert open(f'labelling/packet/{lid}.txt').readline().strip() == f'repo: {x["repo"]}', f'replay mismatch {lid}'
    trunc = sorted(f[:-4] for f in os.listdir('labelling/packet') if 'diff truncated' in open(f'labelling/packet/{f}').read(300))
    tr = [(items[l][1]['repo'], items[l][1]['h'], l) for l in trunc]
    entries = [('inline_only', r, h, None) for r, h in sel] + [('truncated', r, h, l) for r, h, l in tr if (r, h) not in set(sel)]
    random.Random(A5_SEED).shuffle(entries)
    os.makedirs('labelling/a5_packet', exist_ok=True); key = {}
    for j, (sub, r, h, l) in enumerate(entries, 1):
        aid = f'A{j:02d}'
        show = git(rp(r), 'show', '--first-parent', '--no-renames', '--format=', '--stat=200', '--patch', h).stdout.split('\n')
        t = len(show) > PACKET_LINES
        open(f'labelling/a5_packet/{aid}.txt', 'w').write(f'repo: {r}\n(commit message and hash withheld)'
            f'{f"  [diff truncated at {PACKET_LINES} lines; the --stat file list above the patch is complete]" if t else ""}\n\n' + '\n'.join(show[:PACKET_LINES]))
        arm, ry, yp = info[(r, h)]
        key[aid] = {'subset': sub, 'arm': arm, 'rule_y': ry, 'repo': r, 'h': h, 'main_id': l, 'still_truncated': t}
    kb = json.dumps(key, sort_keys=True).encode(); open('out/a5_key.SEALED.json', 'wb').write(kb)
    summary = {'inline_only_candidates_total': len(cand), 'inline_only_selected': len(sel), 'truncated_main_packets': len(tr),
               'truncated_overlapping_inline': sum((r, h) in set(sel) for r, h, _ in tr), 'packets': len(key),
               'still_truncated_at_5000': sum(v['still_truncated'] for v in key.values()), 'pool_yp0_commits_scanned': len(pool),
               'a5_key_sha256': hashlib.sha256(kb).hexdigest()}
    json.dump(summary, open('logs/a5_build.json', 'w'), indent=1); print(json.dumps(summary))     # counts only, no arms or rule_y

def score():
    os.chdir(HERE); key = json.load(open('out/a5_key.SEALED.json'))
    lab = {r['id']: int(r['label']) for r in csv.DictReader(open('labelling/a5_labels.csv'))}
    out = {}
    for sub in ('inline_only', 'truncated', 'all'):
        ids = [i for i, v in key.items() if (sub == 'all' or v['subset'] == sub) and i in lab]
        k = sum(key[i]['rule_y'] == lab[i] for i in ids); p, lo, hi = clopper_pearson(k, len(ids))
        out[sub] = {'agree': k, 'n': len(ids), 'agreement': p, 'cp95': [lo, hi],
                    'rule1_label0': sum(key[i]['rule_y'] == 1 and lab[i] == 0 for i in ids), 'rule0_label1': sum(key[i]['rule_y'] == 0 and lab[i] == 1 for i in ids),
                    'by_arm': {a: {'agree': sum(key[i]['rule_y'] == lab[i] for i in ids if key[i]['arm'] == a), 'n': sum(key[i]['arm'] == a for i in ids)} for a in ('sec', 'ctl')}}
    json.dump(out, open('out/a5_results.json', 'w'), indent=1); print(json.dumps(out, indent=1))

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--build', action='store_true'); g.add_argument('--score', action='store_true')
    a = ap.parse_args(); build() if a.build else score()
