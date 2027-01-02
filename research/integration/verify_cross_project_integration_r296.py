import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r296.json').read_text())
assert x['round']=='R296' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==55==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==55 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_coupled'];assert g['endpoints']==g['matched']==36 and g['envelopes']==g['envelope_matched']==6 and g['common_invariant']
h=x['independent_checks']['ordinary_humidity_partial'];assert h['conditioned_assignment_count']==12 and h['global_wrong_tail']=='17/70' and h['full_standardized_contrast'] is None
q=x['pg_carbon_r296'];assert q['qualified_mass'] is q['local_lot'] is q['buyer'] is None and q['denominator_product_forbidden']
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5252 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R296 55 pins,18 independent tracks, SCM36+6, AW5252, no actual qualification')
