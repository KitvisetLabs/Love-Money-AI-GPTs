import json,pathlib,re
d=json.loads(pathlib.Path(__file__).with_name('cross_project_integration_r133.json').read_text())
assert d['round']=='R133' and d['research_owner']=='Kanutsanan Pongpanna'
assert len(d['pins'])==43 and len({p['repo'] for p in d['pins']})==11 and all(p['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in d['pins'])
assert [p['id'] for p in d['mandatory']]==['SCM','AWG-AGRI','AIR-N-FERTILIZER','BIOMASS-FUEL','PANGOLA-FOOD-FLOUR']
assert all(p['accepted_endpoint'] is None for p in d['mandatory'])
assert all(all(any(p['repo']==r['repo'] and p['sha']==r['sha'] and p['path']==r['path'] and p['blob']==r['blob'] for p in d['pins']) for r in x['source_pins']) for x in d['mandatory'])
assert len(d['independent_arithmetic'])==9 and all(x['actual']==x['expected'] for x in d['independent_arithmetic'])
s=d['scm']; rows=s['actual_host']['rows']; assert [[r['stipulated_minimum_support'],r['grid_feasible'],r['selected_weight_bounds'],r['score_bounds']] for r in rows]==s['synthetic_minimum_support']['actual'] and s['actual_host']['actual_selection_rates'] is None and s['actual_host']['measured_mixture_weights'] is None
assert s['unknown_mix'] is None and not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None and all(r['fullObservedNumerator'] is None and r['robustEvidence'] is None for r in s['objective']['censor'] if r['unknown'])
assert d['water']['accepted'] is None and d['navigation']['actual_ci_tests']==2360 and d['navigation']['packets']==791
supp=d['water']['supplement']; assert supp['independent_all_24_rows_match'] and [[x['baseline_served_L'],x['with_aw_served_L'],x['incremental_L'],x['incremental_energy_units_per_L']] for x in supp['fixture']['cases']]==[[0,4,4,2],[4,6,2,4],[8,8,0,None]]
assert all(supp['fixture'][k] is None for k in ('actual_delivery_L','actual_quality','actual_lcow','avoided_cost','accepted'))
assert all(x['accepted'] is None for x in d['pangola']['entries'])
assert d['model']['observed']['models']==364 and not d['model']['authorization'] and d['dataset']['screened']==74 and d['dataset']['releases']==25 and d['dataset']['new_records']==1 and d['dataset']['prior_release_blobs_preserved']==24 and not any(d['dataset'][k] for k in ('complete_account_export','raw_publication','training_rights'))
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['owner_site_designation']['latitude']==15.6882795 and d['owner_site_designation']['longitude']==102.9898702 and d['owner_site_designation']['build_permission'] is None
print('R133 exact structures, five priority deltas and marginal field-service supplement; no empirical deployment')
