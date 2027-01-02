import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r331.json').read_text())
assert x['round']=='R331' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_quadruples'];assert g['domain']==367290 and g['skipPair']==7145 and g['skipTriple']==103 and g['valid']==360042 and g['feasible']==360041
assert g['match']['cert']==[[36,37,49,58]] and all(g['match'][k] for k in ('domain','excluded','eligible','feasible','countSums','lexSum')) and g['witnessChecksum']==1321885
assert x['independent_checks']['ordinary_asymmetric_minimax']['actual_effect'] is None and x['mandatory']==special and x['navigation']['source_ci_tests']==5882 and x['navigation']['actual_ci_tests']==5882 and x['navigation']['final_ci_passed']
assert x['pg_carbon_r331']['qualified_actual'] is None and x['pg_carbon_r331']['certified_assigned_value'] is None
assert len(x['r331_feedback_crosslinks'])==4 and all(p['exact'] and p['link'] for p in x['r331_feedback_crosslinks'])
assert len(x['r330_supplement']['pins'])==7 and not x['r330_supplement']['feedback']['ratings_required_for_service']
assert len(x['r324_supplement']['pins'])==6 and all(z['exact'] for z in x['r324_water_crosslinks'].values())
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2)
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R331 58 pins,18 tracks, fourth obstruction and feedback crosslinks')
