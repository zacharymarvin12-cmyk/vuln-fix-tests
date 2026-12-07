"""POST-HOC (not registered, not hashed into the call): S3 with the confirmatory top-5 list from ../../out/results.json
(PREREG said 'same list as the confirmatory'; e4.py derived top-5 from the 3,031 primary cases instead). Same frozen e4 functions."""
import json, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e4, watchdog
M = watchdog.start('posthoc_s3', e4.HERE + '/logs'); t0 = time.time()
top5 = json.load(open(e4.CONF + '/out/results.json'))['top5_repos_by_cases']
cases, ci = e4.anchors(); F, miss = e4.extract(cases, ci)
r = e4.estimate(cases, ci, F, 'w7', drop=set(top5))[0]
out = dict(label='POST-HOC S3 with confirmatory top-5', top5=top5, est=r, guard_pass=bool(r['D'] >= 0.015 and r['lo'] > 0), wall_s=round(time.time() - t0), mem=M)
json.dump(out, open(e4.HERE + '/out/posthoc_s3_conf_top5.json', 'w'), indent=1, default=float); print(json.dumps(out, default=float), flush=True)
