import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r323.json').read_text())
assert x['round']=='R323' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_nonuniform'];assert g['nodes']==35 and g['edges']==595 and g['shortest']==[5,8,10,21] and g['side_checks']==885360
assert all(t==dict(edges=595,paths=4,bottlenecks=32) for t in g['match'].values())
h=x['independent_checks']['ordinary_missing_restrictions'];assert len(h)==9 and all(r['cases']==30976 and r['holds']==r['covered_if_holds'] for r in h)
q=x['pg_carbon_r323'];assert q['nominal_full_cross_cells']==2508 and q['actual_completed_cells'] is q['reference_1017_assigned_value'] is q['actual_local_assay'] is q['actual_buyer'] is None
assert len(x['r321_public_access']['pins'])==3 and len(x['r318_public_access']['crosslinks'])==4
assert x['r320_initial_controls_failure']['exact'] and x['r318_w168_correction']['archive']['exact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['packets']==1917 and x['navigation']['json_records']==1919
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R323 58 pins,18 tracks, SCM exact candidate graph + sensitivity; no actual qualification')
