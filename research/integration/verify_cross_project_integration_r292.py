import json,re
from pathlib import Path
p=Path(__file__).parent
x=json.loads((p/'cross_project_integration_r292.json').read_text())
assert x['round']=='R292' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==55==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==55 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins}
core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy'];assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_integrals'];assert g['rows']==g['matched']==10 and g['tail100']['signed']=='-114254727702088913/23740918246659900'
assert x['mandatory']==special and x['navigation']['actual_ci_tests']==5180 and x['navigation']['final_ci_passed']
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
assert x['scoped_sources'][0]['corrected']['conclusion']=='success all3' and any('initial-w142-failure' in a['path'] for a in pins)
print('R292 55 exact pinned scope rows and 18 independent tracks; correction preserved')
