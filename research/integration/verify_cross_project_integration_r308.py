import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r308.json').read_text())
assert x['round']=='R308' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_continuous_phases'];assert g['profile_weight_records']==g['matched']==288 and g['segments']==g['segment_matched']==90 and g['prior_probes']==792 and g['positive_prior']==72 and g['held_prior']==288 and g['min_then_max']==15 and g['max_then_min']==3
h=x['independent_checks']['ordinary_continuous_dependence'];assert h['profiles']==80 and h['arm_positive']==39 and h['arm_row_different']==57 and h['actual_effect'] is None
q=x['pg_carbon_r308'];assert q['catalog_grades']==4 and q['area_m2_g']==[800,135] and q['area_ratio']=='160/27' and q['diameter_ratio']=='30/7' and q['g2_card_exact'] and q['g2_blank_fields']==17 and q['actual_lot'] is q['actual_buyer'] is q['actual_local_grade'] is q['actual_battery_performance'] is None and not q['contact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5468 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R308 58 pins,18 tracks, SCM288+90, AW5468, no actual qualification')
