import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r88.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=291,full=291,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==0 and len(d['model_intake']['exact_tree_unavailable'])==10
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(565,567,1704,1681)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==0
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['full_30048']>d['water'][0]['full_50096'] and d['water'][0]['half_30048']<d['water'][0]['half_50096']
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert d['full_vector']['rows'][1]['incremental_admitted'] and d['full_vector']['rows'][3]['remaining_false_rejection']
assert d['gte']['caller_self_rehash_wrong_version_accepts'] and d['gte']['rollback_current_pin_denies']
assert all(x['expect']['actual_site_water'] is None for x in d['kc']['cases']) and not d['range_receipt']['cases'][1]['expect']['floor_bytes']
assert d['participation']['synthetic']['actual_endpoint'] is None
print('R88 28 exact scope checks passed')
