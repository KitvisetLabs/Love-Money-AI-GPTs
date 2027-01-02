import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r322.json').read_text())
assert x['round']=='R322' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_eventual_minima']; assert g['matched_queries']==g['individual_eventual_queries']==2976 and g['individual_finite_checks']==23660 and g['common_finite_checks']==72912 and g['common_analytic_pass_checks']==44308 and g['common_exact_summary_matched']==8
for k in ('guaranteed','outer'):
 assert [r['max_eventual'] for r in g[k]]==[6,10,17,32] and [r['targets_fail_after_first'] for r in g[k]]==[19,35,49,112] and [r['eventual'] for r in g['common'][k]]==[6,10,17,32] and g['common'][k][2]['earlyPass']==[11,12] and g['common'][k][3]['earlyPass']==[28,29]
h=x['independent_checks']['ordinary_partial_id_width']; assert h['cases']==h['complete_within']==30976 and h['overlap_within']==22016 and h['overlap_outside']==7424 and h['empty_overlap']==1536 and h['strict_positive']==h['strict_negative']==1725 and h['exact_zero']==70 and h['unresolved']==27456 and h['actual_effect'] is None
q=x['pg_carbon_r322']; assert q['test_sample_ids']==['1017','1017A','1017B'] and q['value_columns_blank'] and q['evaluation_reports_participant_password'] and q['assigned_value'] is q['uncertainty'] is q['actual_local_assay'] is q['actual_buyer'] is None and not q['contact']
assert len(x['r321_public_access']['pins'])==3
assert x['r320_initial_controls_failure']['exact'] and len(x['r319_public_access']['pins'])==3
assert len(x['r318_public_access']['crosslinks'])==4 and x['r318_w168_correction']['archive']['exact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['source_ci_tests']==5720 and x['navigation']['actual_ci_tests']==5720 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R322 58 pins,18 tracks, SCM2976+30976, AW5720, no actual qualification')
