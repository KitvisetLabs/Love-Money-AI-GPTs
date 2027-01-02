import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r307.json').read_text())
assert x['round']=='R307' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_budget'];assert g['profiles']==g['matched']==192 and g['probes']==g['probe_matched']==792 and g['feasible']==504 and g['held']==288 and g['positive_max']==72 and g['positive_min']==24
h=x['independent_checks']['ordinary_continuous_width'];assert h['profiles']==64 and h['positive']==45 and h['binary_full']==36 and h['continuous_full']==9 and h['strict_below_global']==4 and h['actual_effect'] is None
q=x['pg_carbon_r307'];assert q['external_lot_measurements']==[476,491,493,502] and q['pass_count']==1 and q['observed_count']==4 and q['retest_elapsed'] and q['blank_fields']==17 and q['actual_supplier_tolerance'] is q['actual_local_grade'] is q['actual_buyer'] is q['actual_quote'] is q['actual_payment'] is None and not q['lab_contact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5450 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R307 58 pins,18 tracks, SCM192+792, AW5450, no actual qualification')
