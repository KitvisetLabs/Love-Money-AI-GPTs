import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r303.json').read_text())
assert x['round']=='R303' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_cap_areas'];assert g['profiles']==g['matched']==192 and g['grid_matches']==1536 and g['point_domains']+g['area_domains']==192 and g['positive_joint_loss']==42 and sum(g['retained'].values())==192
h=x['independent_checks']['ordinary_mixed_error'];assert h['profiles']==36 and h['closed_two_witness']==2 and h['closed_four_witness']==h['open_four_witness']==4 and h['actual_gamma'] is h['actual_delta'] is None
q=x['pg_carbon_r303'];assert len(q['general_sample_scope'])==3 and q['exact_certificate_mapping'] is q['pangola_char_matrix'] is q['dry_basis'] is q['qualified_local_mass'] is q['actual_buyer'] is q['actual_lot'] is None and not q['lab_contact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5378 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R303 58 pins,18 tracks, SCM192 areas/1536 grid, AW5378, no actual qualification')
