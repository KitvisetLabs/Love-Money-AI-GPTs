import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r82.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=275,full=275,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==9 and len(d['model_intake']['exact_tree_unavailable'])==1
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(535,537,1614,1591)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==2
assert all(x['accepted'] is None for x in d['water']) and d['water'][2]['actual_collected_usable_water'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert [x['strict_forward_pass'] for x in d['full_vector']['rows']]==[True,True,False] and all(x['cached_stream_bytes']==248 for x in d['full_vector']['rows'])
assert sum(x['exact_results_verified'] for x in d['gte']['rows'])==5 and d['gte']['rows'][2]['selected'] is None
assert d['kc']['cases'][0]['expect']['selected_remaining']==5188 and d['kc']['cases'][0]['expect']['actual_available_land'] is None
assert not d['range_receipt']['cases'][1]['expect']['state_match'] and d['participation']['synthetic']['actual_selected_alternative'] is None
print('R82 28 exact scope checks passed')
