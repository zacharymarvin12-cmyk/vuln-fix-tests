"""Positive control for indep_number_check.py: perturb N printed decimals that the checker MATCHed (last digit +/-2 or +/-3,
seed 20261122), re-run the checker on the mutated PAPER.md, and count how many mutations it flags as MISMATCH, as UNMAPPABLE
(no source), or wrongly still MATCHes (coincidental leaf)."""
import csv, random, subprocess, sys, os, collections
ck, bundle, outputs, work = sys.argv[1:5]; N = int(sys.argv[5]) if len(sys.argv) > 5 else 200
rows = list(csv.DictReader(open(os.path.join(work, 'base', 'indep_number_check.csv'), encoding='utf-8')))
cand = [r for r in rows if r['status'] == 'MATCH' and int(r['decimals']) >= 2]
rng = random.Random(20261122); pick = rng.sample(cand, min(N, len(cand)))
lines = open(os.path.join(bundle, 'PAPER.md'), encoding='utf-8').read().split('\n'); muts = {}
for r in sorted(pick, key=lambda r: -int(r['line'])):
    ln = int(r['line']) - 1; t = r['token']
    if (ln, t) in muts or lines[ln].count(t) != 1: continue
    k = int(t[-1]); dlt = rng.choice([2, 3, -2, -3]); nk = (k + dlt) % 10
    nt = t[:-1] + str(nk); lines[ln] = lines[ln].replace(t, nt); muts[(ln + 1, nt)] = (t, r['rule'])
mp = os.path.join(work, 'PAPER_mutated.md'); open(mp, 'w', encoding='utf-8').write('\n'.join(lines))
subprocess.run([sys.executable, ck, '--bundle', bundle, '--outputs', outputs, '--paper', mp, '--report-dir', os.path.join(work, 'mut')], check=True)
res = {(int(r['line']), r['token']): r for r in csv.DictReader(open(os.path.join(work, 'mut', 'indep_number_check.csv'), encoding='utf-8'))}
c = collections.Counter(); by = collections.defaultdict(collections.Counter)
for (ln, nt), (orig, rule) in muts.items():
    r = res.get((ln, nt)); st = r['status'] if r else 'NOT_FOUND'; c[st] += 1; by[rule.split(' (')[0]][st] += 1
print('mutations', len(muts), dict(c)); [print('  ', k, dict(v)) for k, v in sorted(by.items())]
flag = c['MISMATCH'] + c['UNMAPPABLE']
L = ['# MUTATION_TEST.md — positive control for indep_number_check.py', '',
     f'{len(muts)} printed decimals that the checker MATCHed on the real PAPER.md were perturbed (last digit +/-2 or +/-3; seed 20261122).',
     f'**Flagged {flag}/{len(muts)} ({100*flag/len(muts):.0f}%): {c["MISMATCH"]} MISMATCH + {c["UNMAPPABLE"]} UNMAPPABLE (no source); still MATCH (missed) {c["MATCH"]}.**', '',
     '| original rule | MISMATCH | UNMAPPABLE | MATCH (missed) |', '|---|---:|---:|---:|']
L += [f'| {k} | {v["MISMATCH"]} | {v["UNMAPPABLE"]} | {v["MATCH"]} |' for k, v in sorted(by.items())]
L += ['', 'Reading: structured rules (R3 triplets, R4 intervals, R5 rows) catch most perturbations; bare scalars (R6) are the weak spot,',
      'because a perturbed 3-4 decimal value often equals some other leaf in the same JSON. A MATCH by R6 alone is weaker evidence than R3/R4/R5.']
open(os.path.join(work, 'MUTATION_TEST.md'), 'w').write('\n'.join(L) + '\n')
