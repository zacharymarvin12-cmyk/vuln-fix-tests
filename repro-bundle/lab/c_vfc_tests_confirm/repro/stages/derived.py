"""Stage derived: counts, ratios and simple descriptives that the RESULTS files quote but the frozen pipeline does not write to
its result JSONs. Recomputed here from the cached inputs (matched tables, keys, labels, classifier output, clone logs) and the
reproduced result JSONs in repro/out/. New code (not frozen); every formula is one line and named after the sentence it backs."""
import os, sys, json, csv, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import *
check_venv()
import numpy as np
from collections import Counter
def wilson(k, n, z=1.959964):
    if n == 0: return [0.0, 1.0]
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [max(0.0, c - h), min(1.0, c + h)]
with Timer('derived'):
    J = lambda p: json.load(open(p))
    R, G0, A5, E1, E1R, E2, E3 = (J(f'{OUT}/{n}.json') for n in ('results', 'gate0_results', 'a5_results', 'e1_results', 'e1_report', 'e2_results', 'e3_results'))
    M = J(f'{PROJ}/out/matched.json'); cases, ci = M['cases'], M['controls_issue']
    noc = [k for k in cases if k['n_ctrl_issue'] == 0]; kept = [k for k in cases if k['n_ctrl_issue'] > 0]
    clone_rows = list(csv.DictReader(open(f'{PROJ}/logs/repo_timing_clone.csv')))
    lc = R['label_counts']; prim = R['primary_D_issue_linked']
    main = {'cases_total': len(cases), 'repos_with_case': len({k['repo'] for k in cases}), 'controls_issue_total': len(ci),
            'controls_allfix_total': len(M['controls_allfix']),
            'cases_without_issue_control': len(noc), 'share_without_issue_control_pct': 100 * len(noc) / len(cases),
            'repos_only_without_issue_control': len({k['repo'] for k in cases} - {k['repo'] for k in kept}),
            'p_test_sec_dropped': float(np.mean([k['y'] for k in noc])), 'p_test_sec_kept': float(np.mean([k['y'] for k in kept])),
            'clone_attempted': len(clone_rows), 'clone_ok': len(J(f'{PROJ}/data/cloned_repos.json')),
            'clone_failed': sum(r['status'] == 'failed' for r in clone_rows), 'clone_timeout': sum(r['status'] == 'timeout' for r in clone_rows),
            'clone_fail_pct': 100 * sum(r['status'] != 'ok' for r in clone_rows) / len(clone_rows),
            'S1_attenuation_fraction': 1 - R['guards']['S1_author_3day_window']['D'] / prim['D'],
            'heldout_repos_in_sample': len(J(f'{PROJ}/data/cloned_repos.json')),
            'label_gate': {a: {'acc': [lc[a]['correct'], lc[a]['n'], *wilson(lc[a]['correct'], lc[a]['n'])],
                               'fn': [lc[a]['fn'], lc[a]['pos'], *wilson(lc[a]['fn'], lc[a]['pos'])],
                               'fp': [lc[a]['fp'], lc[a]['neg'], *wilson(lc[a]['fp'], lc[a]['neg'])]} for a in lc},
            'gate0_fe_over_primary': G0['fe_lpm']['D'] / prim['D'], 'gate0_size_over_primary': G0['size_matched']['D'] / prim['D'],
            'gate0_threshold': 0.5 * prim['D'], 'gate0_legA_case_share_pct': 100 * G0['size_matched']['n_cases'] / prim['n_cases'],
            'gate0_size_account_pct_low': 100 * (1 - G0['fe_lpm']['D'] / prim['D']), 'gate0_size_account_pct_high': 100 * (1 - G0['size_matched']['D'] / prim['D'])}
    sys.path.insert(0, PROJ); import a5 as A5mod
    items = A5mod.main_gate_items(M); notes = open(f'{PROJ}/labelling/labeller_notes.md').read().split('\n')
    main['gate_packets'] = len(items); main['gate_inline_only'] = sum(1 for _, x in items.values() if x['y'] == 1 and x['yp'] == 0)
    main['notes_template_test'] = sum('— modifies test code:' in l for l in notes if l.startswith('- L'))
    main['notes_template_prod'] = sum('— production/docs/build files only' in l for l in notes if l.startswith('- L'))
    main['notes_other'] = sum(1 for l in notes if l.startswith('- L')) - main['notes_template_test'] - main['notes_template_prod']
    K5 = J(f'{PROJ}/out/a5_key.SEALED.json'); c5 = Counter((v['subset'], v['arm']) for v in K5.values())
    pool = {(x['repo'], x['h']) for x in cases + ci + M['controls_allfix'] if x['yp'] == 0}
    a5 = {'packets': len(K5), 'inline_selected': sum(v['subset'] == 'inline_only' for v in K5.values()),
          'truncated': sum(v['subset'] == 'truncated' for v in K5.values()), 'still_truncated': sum(v['still_truncated'] for v in K5.values()),
          'arm_sec': sum(v['arm'] == 'sec' for v in K5.values()), 'arm_ctl': sum(v['arm'] == 'ctl' for v in K5.values()),
          'pool_yp0_commits': len(pool), 'labels_all_1': all(int(r['label']) == 1 for r in csv.DictReader(open(f'{PROJ}/labelling/a5_labels.csv'))),
          'n_labels_1': sum(int(r['label']) == 1 for r in csv.DictReader(open(f'{PROJ}/labelling/a5_labels.csv')))}
    EM = J(f'{DEPTH}/out/e1_matched.json'); g = {}
    for c in EM['controls_issue']: g.setdefault(c['case'], []).append(c['y'])
    rows = [(k['repo'], k['direct'], k['y'] - np.mean(g[k['case']])) for k in EM['cases'] if g.get(k['case'])]
    both = {r for r in {x[0] for x in rows} if {x[1] for x in rows if x[0] == r} == {0, 1}}
    st = Counter(J(f'{DEPTH}/logs/e1_clone_status.json').values()); ep = E1['primary_D_issue_linked']
    e1 = {'cases_total': len(EM['cases']), 'repos_with_case': len({k['repo'] for k in EM['cases']}),
          'cases_without_issue_control': sum(k['n_ctrl_issue'] == 0 for k in EM['cases']),
          'coverage_pct': 100 * ep['n_cases'] / len(EM['cases']), 'clone_attempted': sum(st.values()), 'clone_ok': st['ok'],
          'clone_alias': st['alias_of_osv_frame'], 'clone_failed': st['failed'], 'both_type_repos': len(both),
          'both_type_D_direct': float(np.mean([d for r, t, d in rows if r in both and t == 1])),
          'both_type_D_prospector': float(np.mean([d for r, t, d in rows if r in both and t == 0])),
          'kill_line': 0.5 * 0.141, 'point_minus_kill_line': ep['D'] - 0.5 * 0.141}
    C = J(f'{DEPTH}/out/e3_classified.json'); cc = Counter((v['newtest'], v['via']) for v in C.values())
    lab = E3['label_counts']; j = E3['joint']; d3 = E3['descriptive']
    e3 = {'classified': len(C), 'newtest': sum(v['newtest'] == 1 for v in C.values()), 'via_a': cc[(1, 'a')], 'via_b': cc[(1, 'b')],
          'via_c': cc[(1, 'c')], 'other_edits': sum(v['newtest'] == 0 for v in C.values()), 'via_c_pct': 100 * cc[(1, 'c')] / len(C),
          'controls_issue_total': len(ci),
          'fn_rate_sec': lab['sec']['fn'] / lab['sec']['pos'], 'fn_rate_ctl': lab['ctl']['fn'] / lab['ctl']['pos'],
          'recall_sec': 1 - lab['sec']['fn'] / lab['sec']['pos'], 'recall_ctl': 1 - lab['ctl']['fn'] / lab['ctl']['pos'],
          'other_edit_rate_sec': R['primary_D_issue_linked']['p_sec'] - d3['P_newtest_sec'],
          'other_edit_rate_ctl': R['primary_D_issue_linked']['p_ctl'] - d3['P_newtest_ctl'],
          'D_new_plus_D_other_minus_D': j['D_new']['D'] + j['D_other']['D'] - j['D']['D'],
          'disagreements': sum(v['n'] - v['correct'] for v in lab.values()),
          'acc_wo_uncertain_sec': [lab['sec']['correct'], lab['sec']['n'] - 1], 'acc_wo_uncertain_ctl': [lab['ctl']['correct'], lab['ctl']['n'] - 2]}
    import hashlib
    main['clone_toobig'] = sum(r['status'] == 'too_big' for r in clone_rows)
    am = open(f'{PROJ}/AMENDMENTS.md', 'rb').read()[:7159]
    integ = {'amendments_prefix_bytes_if_sha_ok': 7159 if hashlib.sha256(am).hexdigest().startswith('772cc1d2') else None,
             'e3_sha256_entries': sum(1 for l in open(f'{DEPTH}/E3.sha256') if l.strip())}
    c2, x2 = E2['confirmatory_by_ecosystem'], E2['E1_by_language_family']
    e2 = {'conf_cells': len(c2['cells']), 'conf_cells_positive': sum(v['D'] > 0 for v in c2['cells'].values()),
          'conf_holm_sig': sum(p < 0.05 for p in c2['decision']['holm_p'].values()),
          'conf_loo_min_D': min(v['D'] for v in c2['loo'].values()), 'conf_loo_max_D': max(v['D'] for v in c2['loo'].values()),
          'conf_loo_min_lo': min(v['lo'] for v in c2['loo'].values()),
          'conf_cell_min_D': min(v['D'] for v in c2['cells'].values()), 'conf_cell_max_D': max(v['D'] for v in c2['cells'].values()),
          'conf_reversals': len(c2['reversals_holm_sig']), 'conf_fail_minimums': len(c2['fail_minimums']),
          'e1_evaluable': len(x2['evaluable'])}
    D3 = J(f'{OUT}/e3_disclosures.json')
    e3.update({'rust_affected_packets': len(D3['rust']['packets_with_prod_rs_test_attr_edits']),
               'rust_explained': len(D3['rust']['disagreements_explained']),
               'uncertain_n': len(D3['uncertain']), 'uncertain_agree': sum(v['label'] == v['clf'] for v in D3['uncertain'].values()),
               'param_n': len(D3['param_row']), 'param_agree': sum(v['label'] == v['clf'] for v in D3['param_row'].values()),
               'labels_n': lab['sec']['n'] + lab['ctl']['n'], 'disagree_fp': sum(d['clf'] == 1 for d in D3['disagree'])})
    print('wrote', dump({'main': main, 'a5': a5, 'e1': e1, 'e2': e2, 'e3': e3, 'integrity': integ}, 'derived.json'))
