import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r80.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=260,full=260,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==7 and len(d['model_intake']['exact_tree_unavailable'])==6
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(525,527,1584,1561)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==2 and d['dataset']['current_pass']['legacy_unreconciled_cursor_tally']==14
assert all(x['accepted'] is None for x in d['water'])
assert d['water'][0]['conditional_elapsed_h']==89 and d['water'][3]['actual_qualified_potability'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert [x['all_read_bytes'] for x in d['full_vector']['rows']]==[284,284,176] and all(x['canonical_residual_pass'] and x['all_three_mutations_denied'] for x in d['full_vector']['rows']) and not d['full_vector']['rows'][-1]['strict_forward_pass']
assert all(x['all_exact_dots_equal'] for x in d['gte']['rows']) and d['gte']['per_use_full_digest_validation']
assert d['kc']['actual_site_pixel'] is None and d['range_receipt']['cases'][1]['expect']['pair_match'] and not d['range_receipt']['cases'][1]['expect']['fixture_match']
print('R80 28 exact scope checks passed')
