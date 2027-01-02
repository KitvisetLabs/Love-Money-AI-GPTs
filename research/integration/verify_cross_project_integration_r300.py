import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r300.json').read_text())
assert x['round']=='R300' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_individual_caps'];assert g['profiles']==g['matched']==240 and g['feasible']==114 and g['held']==126 and g['vertices']==g['matched_vertices']==293 and g['baseline_matches']==48
h=x['independent_checks']['ordinary_target_mix'];assert h['pooled']=='5/8' and h['lambda0']=='3/4' and h['lambda1']=='1/2' and h['actual_causal_claim'] is None
q=x['pg_carbon_r300'];assert q['xps_three_THB']+q['prior_JGSEE_three_THB']==q['conditional_sum_THB']==24300 and q['not_quote'] and q['qualified_local_mass'] is q['actual_buyer'] is q['actual_lot'] is None and not q['lab_contact']
r=x['farmer_retention_r300'];assert r['giz']['modeled_tie_straw_revenue_THB_rai']==600 and r['giz']['modeled_profit_difference_THB_rai']==-100 and r['oae']['collectors_with_advance_contract']==0 and r['no_actual_local_inputs'] and not r['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5324 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R300 58 pins,18 tracks, SCM240+293, AW5324, grower retention gate')
