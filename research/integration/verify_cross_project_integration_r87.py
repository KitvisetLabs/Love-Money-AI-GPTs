import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r87.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=291,full=291,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==5 and len(d['model_intake']['exact_tree_unavailable'])==5
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(560,562,1689,1666)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][1]['reported_cycles'][2]==61 and d['water'][1]['conditional_floor_cycles'][2]==62
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert d['full_vector']['rows'][2]['refined_admitted'] and d['full_vector']['rows'][3]['false_rejection_remaining']
assert d['gte']['selected_mutation_detected_not_prevented'] and d['gte']['new_versions']==2
assert not d['kc']['cases'][3]['expect']['stream_match'] and d['kc']['cases'][3]['expect']['actual_site_water'] is None
assert d['range_receipt']['cases'][1]['expect']['floor_match'] and not d['range_receipt']['cases'][1]['expect']['floor_bytes']
assert d['corrections']['pg']['corrected_ci']==52769481978 and d['participation']['synthetic']['actual_rights'] is None
print('R87 28 exact scope checks passed')
