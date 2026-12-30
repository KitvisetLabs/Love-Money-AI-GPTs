import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r77.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=244,full=244,abbreviated=0,code=12,code_license_unknown=2)
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(510,512,1539,1516)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==14
assert all(x['accepted'] is None for x in d['water'])
assert d['water'][1]['actual_paired_net_SEC'] is None and d['water'][3]['actual_local_potability'] is None and d['water'][4]['actual_usable_LCOW'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert sum(x['node_extrema_valid'] for x in d['full_vector']['rows'])==4 and d['full_vector']['spd_alone_insufficient']
assert all(x['exact_dot_equal'] for x in d['gte']['rows']) and d['gte']['native_devices']==0
assert d['kc']['actual_water'] is None and d['range_receipt']['limit_bytes']==256 and not d['range_receipt']['cases'][2]['expect']['review_match']
print('R77 28 exact scope checks passed')
