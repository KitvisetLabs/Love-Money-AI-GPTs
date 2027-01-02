import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r321.json').read_text())
assert x['round']=='R321' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_uniform_minima']; assert g['minimum_queries']==g['matched_queries']==2976 and g['score_evaluations']==5819028 and g['midpoint_gap_checks']==360220 and g['common_scan_matched']==8
for k in ('guaranteed','outer'):
 assert [r['max_min'] for r in g[k]]==[6,10,11,17] and [r['max_bound'] for r in g[k]]==[10,19,23,46] and [r['commonMinimum'] for r in g['common'][k]]==[6,10,11,28]
h=x['independent_checks']['ordinary_heterogeneous_unequal_attrition']; assert h['cases']==h['contains']==30976 and h['empty_overlap']==1536 and h['overlap_mismatch']==12684 and h['complete_mismatch']==10752 and h['opposite']==1104 and h['identified']==h['identified_correct']==3450 and h['actual_effect'] is None
q=x['pg_carbon_r321']; assert q['reference_id']=='1017' and q['conditional_point_ratio']==5 and q['reference_1017_analyte_certificate'] is q['buyer_spec'] is q['actual_local_assay'] is None and not q['contact']
a=x['r321_public_access']; assert len(a['pins'])==3 and all(p['exact'] for p in a['pins']) and a['owner'] and a['data']['announced_changed_timetable']['conditional_weekly_total_trips']==404 and a['data']['cash_for_no_smartphone_reported'] and a['data']['actual_paid_revenue'] is a['data']['actual_trip_completion'] is None and not a['data']['contact']
assert x['r320_initial_controls_failure']['exact'] and len(x['r319_public_access']['pins'])==3
assert len(x['r318_public_access']['crosslinks'])==4 and x['r318_w168_correction']['archive']['exact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['source_ci_tests']==5702 and x['navigation']['actual_ci_tests']==5702 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R321 58 pins,18 tracks, SCM2976+30976, AW5702, no actual qualification')
