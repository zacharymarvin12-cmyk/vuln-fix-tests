"""Outcome-blind sampling (reads OSV advisory references only). Writes data/sample_order.json: a seeded random
permutation of all repos with >= MIN_FIXES OSV fix commits, plus each repo's full advisory-commit set
and (A1) the OSV reference types per commit.
run.py takes the first N_REPOS that clone successfully, in this order (replacement rule is outcome-blind)."""
import json, random
from common import osv_fix_commits, MIN_FIXES, SEED, HERE
fx, ty = osv_fix_commits(with_types=True)
frame = sorted(r for r, s in fx.items() if len(s) >= MIN_FIXES)
order = frame[:]; random.Random(SEED).shuffle(order)
json.dump({'seed': SEED, 'frame_size': len(frame), 'order': order, 'advisory_commits': {r: sorted(fx[r]) for r in frame},
           'advisory_types': {r: ty[r] for r in frame}},   # A1 fix 5: OSV reference type(s) per commit prefix
          open(HERE + '/data/sample_order.json', 'w'))
print('frame', len(frame), 'first5', order[:5])
