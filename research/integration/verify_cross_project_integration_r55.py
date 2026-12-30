import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r55.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=91,full=91,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(404,406,1221,1198,0)
assert d['dataset']['screened']==55 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==1
assert all(x['accepted'] is None for x in d['water']) and not d['water'][0]['sufficient'] and d['water'][2]['abstract_Li_retained_pct']!=d['water'][2]['body_Li_retained_pct'] and d['water'][3]['actual_potability'] is None
assert len(d['capsule']['rows'])==2 and all(x['header_bytes']+x['payload_bytes']==x['capsule_bytes'] and x['selected_only'] for x in d['capsule']['rows']) and sum(x['adverse_rejected'] for x in d['capsule']['rows'])==14 and not d['capsule']['external_authority']
assert d['dory']['two_loop_break_even_prompt_ratio']=='23/300' and d['dory']['actual_model_inference']==0 and d['dory']['task_cost_per_success_not_computed']
assert all(not x['expect']['partial_observed'] for x in d['range_receipt']['cases'][1:])
assert d['kc']['actual'] is None and not d['kc']['cases'][0]['expect']['clearance_verified'] and d['kc']['cases'][-1]['expect']['completed'] is None
assert d['feedback']['record']=='CTX10-001' and d['feedback']['actual_parameter_estimate'] is None and not d['feedback']['operational_authority']
print('R55 24 exact pins and evidence scopes checked; no actual promotion')
