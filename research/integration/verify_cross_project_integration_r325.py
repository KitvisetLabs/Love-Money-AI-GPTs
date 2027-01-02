import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r325.json').read_text())
assert x['round']=='R325' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_targeted'];assert g['nodes']==74 and g['edges']==2701 and g['shortest']==[5,7,10,16] and g['side_checks']==4019088
assert all(t==dict(edges=2701,paths=4,bottlenecks=73,priorEdges=2211,strictFixedK=16,nonincrease=66) for t in g['match'].values())
h=x['independent_checks']['ordinary_nested_slack'];assert len(h)==9 and all(r['cases']==30976 and r['holds']==r['covered_if_holds'] for r in h) and h[-1]['covered']==30976
q=x['pg_carbon_r325'];assert q['reference_1017_assigned_value'] is q['actual_local_assay'] is q['actual_buyer'] is None and q['carbon_reference_mass_pct']==50.5 and q['ash_reference_mass_pct']==40.2
assert x['r323_lkl_correction']['exact']==[True]*3 and x['r323_lkl_correction']['ci'][0][2]=='success'
assert len(x['r324_supplement']['pins'])==6 and x['r324_supplement']['industrial_water']['actual_local_qualified_water'] is None
assert all(z['exact'] for z in x['r324_water_crosslinks'].values())
assert len(x['r321_public_access']['pins'])==3 and len(x['r318_public_access']['crosslinks'])==4
assert x['r320_initial_controls_failure']['exact'] and x['r318_w168_correction']['archive']['exact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5774 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R325 58 pins,18 tracks, SCM targeted refinement and nested sensitivity; AW5774')
