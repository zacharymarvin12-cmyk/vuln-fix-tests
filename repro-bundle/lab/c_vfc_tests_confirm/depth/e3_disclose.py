"""E3 post-hoc descriptive disclosures (not registered; does not affect the call). Read-only on frozen outputs."""
import json, csv, os, re, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e3
from e3 import commit_files, rp, is_test_code, LANG, ext, def_count, rust_test_attr, is_prod_path2
K = json.load(open('out/e3_key.SEALED.json')); L = {r['id']: r for r in csv.DictReader(open('labelling/e3/labels.csv'))}
def wilson(k, n, z=1.959964):
    p = k / n; d = 1 + z*z/n; c = (p + z*z/(2*n)) / d; h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d; return round(c-h, 4), round(c+h, 4)
CONF = re.compile(r'\.(config|conf)\.(c|m)?[jt]sx?$|^conftest\.py$|^setup\.(py|cfg)$|^(jest|vitest|karma|playwright|cypress|webpack|babel|mocha|ava)(\.|rc)|^\.?[a-z]*rc\.(c|m)?js(on)?$', re.I)  # tool/runner config files only
def hits(files):
    out = []
    for f in files:
        if is_test_code(f['path']) and f['status'] in ('M','R','C','T'):
            lang = LANG[ext(f['path'])]
            if def_count(f['added'], lang) > def_count(f['removed'], lang): out.append(f['path'])
    return out
res = {'wilson': {}, 'disagree': [], 'uncertain': {}, 'param_row': {}, 'rust': {}}
for arm in ('sec','ctl'):
    ids = [i for i in K if K[i]['arm']==arm]; k = sum(int(L[i]['label'])==K[i]['classifier_newtest'] for i in ids)
    res['wilson'][arm] = (k, len(ids), wilson(k, len(ids)))
rust_aff = []
for i in sorted(K):
    v = K[i]; lab = int(L[i]['label']); fs = commit_files(rp(v['repo']), v['h'])
    prs = [f['path'] for f in fs if f['path'].endswith('.rs') and is_prod_path2(f['path']) and f['status']!='D'
           and (sum(map(rust_test_attr, f['added'])) or sum(map(rust_test_attr, f['removed'])))]
    if prs: rust_aff.append(i)
    if lab != v['classifier_newtest']:
        res['disagree'].append({'id': i, 'arm': v['arm'], 'label': lab, 'clf': v['classifier_newtest'], 'via': v['classifier_via'],
                                'inline_rs_hidden': bool(prs), 'config_hit': [p for p in hits(fs) if CONF.search(os.path.basename(p))],
                                'note': L[i]['note'][:160]})
    if i in ('P007','P048','P056'): res['uncertain'][i] = {'label': lab, 'clf': v['classifier_newtest'], 'via': v['classifier_via']}
    if i in ('P001','P018','P028','P030','P042','P060','P062'): res['param_row'][i] = {'label': lab, 'clf': v['classifier_newtest'], 'via': v['classifier_via']}
res['rust'] = {'packets_with_prod_rs_test_attr_edits': rust_aff, 'packets_with_inline_note': 0,
               'disagreements_explained': [d['id'] for d in res['disagree'] if d['inline_rs_hidden']]}
# config-file test-definition hits over all classified commits
M = json.load(open(f'{e3.CONF}/out/matched.json')) if os.path.exists(f'{e3.CONF}/out/matched.json') else None
C = json.load(open('out/e3_classified.json')); repo_of = {}
cases, ctl = e3.primary(M)
for x in cases + [c for cc in ctl.values() for c in cc]:
    if x['y']==1: repo_of[x['h']] = x['repo']
n_any = n_decisive = 0; ex = []
for h, c in sorted(C.items()):
    if c['via'] != 'b': continue
    fs = commit_files(rp(repo_of[h]), h); hp = hits(sorted([f for f in fs if is_test_code(f['path'])], key=lambda f: f['path'])[:e3.MAX_FILES])
    ch = [p for p in hp if CONF.search(os.path.basename(p))]
    if ch:
        n_any += 1
        if len(ch) == len(hp): n_decisive += 1; ex.append(ch[0])
res['config_hits'] = {'via_b_commits': sum(c['via']=='b' for c in C.values()), 'commits_with_config_file_hit': n_any,
                      'commits_where_newtest_rests_only_on_config_files': n_decisive, 'examples': ex[:8], 'n_classified': len(C)}
json.dump(res, open('out/e3_disclosures.json','w'), indent=1); print(json.dumps(res, indent=1))
