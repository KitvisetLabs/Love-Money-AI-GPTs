import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r52.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=75,full=75,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(389,391,1176,1153,0)
assert d['dataset']['screened']==53 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==0
assert all(x['accepted'] is None for x in d['water']) and d['water'][1]['prior_assumption_valid'] is False and d['water'][3]['derived_ratios'][0]>1>d['water'][3]['derived_ratios'][1]
assert len(d['cap']['rows'])==2 and all(x['scans']==2 and x['same_exact_output'] and x['diagnostic_cap_fits'] and x['mutation_between_scans_denied'] for x in d['cap']['rows']) and not d['cap']['cap_enforced']
assert len(d['quote']['rows'])==8 and sum(x['strict_total_minor'] is not None for x in d['quote']['rows'])==3 and all(not x['real_quote_authorized'] for x in d['quote']['rows'])
assert d['conditional_receipt']['cases'][1]['expect']['status']==304 and not d['conditional_receipt']['cases'][1]['expect']['fresh_body']
assert d['kc']['actual'] is None and d['kc']['cases'][1]['expect']['bin_deficit'] and not d['kc']['cases'][3]['expect']['scope_reconciled']
assert len(d['charter']['rows'])==7 and all(x['actual_execution'] is None for x in d['charter']['rows'])
print('R52 24 exact pins and evidence scopes checked; no actual promotion')
