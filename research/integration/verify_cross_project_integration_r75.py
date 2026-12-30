import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r75.json').read_text());p=d['pins']
assert len(p)==23 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[15]['blob']==p[16]['blob'] and d['model']['observed']==dict(models=233,full=233,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9
assert d['navigation']['actual_ci_tests']==1486 and d['navigation']['packets']==500
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==17
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
w=d['water'][0];assert w['site']['coordinates']==[s['latitude'],s['longitude']] and [x['rh_at_least_60'] for x in w['rows']]==[2,1,1] and w['accepted'] is None and w['actual_condensate'] is None
assert sum(x['cap3000_admitted'] for x in d['full_vector']['rows'])==2 and all(x['quality_pass'] for x in d['full_vector']['rows'])
assert all(x['exact_bytes'] for x in d['gte']['rows']) and d['gte']['native_devices']==0
assert d['kc']['actual_site'] is None and not d['range_receipt']['cases'][1]['expect']['review_match']
print('R75 23 source scope checks passed')
