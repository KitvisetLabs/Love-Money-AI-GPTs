import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r318.json').read_text())
assert x['round']=='R318' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_scalarization']; assert g['cells']==g['matched']==8184 and g['positive_pairs']==372 and g['held_zero_union']==276 and g['strict']==523 and g['change']==0 and g['independent_alternative_evaluations']==414590
for q in (g['guaranteed'],g['outer']): assert q==dict(selected=878,total=25454,ties=1,notSelected=1436)
h=x['independent_checks']['ordinary_joint_attrition']; assert h['cases']==256 and h['counts']=={'-1':48,'0':160,'1':48} and h['overlap2']==192 and h['overlap3']==64 and h['full_witness_bounds']==['0','1/2'] and h['actual_effect'] is None
q=x['pg_carbon_r318']; assert q['chemical_scope_explicitly_excluded'] and q['scope_coverage_count']==1 and q['required_count']==2 and q['actual_buyer'] is q['actual_local_assay'] is None and not q['contact']
a=x['r318_public_access']; assert len(a['pins'])==2 and len(a['root_navigation'])==2 and len(a['crosslinks'])==4 and all(p['exact'] and p['owner'] and p['link_count']==1 for p in a['crosslinks']) and a['actual_local_fields_null'] and a['actual_local_route'] is a['actual_approval'] is a['actual_partner'] is None and a['base_gold_revenue_THB']==0
assert x['r318_w168_correction']['archive']['exact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['source_ci_tests']==5648 and x['navigation']['actual_ci_tests']==5648 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R318 58 pins,18 tracks, SCM8184+256, AW5648, no actual qualification')
