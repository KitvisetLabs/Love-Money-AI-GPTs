import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r305.json').read_text())
assert x['round']=='R305' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_erosion'];assert g['profiles']==g['matched']==192 and g['probes']==g['probe_matched']==432 and g['ambient_positive']==6 and g['intrinsic_positive']==18
h=x['independent_checks']['ordinary_signed_symmetry'];assert h['profiles']==h['swap_closed']==h['swap_open']==125 and h['closed_asym']==68 and h['open_asym']==60 and h['closed_open_different']==65 and h['actual_effect'] is None
q=x['pg_carbon_r305'];assert q['three_THB']+q['conditional_chnso_three_THB']==q['conditional_combined_THB']==7700 and q['not_quote'] and q['actual_accredited_char'] is q['qualified_local_mass'] is q['actual_buyer'] is q['actual_lot'] is None and not q['lab_contact']
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5414 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R305 58 pins,18 tracks, SCM192+432, AW5414, no actual qualification')
