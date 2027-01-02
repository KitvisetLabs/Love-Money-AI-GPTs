import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r309.json').read_text())
assert x['round']=='R309' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_inverse'];assert g['weighted_profiles']==288 and g['thresholds']==g['matched']==126 and g['held']==270 and g['linear']==76 and g['zero']==18 and g['quadratic_rational']==3 and g['surd']==29 and g['phase_checks']==378
h=x['independent_checks']['ordinary_mixed_offsets'];assert h['profiles']==144 and h['positive']==42 and h['improved']==28 and h['actual_effect'] is None
q=x['pg_carbon_r309'];assert q['ratio']=='137/62' and q['percent_increase']=='3750/31' and q['abstract_increase']==220 and q['confounded'] and q['local_grade'] is q['actual_buyer'] is q['actual_application'] is None and not q['contact']
assert x['r308_root_correction']['success'] and x['r308_root_correction']['data_unchanged'] and x['r309_uq_correction']['success'] and len(x['r309_uq_correction']['initial_failures'])==2
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5486 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R309 58 pins,18 tracks, SCM126+270, AW5486, no actual qualification')
