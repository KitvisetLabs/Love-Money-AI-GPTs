import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r76.json').read_text());p=d['pins']
assert len(p)==27 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=238,full=238,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(505,507,1524,1501)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==15
assert all(w['accepted'] is None for w in d['water'])
assert d['water'][0]['conditional_ss_between']!=d['water'][0]['reported_ss_between'] and d['water'][2]['actual_recovery_efficiency'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert sum(x['cap3000_admitted'] for x in d['full_vector']['rows'])==6 and all(x['exact_result_equal'] for x in d['full_vector']['rows']) and d['full_vector']['full_residual_and_digest_scans_retained']
assert d['gte']['full_both_streams_consumed'] and d['gte']['wrong_id_and_digest_denied'] and d['gte']['native_devices']==0
assert d['kc']['actual_site_supply'] is None and d['kc']['actual_consent'] is None and not d['range_receipt']['cases'][1]['expect']['review_match']
print('R76 27 exact scope checks passed')
