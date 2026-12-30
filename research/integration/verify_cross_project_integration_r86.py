import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r86.json').read_text());p=d['pins']
assert len(p)==28 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=286,full=286,abbreviated=0,code=12,code_license_unknown=2)
assert len(d['model_intake']['admitted'])==0 and sum(x['access']=='exact-tree-reopened' for x in d['model_intake']['existing_refs_rechecked'])==2 and d['model_intake']['prior_held_count']==19
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'])==(555,557,1674,1651)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==0 and d['dataset']['current_pass']['unconsumed_cursors']==1
assert all(x['accepted'] is None for x in d['water']) and d['water'][3]['actual_potability'] is None and d['water'][4]['actual_lcow'] is None
s=d['owner_site_designation'];assert (s['latitude'],s['longitude'])==(15.6882795,102.9898702) and s['survey_latitude'] is None and not s['actual_construction_authorized']
assert [x['pre_admitted'] for x in d['full_vector']['rows']]==[True,False,True,False,False] and d['full_vector']['rows'][3]['conservative_false_rejection']
assert d['gte']['noncooperative_bypass_overwritten'] and all(x['final_matches_winner'] and x['stages_remaining']==0 for x in d['gte']['paired_process_rows'])
assert all(x['expect']['actual_available_water'] is None for x in d['kc']['cases']) and not d['range_receipt']['cases'][1]['expect']['floor_scope']
assert d['participation']['synthetic']['actual_approval'] is None
print('R86 28 exact scope checks passed')
