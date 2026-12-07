"""Compare reproduced JSON outputs with the shipped ones, leaf by leaf.
usage: compare_outputs.py SHIPPED_DIR REPRO_DIR [name ...]   (default: every *.json in SHIPPED_DIR that has a counterpart)
Machine-dependent leaves (cpu_s, wall_s, peak_rss_mb/_gb, min_avail_gb, python, finished, elapsed*) are reported separately and do not count as
differences. Files listed in REPRO_DIR/CACHED_NOT_RECOMPUTED.txt are flagged CACHED (copied, not recomputed)."""
import json, os, sys, hashlib
MACHINE = {'cpu_s', 'wall_s', 'peak_rss_mb', 'peak_rss_gb', 'min_avail_gb', 'python', 'finished', 'elapsed_s', 'elapsed'}
def leaves(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f'{p}/{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f'{p}[{i}]')
    else: yield p, o
def same(a, b): return a == b or (isinstance(a, float) and isinstance(b, float) and a != a and b != b)
S, R = sys.argv[1], sys.argv[2]
names = sys.argv[3:] or sorted(f for f in os.listdir(S) if f.endswith('.json') and os.path.exists(f'{R}/{f}'))
cached = set()
if os.path.exists(f'{R}/CACHED_NOT_RECOMPUTED.txt'): cached = {l.split(':')[0] for l in open(f'{R}/CACHED_NOT_RECOMPUTED.txt') if l.strip()}
ident = 0; rows = []
for n in names:
    a, b = f'{S}/{n}', f'{R}/{n}'
    if not os.path.exists(b): rows.append(f'{n}: MISSING in reproduction'); continue
    ba, bb = open(a, 'rb').read(), open(b, 'rb').read()
    A, Bj = dict(leaves(json.loads(ba))), dict(leaves(json.loads(bb)))
    diff = [k for k in sorted(set(A) | set(Bj)) if k.rsplit('/', 1)[-1] not in MACHINE and not same(A.get(k, '<absent>'), Bj.get(k, '<absent>'))]
    mach = [k for k in sorted(set(A) & set(Bj)) if k.rsplit('/', 1)[-1] in MACHINE and A[k] != Bj[k]]
    tag = 'CACHED(copied, not recomputed)' if n in cached else ('BYTE-IDENTICAL' if ba == bb else ('LEAF-IDENTICAL' if not diff else 'DIFFERENT'))
    if not diff and n not in cached: ident += 1
    rows.append(f'{n}: {tag}; leaves {len(A)}; non-machine diffs {len(diff)}; machine-field diffs {len(mach)}' +
                ''.join(f'\n    {k}: shipped={A.get(k, "<absent>")!r} reproduced={Bj.get(k, "<absent>")!r}' for k in diff[:20]))
print('\n'.join(rows))
print(f'SUMMARY: {ident}/{len(names)} recomputed JSONs identical on every non-machine leaf; cached (not recomputed): {len(cached & set(names))}')
