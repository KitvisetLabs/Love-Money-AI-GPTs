import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r319.json').read_text())
assert x['round']=='R319' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_continuous_support']; assert g['matched']==4628 and g['pairs']==73068 and g['direct_checks']==4688 and g['prior_grid_checks']==8184 and g['changed_support_bounds']==248 and g['changed_status']==0
for q in (g['guaranteed'],g['outer']): assert q['interval']==986 and q['singleton']==0 and q['grid_selected']==878 and q['additional_supported']==108 and q['never']==1328
h=x['independent_checks']['ordinary_unequal_attrition']; assert h['cases']==1936 and h['empty_overlap']==96 and h['nonzero_complete_case']==1204 and h['full_completion_contains_zero']==1936 and h['actual_effect'] is None
q=x['pg_carbon_r319']; assert q['public_method_labels']==['SIMS','XPS'] and q['actual_bulk_impurity_measurement'] is q['actual_buyer'] is q['actual_local_assay'] is None and not q['contact']
a=x['r319_public_access']; assert len(a['pins'])==3 and all(p['exact'] for p in a['pins']) and a['owner'] and a['data']['february_NBT']['reported_fares_THB']==[20,10,7] and a['data']['reported_distance_delta_km']==1.5 and a['data']['actual_paid_revenue'] is a['data']['actual_local_permission'] is None and not a['data']['contact']
assert len(x['r318_public_access']['crosslinks'])==4 and x['r318_w168_correction']['archive']['exact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['source_ci_tests']==5666 and x['navigation']['actual_ci_tests']==5666 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R319 58 pins,18 tracks, SCM4628+1936, AW5666, no actual qualification')
