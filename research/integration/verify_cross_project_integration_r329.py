import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r329.json').read_text())
assert x['round']=='R329' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_pair_loss'];assert g['nodes']==74 and g['eligible']==56 and g['examined']==1540 and g['hist']=={'23':1481,'24':53,'27':1,'null':5}
assert g['match']==dict(rows=1540,tuple=True,unions=True) and g['high']['nodes']==[49,58] and g['high']['min']==27
assert len(x['independent_checks']['ordinary_squared_regret'])==10 and x['mandatory']==special and x['navigation']['packets']==1953
assert x['pg_carbon_r329']['actual_local_assay'] is None and x['pg_carbon_r329']['actual_buyer'] is None
assert x['r328_air_n_scope_correction']['r325_area_attribution']=='conditional_only'
assert len(x['r324_supplement']['pins'])==6 and all(z['exact'] for z in x['r324_water_crosslinks'].values())
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R329 58 pins,18 tracks, pair-loss and squared regret')
