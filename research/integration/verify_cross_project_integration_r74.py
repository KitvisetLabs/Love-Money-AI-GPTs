import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r74.json').read_text());p=d['pins']
assert len(p)==27 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=225,full=225,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(499,501,1506,1483,0)
assert d['dataset']['screened']==60 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==16
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_air_only_input'] is None and w[1]['conditional_literal_ratio']==2 and w[2]['actual_device_duty'] is None and w[3]['actual_potability'] is None and w[4]['actual_usable_LCOW'] is None
v=d['full_vector'];assert [x['guarded_divisions'] for x in v['rows']]==[2556,2864,2866,2876] and all(x['resource_cap3000_admitted'] for x in v['rows']) and not v['rows'][-1]['strict_forward_pass'] and not v['strict_inverse_gate_relaxed']
g=d['gte'];assert len(g['rows'])==6 and all(x['certified_orders']==2 for x in g['rows']) and g['original_zero_cells_not_removed'] and g['no_native_or_model_inference']
assert not d['range_receipt']['cases'][1]['expect']['fixture_match'] and d['kc']['actual_site'] is None
s=d['owner_site_designation'];assert s['site_name_th']=='สวนสาระธรรมวาสนาบารมี' and s['latitude']==15.6882795 and s['longitude']==102.9898702 and s['map_pin_verified']['selected_place_url_fragment']=='!3d15.6882795!4d102.9898702'
assert all(s[k] is None for k in ('survey_latitude','survey_longitude','parcel_id','land_rights','build_permission','supernatural_or_peace_efficacy')) and not s['actual_construction_authorized']
assert d['scriptural_site_crosswalk']['map_point']['latitude']==s['latitude'] and d['scriptural_site_crosswalk']['canon']==dict(books=5,chapters=94,changed=False)
assert d['participation']['synthetic']['actual_permission'] is None
print('R74 27 exact scope checks passed')
