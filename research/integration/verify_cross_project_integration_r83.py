import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r83.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=282,full=282,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==7 and len(d['model_intake']['exact_tree_unavailable'])==3
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(540,542,1629,1606)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][0]['literal_ratio']>700 and d['water'][2]['actual_matched_duration'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert all(x['self_rehashed_double_and_half_denied'] and x['cached_stream_bytes']==248 for x in d['full_vector']['rows']) and d['full_vector']['rows'][-1]['exact_forward_inf']=='1/128'
assert all(x['exact_wire_and_metadata_roundtrip'] and x['separate_reported_block_bytes']==24576 for x in d['gte']['rows']) and d['gte']['reported_blocks_not_physical_device_or_process_ram']
assert d['kc']['cases'][0]['expect']['conditional_union_bounds'] is None and d['kc']['cases'][1]['expect']['conditional_union_bounds']==[93974,109071]
assert not d['range_receipt']['cases'][1]['expect']['reread_match'] and d['participation']['synthetic']['observed_endpoint'] is None
print('R83 28 exact scope checks passed')
