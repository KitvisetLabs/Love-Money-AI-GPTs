import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r313.json').read_text())
assert x['round']=='R313' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_simultaneous_sets'];assert g['pairs']==648 and g['rows']==g['matched']==1296 and g['held']==270 and g['checks']==11016 and g['counts']=={'union/full':193,'intersection/full':136,'intersection/positive_length':172,'union/isolated_only':52,'intersection/empty':296,'union/positive_length':179,'union/empty':224,'intersection/isolated_only':44}
h=x['independent_checks']['ordinary_joint_balance'];assert h['marginal_pairs']==36 and h['joint_pairs']==18 and h['cross_balanced']==16 and h['stable_map_checks']==288 and h['actual_effect'] is None and h['contrast_distribution']=={'-4':1,'-2':8,'0':18,'2':8,'4':1}
q=x['pg_carbon_r313'];assert q['paper_thickness_nm']==[6,8] and q['vendor_nominal_nm']==5 and not q['lot_join'] and q['local_grade'] is q['actual_buyer'] is q['actual_lot'] is None and not q['contact']
f=x['r313_food_provenance'];assert f['duplicate_self_reported_id']=='KE/P/2025/5269' and f['draft_unsent'] and not any(f[k] for k in ('record_identity_verified','species_verified','food_permit_verified','actual_contact'))
w=x['owner_new_civilization_vision'];assert w['exact']==3 and len(w['pins'])==3 and w['base_fusion_gold_revenue']==0 and all(z['conclusion']=='success' for z in w['ci'])
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5558 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R313 58 pins,18 tracks, SCM648+1296, AW5558, no actual qualification')
