import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r314.json').read_text())
assert x['round']=='R314' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_exclusive'];assert g['pairs']==648 and g['rows']==g['matched']==1944 and g['held']==270 and g['checks']==16200 and g['open_endpoints']==432 and g['counts']=={'increasing_only/empty':492,'decreasing_only/empty':480,'symmetric_difference/empty':360,'decreasing_only/positive_length':132,'symmetric_difference/positive_length':236,'increasing_only/isolated_only':52,'decreasing_only/isolated_only':36,'symmetric_difference/isolated_only':52,'increasing_only/positive_length':104}
h=x['independent_checks']['ordinary_three_way_balance'];assert h['subsets']==70 and h['balanced_tables']==2 and h['ordered_pairs']==4 and h['stable_map_checks']==512 and h['contrast_distribution']=={'-4':1,'0':2,'4':1} and h['actual_effect'] is None
q=x['pg_carbon_r314'];assert q['observed_lots']==5 and q['fifth_area_m2_g']==484.5 and q['mean_m2_g']==489.3 and q['hypothetical_min500_pass']==1 and q['actual_supplier_tolerance'] is q['local_grade'] is q['actual_buyer'] is q['actual_lot'] is None and not q['contact']
assert x['r313_root_transient_ci']['retry_status']=='success' and x['owner_new_civilization_vision']['base_fusion_gold_revenue']==0
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5576 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R314 58 pins,18 tracks, SCM1944, AW5576, no actual qualification')
