import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name('cross_project_integration_r42.json').read_text(encoding='utf-8'))
p=d['pins']; assert d['research_owner']=='Kanutsanan Pongpanna' and len(p)==16 and len({x['repo'] for x in p})==11
assert all(re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in p)
assert len(d['review'])==4 and all(not r['merge'] and any(x['repo']==r['repo'] and x['sha']==r['head'] for x in p) for r in d['review'])
h=d['host']; assert len(h['uq']['rows'])==2 and h['uq']['qpu_runs']==0 and not h['uq']['selector_authority']
assert all(x['old_mapping_mutation_observed'] and x['mutated_consumption_denied'] and x['future_mask']==16 and x['strong_mask']==31 for x in h['uq']['rows'])
assert h['kit']['seal_mask']==15 and h['kit']['native_devices']==0 and h['kit']['actual_qwen_bytes']==0
assert [x['accepted'] for x in h['kit']['rows']]==[True,False]
assert h['kit']['rows'][1]['underlying_digest_matches'] and not h['kit']['rows'][1]['view_matches_pin']
w=d['water']; assert F(str(w['awg_sec_gross_kWh_L']))*1000==w['awg_gross_kWh_m3']
assert all(abs(w['pg_nominal_kW']/q-e)<1e-12 for q,e in zip(w['pg_hypothetical_flow_m3_h'],w['pg_conditional_kWh_m3']))
assert [F(str(w['awg_sec_gross_kWh_L']))*4/q for q in (F(1),F(4,5),F(1,2))]==[F(str(x)) for x in w['awg_accepted_cost_floor'][:3]]
assert w['awg_accepted_cost_floor'][3] is None and w['actual_equal_service_cost'] is None and w['actual_crop_acceptance'] is None and w['actual_kc_water_acceptance'] is None
for r in w['kc_paired_BOD']:
    if r['inlet'] is None: assert r['expect']['bod_pct'] is None
    else: assert round(100*(r['inlet']-r['outlet'])/r['inlet'],2)==r['expect']['bod_pct']
    assert r['expect']['accepted_use'] is None and r['expect']['peace'] is None
assert not d['text']['overlap'] and not d['text']['independent_edition'] and not d['text']['empirical_causality']
s=d['dataset']; assert s['prior']+s['v2']+s['v3']==s['total']==36 and not s['complete_export']
print('R42: 16 exact source pins, 11 repositories, 4 unmerged review branches; conditional cross-project controls verified.')
