import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r311.json').read_text())
assert x['round']=='R311' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_coupled_paths'];assert g['paths']==g['matched']==648 and g['flags']==g['flags_matched']==2592 and g['extrema']==g['extrema_matched']==1296 and g['held']==270 and g['stationary']==97 and g['direct_margin_checks']==3888 and g['counts']==[502,286,307,43] and g['refinements']==[36,36,3,21]
h=x['independent_checks']['ordinary_general_offsets'];assert h['profiles']==125 and h['positive']==88 and h['tight_global_lipschitz']==32 and h['actual_effect'] is None
q=x['pg_carbon_r311'];assert q['ratio']=='80/53' and q['historical_vendor_descriptor_area']==800 and q['prior_paper_descriptor_area']==530 and q['lot_identity'] is q['local_grade'] is q['actual_buyer'] is q['actual_application'] is None and not q['contact']
assert x['r310_uq_prior_broad']['conclusion']=='cancelled' and x['r310_kit_corrected_broad']['conclusion']=='success'
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5522 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R311 58 pins,18 tracks, SCM648+3888, AW5522, no actual qualification')
