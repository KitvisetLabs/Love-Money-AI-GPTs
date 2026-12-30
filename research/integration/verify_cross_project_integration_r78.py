import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r78.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=246,full=246,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['held'])==14 and len(d['model_intake']['admitted'])==2
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(515,517,1554,1531)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==2 and d['dataset']['current_pass']['legacy_unreconciled_cursor_tally']==14
assert all(x['accepted'] is None for x in d['water'])
assert d['water'][1]['actual_matched_low_RH_surface'] is None and d['water'][3]['actual_drinking_clearance'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert len(d['full_vector']['rows'])==5 and all(x['independent_full_solve_agrees'] for x in d['full_vector']['rows']) and d['full_vector']['full_guarded_stream_not_integrated']
assert d['gte']['exact_byte_crossover_nonzero_each']==381 and d['gte']['no_native_or_model_inference']
assert d['kc']['actual_recurrence'] is None and not d['range_receipt']['cases'][1]['expect']['byte_match']
print('R78 28 source scope checks passed')
