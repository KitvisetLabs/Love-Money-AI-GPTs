import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r312.json').read_text())
assert x['round']=='R312' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_feasible_sets'];assert g['cases']==g['matched']==1296 and g['roots']==g['root_matched']==351 and g['held']==270 and g['monotone']==1393 and g['counts']==dict(full=329,one_interval=333,isolated_only=129,mixed_points_intervals=18,empty=487) and g['root_counts']==dict(linear=269,quadratic_surd=63,quadratic_rational=19)
h=x['independent_checks']['ordinary_general_row'];assert h['profiles']==125 and h['positive']==100 and h['strict_arm_row']==93 and h['actual_effect'] is None
q=x['pg_carbon_r312'];assert q['ratio']=='34/27' and q['gap']==35 and q['historical_sku']!=q['current_sku'] and not q['same_sku'] and q['local_grade'] is q['actual_buyer'] is q['actual_lot'] is None and not q['contact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5540 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R312 58 pins,18 tracks, SCM1296+351, AW5540, no actual qualification')
