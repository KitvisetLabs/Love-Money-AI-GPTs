import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r85.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=286,full=286,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==0 and len(d['model_intake']['exact_tree_unavailable'])==19
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(550,552,1659,1636)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==0
assert all(x['accepted'] is None for x in d['water']) and d['water'][3]['actual_potability'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert [x['cap128_admitted'] for x in d['full_vector']['rows']]==[True,False,True,False] and d['full_vector']['rows'][1]['exact_residual_inf']=='0'
assert d['gte']['check_to_replace_race_overwrites_other'] and not d['gte']['protected_namespace_or_external_authority']
assert d['kc']['cases'][0]['expect']['actual_site_erosion'] is None and not d['range_receipt']['cases'][2]['expect']['floor_match'] and d['range_receipt']['cases'][3]['expect']['fixture_match']
assert d['participation']['synthetic']['actual_delivery'] is None
print('R85 28 exact scope checks passed')
