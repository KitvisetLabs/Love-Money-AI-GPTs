import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r316.json').read_text())
assert x['round']=='R316' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_threshold']; assert g['pairs']==g['matched_pairs']==648 and g['positive_cells']==g['matched_cells']==9300 and g['held_zero_baseline']==270 and g['independent_margin_checks']==3720
assert g['status_counts']=={'pass':6162,'fail':1453,'floor_below':1685,'zero_union_isolated':52,'zero_union_empty':224}
h=x['independent_checks']['ordinary_nonuniform_kernel']; assert h['seeds']==6560 and h['groups']==6304 and h['capped_ordered_pairs']==7074 and h['unbounded_alternatives']==9314 and h['shared_zero_pairs']==6304 and h['actual_effect'] is None
q=x['pg_carbon_r316']; assert q['distinct_event_fields']==4 and q['date_fields']==['manufacture','release','expiration','retest'] and q['standard_warranty_from_shipment_year']==1 and q['actual_buyer'] is q['actual_local_grade'] is q['actual_lot'] is None and not q['contact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['source_ci_tests']==5612 and (x['navigation']['actual_ci_tests'] is None or (x['navigation']['actual_ci_tests']==5612 and x['navigation']['final_ci_passed']))
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R316 58 pins,18 tracks, SCM648+9300+6560, AW5612, no actual qualification')
