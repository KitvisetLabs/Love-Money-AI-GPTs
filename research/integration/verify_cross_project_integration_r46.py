import json,re,math
from pathlib import Path
from decimal import Decimal,ROUND_HALF_UP
d=json.loads(Path(__file__).with_name('cross_project_integration_r46.json').read_text(encoding='utf-8'))
p=d['pins'];assert len(p)==21 and len({x['repo'] for x in p})==11 and d['research_owner']=='Kanutsanan Pongpanna'
assert all(re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in p)
assert len(d['review'])==4 and all(not r['merge'] and any(x['repo']==r['repo'] and x['sha']==r['head'] for x in p) for r in d['review'])
assert all(y['conclusion']=='success' for x in p[:18] for y in x['ci'])
n=d['navigation'];assert (n['packets'],n['records'],n['paths'],n['actual_ci_tests'],n['fail'])==(359,361,1086,1063,0)
w=d['water'];f=w['fog'];assert f['weeks']*7==49 and math.isclose(f['derived']['conditional_calendar_L_m2_day'],12/49) and f['actual_collected'] is None
c=w['condensation'];assert math.isclose(c['section_6_1_yearly_L_kg']*c['reported_condensation_efficiency'],540) and c['actual_yearly_liquid'] is None
h=w['hybrid'];assert math.isclose(h['derived']['hybrid_energy_kWh_day'],10.56*4.53) and h['derived']['hybrid_energy_kWh_day']<h['derived']['baseline_energy_kWh_day'] and h['hybrid_SEC_kWh_kg']>h['baseline_SEC_kWh_kg']
q=w['quality'];assert math.isclose(q['derived']['synthetic_energy_Wh_m2_24h']/q['derived']['synthetic_energy_Wh_m2_30min'],48) and q['actual_quality_table'] is None
k=w['cost'];assert math.isclose(k['derived']['conditional_fixed_cost_multiplier'],49/6) and k['actual_LCOW'] is None and all(x['accepted'] is None for x in w.values())
u=d['packed'];assert all(x['packed_reference_bytes']==4104<x['json_reference_bytes'] and x['packed_median_ns']<x['json_median_ns'] and x['same_selected_output'] and x['malformed_even_with_matching_digest_denied'] for x in u['rows']) and u['overflow_denied'] and u['parser_retains_full_reference'] and u['qpu_runs']==0
t=d['thai'];assert t['totals']==dict(true_positive=5,false_positive=5,false_negative=0) and len(t['rows'])==6 and not t['threshold_changed'] and all(not x['answer_authorized'] for x in t['rows'])
g=d['qgr'];assert min(x['W'] for x in g['points'])==-108<g['cornerMinimum']==-88 and next(x for x in g['points'] if x['p']==3)['derivative']==0
assert d['cp']['halfBahtWitness'] and d['cp']['results'][0]['witness']['denominator']=='315650931466689'
assert d['aisu']['actual'] is None and [x['expect']['reads'] for x in d['aisu']['cases']]==[1,0,0,0] and all(not x['expect']['authority'] for x in d['aisu']['cases'])
assert d['kc']['actual'] is None and all(sum(x['glare'])==1488 and round(100*x['glare'][0]/1488,2)==65.32 and x['expect']['causal_peace'] is None for x in d['kc']['cases'])
g=d['pg'];assert not [i for i in range(g['n']+1) if (Decimal(100*i)/Decimal(g['n'])).quantize(Decimal('.1'),rounding=ROUND_HALF_UP)==Decimal('46.1')] and g['actual_counts'] is None
r=d['registry'];assert r['snapshot_equal'] and r['actual']['observed']==dict(models=50,full=38,abbreviated=12,code=12,code_license_unknown=2) and len(r['actual']['negative_controls'])==9 and not r['actual']['authorization'] and r['actual']['weights_downloaded']==0 and len(r['new_rows'])==4 and all(x['admission']=='research-reference-only' for x in r['new_rows'])
assert d['dataset']['published']==47 and not d['dataset']['complete_export'] and not d['dataset']['raw_public']
print('R46: 21 exact pins, 11 repos, four open review branches, scoped counterexamples and model metadata verified.')
