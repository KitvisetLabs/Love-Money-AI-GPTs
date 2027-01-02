import json,re
from pathlib import Path
p=Path(__file__).parent;x=json.loads((p/'cross_project_integration_r317.json').read_text())
assert x['round']=='R317' and x['research_owner']=='Kanutsanan Pongpanna'
pins=x['pins'];assert len(pins)==58==x['independent_checks']['exact'] and len({a['repo'] for a in pins})==11
assert len({(a['repo'],a['sha'],a['path']) for a in pins})==58 and all(re.fullmatch('[0-9a-f]{40}',a['sha']) and re.fullmatch('[0-9a-f]{40}',a['blob']) and a['owner_trailer_verified'] for a in pins)
m={(a['repo'],a['sha'],a['path'],a['blob']) for a in pins};core=x['core_queue']['tracks'];special=x['special_queue']['tracks'];added=x['additive_strategy']
assert len(core)==11 and len(special)==5 and len(added)==2 and len({t['id'] for t in core+special+added})==18
assert all(t['accepted_endpoint'] is None and t['source_pins'] and t['strategy_dependency'] for t in core+special+added)
assert all((a['repo'],a['sha'],a['path'],a['blob']) in m for t in core+special+added for a in t['source_pins'])
g=x['independent_checks']['scm_pareto']; assert g['pairs']==372 and g['zero_denominator']==276 and g['zero_baseline']==270 and g['matched_points']==4628 and g['matched_targets']==744 and g['dominance_checks']==49106 and g['cross_envelope_checks']==2314 and g['prior_grid_checks']==50
for q in (g['guaranteed'],g['outer']): assert q['floors']==88 and q['ratios']==82 and q['points']==2314 and q['all']==24553 and q['dominated']==22239
h=x['independent_checks']['ordinary_relaxed_margin']; assert h['tables']==255 and [r['eligible'] for r in h['totals']]==[257,6273,12869] and [r['nonzeroCommon'] for r in h['totals']]==[0,5784,11508] and h['actual_effect'] is None
q=x['pg_carbon_r317']; assert q['documentary_gate_count']==2 and [q[k] for k in ('flake_structural_fields','flake_chemical_fields','sheet_structural_fields','sheet_chemical_fields')]==[3,3,3,1] and q['actual_buyer'] is q['actual_local_assay'] is q['actual_quote'] is None and not q['contact'] and q['request_status']=='NOT_SUBMITTED'
assert x['farmer_retention_r300']['no_actual_local_inputs'] and not x['farmer_retention_r300']['actual_contact']
assert x['mandatory']==special and x['navigation']['source_ci_tests']==5630 and (x['navigation']['actual_ci_tests'] is None or (x['navigation']['actual_ci_tests']==5630 and x['navigation']['final_ci_passed']))
assert x['model']['observed']==dict(models=364,full=364,abbreviated=0,code=16,code_license_unknown=2) and not x['model']['authorization']
assert not x['dataset']['complete_account_export'] and not x['dataset']['raw_publication'] and all(a['unmerged'] for a in x['review'])
print('R317 58 pins,18 tracks, SCM4628+255, AW5630, no actual qualification')
