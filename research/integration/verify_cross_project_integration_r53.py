import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r53.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=79,full=79,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(394,396,1191,1168,0)
assert d['dataset']['screened']==53 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==0
assert all(x['accepted'] is None for x in d['water']) and d['water'][1]['pooled_SEC']<d['water'][1]['arithmetic_SEC'] and d['water'][3]['leakage_fraction'] is None
assert len(d['cap']['rows'])==2 and d['cap']['paired_untraced_trials']==3 and all(x['same_exact_output'] and x['input_bytes_read']['batch16']>x['input_bytes_read']['two-pass'] for x in d['cap']['rows']) and not d['cap']['cap_enforced']
assert len(d['quote']['rows'])==13 and sum(x['synthetic_total_minor'] is not None for x in d['quote']['rows'])==4 and all(not x['real_quote_authorized'] for x in d['quote']['rows'])
assert d['partial_receipt']['cases'][1]['expect']['status']==206 and not d['partial_receipt']['cases'][1]['expect']['complete']
assert d['kc']['actual'] is None and not d['kc']['cases'][0]['expect']['less_energy'] and not d['kc']['cases'][-1]['expect']['kc_efficacy']
assert len(d['historical']['rows'])==5 and all(x['actual_independent_settlement'] is None for x in d['historical']['rows'])
print('R53 24 exact pins and evidence scopes checked; no actual promotion')
