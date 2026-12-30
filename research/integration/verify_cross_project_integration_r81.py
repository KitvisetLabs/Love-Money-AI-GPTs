import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r81.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=266,full=266,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==6 and len(d['model_intake']['exact_tree_unavailable'])==5
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(530,532,1599,1576)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==1 and d['dataset']['current_pass']['legacy_unreconciled_cursor_tally']==14
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['angle_label_resolution'] is None
assert d['water'][0]['body_ratio30'][0]>d['water'][0]['body_ratio60'][0] and d['water'][0]['abstract_ratios30'][0]<d['water'][0]['abstract_ratios60'][0]
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert [x['joint_quality_pass'] for x in d['full_vector']['rows']]==[True,True,False,False] and all(x['all_read_bytes']==284 for x in d['full_vector']['rows'])
assert d['gte']['rule_matches']==6 and d['gte']['duplicate_same_bytes_different_id_pins_denied']
assert d['kc']['actual_coverage'] is None and d['range_receipt']['cases'][3]['expect']['challenge_match'] and not d['range_receipt']['cases'][3]['expect']['fixture_match']
assert d['participation']['synthetic']['rule_bound_total']==130 and d['participation']['actual_payment'] is None
print('R81 28 exact scope checks passed')
