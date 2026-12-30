import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r62.json').read_text())
p=d['pins'];assert len(p)==24 and len({x['repo'] for x in p})==11 and len(d['review'])==4
assert all(re.fullmatch('[0-9a-f]{40}',x[k]) for x in p for k in ('sha','blob'))
assert p[19]['blob']==p[20]['blob'] and d['model']['observed']==dict(models=134,full=134,abbreviated=0,code=12,code_license_unknown=2) and len(d['model']['negative_controls'])==9 and not d['model']['authorization']
assert (d['navigation']['packets'],d['navigation']['records'],d['navigation']['paths'],d['navigation']['actual_ci_tests'],d['navigation']['fail'])==(439,441,1326,1303,0)
assert d['dataset']['screened']==59 and not d['dataset']['complete_account_export'] and d['dataset']['current_pass']['added']==1
w=d['water'];assert all(x['accepted'] is None for x in w) and w[0]['actual_field_yield'] is None and not w[1]['actual_same_conditions'] and w[2]['actual_annual_observed'] is None and w[3]['actual_potability'] is None and all(v>9.9 for v in w[4]['conditional_product_to_FAC']) and w[4]['actual_accepted_LCOW'] is None
v=d['full_vector']['rows'];assert len(v)==2 and v[0]['strict_forward_pass'] and not v[1]['strict_forward_pass'] and d['full_vector']['between_pass_mutation_trailing_short_denied'] and not d['full_vector']['strict_inverse_gate_relaxed']
g=d['gte']['rows'][1];assert g['fp16']['raw_vector_bytes']*2==g['fp32']['raw_vector_bytes'] and g['fp16']['metric']['ndcg_at10']<g['fp32']['metric']['ndcg_at10'] and g['fp16']['metric']['recall_at100']==g['fp32']['metric']['recall_at100'] and not d['gte']['actual_miracl_benchmark']
assert d['kit_workflow_correction']['conclusion']=='success'
assert d['range_receipt']['cases'][1]['expect']['decoded_equal'] and not d['range_receipt']['cases'][1]['expect']['observed']
assert d['kc']['actual'] is None and d['kc']['cases'][1]['expect']['added_dialogue_effect'] is None and not d['kc']['cases'][1]['expect']['kc_efficacy']
s=d['emissions']['synthetic'];assert s['conditional_new_inventory_total']==85.5 and s['actual_local_concentration'] is None and s['actual_health_effect'] is None
print('R62 24 exact pins and research boundaries checked')
