import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r67.json').read_text());p=d['pins']
assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=164,full=164,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(464,466,1401,1378,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0
w=d['water'];assert all(x['accepted'] is None for x in w) and w[1]['actual_machine_operating_hours'] is None and len(w[1]['records'])==12 and len(w[1]['sweep'])==9 and w[4]['actual_accepted_LCOW'] is None
s=next(x for x in w[1]['sweep'] if x['t']==20 and x['r']==300);assert s['era5']['joint']==30 and s['power']['joint']==21 and s['era5']['valid']==s['power']['valid']==144
assert d['fair']['synthetic']['actual_training_rights'] is None and d['fair']['synthetic']['actual_user_data_access'] is None
print('R67 24 exact pinned scope checks passed')
