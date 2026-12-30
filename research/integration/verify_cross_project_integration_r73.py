import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r73.json').read_text());p=d['pins']
assert len(p)==26 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=217,full=217,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(494,496,1491,1468,0)
assert d['dataset']['screened']==60 and d['dataset']['new_records']==1 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['unconsumed_cursors']==17
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_individual_pairs'] is None and w[1]['actual_pooled_SEC'] is None and w[2]['actual_sorbent_loading_kg_m2'] is None and w[3]['actual_potability'] is None and w[4]['actual_water_right'] is None
v=d['full_vector'];assert len(v['rows'])==5 and all(x['guarded_divisions']==2556 and x['cap3000_admitted'] and x['exact_quality_pass'] for x in v['rows']) and not v['predeclared_division_count_variation_hypothesis'] and v['physical_memory_peak'] is None
h=d['gte'];assert sum(x['orders'] for x in h['rows'])==12 and not h['predeclared_fp16_transition_hypothesis'] and h['exact_original_cosine_invariant'] and h['native_devices']==0
assert not d['range_receipt']['cases'][1]['expect']['fixed_digest_match'] and d['kc']['actual_site'] is None and d['kc']['cases'][0]['expect']['site_water'] is None
s=d['owner_site_designation'];assert s['site_name_th']=='สวนสาระธรรมวาสนาบารมี' and s['latitude'] is None and not s['actual_construction_authorized']
q=d['participation'];assert q['dataset_record']=='CTX15-001' and F(q['public_source']['conditional_ban_du_share'])==F(7241,9467) and q['synthetic']['actual_site_rights'] is None
print('R73 26 exact scope checks passed')
