import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r56.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=98,full=98,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(409,411,1236,1213,0)
assert d['dataset']['screened']==56 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['actual_fog_only_water'] is None and d['water'][3]['first_exceed_count']==5 and not d['water'][3]['same_event']
assert len(d['replay']['rows'])==16 and d['replay']['synthetic_new_count']==4 and sum(x['result']=='historical-existing' for x in d['replay']['rows'])==2 and all(not x['real_permission'] for x in d['replay']['rows'])
assert len({x['aggregate_uniform_layer_work_ratio'] for x in d['dory']['aggregate']})==1 and not d['dory']['actual_cost_per_success_known']
assert all(x['expect']['read_calls']==0 for x in d['range_receipt']['cases'][1:])
assert d['kc']['actual'] is None and not d['kc']['cases'][0]['expect']['statistic_match'] and d['kc']['cases'][-1]['expect']['linked_trial_families']==1
assert d['welfare']['record']=='CTX11-001' and d['welfare']['actual_identity_records']==d['welfare']['actual_payments']==0 and not d['welfare']['operational_authority']
print('R56 24 exact pins and evidence scopes checked; no actual promotion')
