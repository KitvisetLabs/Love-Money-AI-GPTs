import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r301.json').read_text())
assert x['round']=='R301' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_cap_thresholds'];assert g['profiles']==g['profile_matched']==192 and g['probes']==g['probe_matched']==368 and g['feasible']==356 and g['retained']==108
h=x['independent_checks']['ordinary_rh_measurement'];assert h['closed_threshold_pp']==h['open_strictly_greater_than']==5 and h['closed_boundary_counts']==[-4,4] and h['open_at_boundary_counts']==[0,0] and h['actual_threshold'] is h['actual_causal_claim'] is None
q=x['pg_carbon_r301'];assert q['three_THB']+q['prior_subtotal_THB']==q['conditional_sum_THB']==30900 and q['not_quote'] and q['qualified_local_mass'] is q['actual_buyer'] is q['actual_lot'] is None and not q['lab_contact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5342 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R301 58 pins,18 tracks, SCM192+368, AW5342, no actual qualification')
