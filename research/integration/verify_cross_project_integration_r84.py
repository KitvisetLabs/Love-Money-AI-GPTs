import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r84.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=286,full=286,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==4 and len(d['model_intake']['exact_tree_unavailable'])==6
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(545,547,1644,1621)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][1]['actual_mean_daily_full_energy'] is None and d['water'][3]['actual_paired_volume'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert d['full_vector']['capsule_cap_bytes']==256 and all(x['valid_stream_bytes']==248 and x['fake_double_half_bytes_to_deny']==[124,124] for x in d['full_vector']['rows'])
assert [x['admitted'] for x in d['gte']['rows']]==[False,True,False,True] and all(x['old_retained'] for x in d['gte']['rows'])
assert d['kc']['cases'][0]['expect']['rice_residual']==1 and d['kc']['cases'][0]['expect']['actual_overlap'] is None
assert d['range_receipt']['cases'][2]['expect']['fixture_match'] and not d['range_receipt']['cases'][2]['expect']['authority']
assert d['participation']['synthetic']['mean_of_products']==5 and d['participation']['synthetic']['product_of_means']==6
print('R84 28 exact scope checks passed')
