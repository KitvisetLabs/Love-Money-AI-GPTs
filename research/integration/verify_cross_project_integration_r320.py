import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r320.json').read_text())
assert x['round']=='R320' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_grid_regret']; assert g['matched_targets']==744 and g['piecewise_checks']==41926 and g['segments']==12946 and g['unattained_nearest']==67 and g['max_uniform_N']==46
for q in (g['guaranteed'],g['outer']): assert q['nonzeroA']==72 and q['nonzeroB']==171 and q['maxA']=='145523/9981136' and q['maxB']=='39/1360'
h=x['independent_checks']['ordinary_heterogeneous_attrition']; assert h['cases']==h['full_bounds_contains_actual']==4096 and h['overlap_sign_mismatch']==1504 and h['complete_case_sign_mismatch']==1120 and h['strict_opposite']==96 and h['identified_sign_correct']==896 and h['actual_effect'] is None
q=x['pg_carbon_r320']; assert q['ash_status']==['certified','non-certified reference'] and q['actual_local_assay'] is q['actual_buyer'] is None and not q['contact']
assert x['r320_initial_controls_failure']['exact'] and len(x['r319_public_access']['pins'])==3
assert len(x['r318_public_access']['crosslinks'])==4 and x['r318_w168_correction']['archive']['exact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['source_ci_tests']==5684 and x['navigation']['actual_ci_tests']==5684 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R320 58 pins,18 tracks, SCM744+4096, AW5684, no actual qualification')
