import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r330.json').read_text())
assert x['round']=='R330' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_triples'];assert g['domain']==27720 and g['skip']==270 and g['valid']==27450 and g['feasible']==27448
assert g['match']['exact']==27450 and g['match']['checksum']==73551 and g['match']['certs']==[[42,49,58],[49,50,58]]
assert x['independent_checks']['ordinary_minimax']['minimax_regret']=='1/9' and x['mandatory']==special and x['navigation']['actual_ci_tests']==5864 and x['navigation']['final_ci_passed']
assert x['pg_carbon_r330']['qualified_actual'] is None and x['pg_carbon_r330']['local_grade'] is None and x['pg_carbon_r330']['buyer'] is None
assert len(x['r330_supplement']['pins'])==7 and all(p['exact'] for p in x['r330_supplement']['pins'])
assert not x['r330_supplement']['feedback']['ratings_required_for_service'] and x['r330_supplement']['dependence']['bound']==['0','1/6']
assert len(x['r324_supplement']['pins'])==6 and all(z['exact'] for z in x['r324_water_crosslinks'].values())
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2)
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R330 58 pins,18 tracks, triple obstructions and feedback/marginal safeguards')
