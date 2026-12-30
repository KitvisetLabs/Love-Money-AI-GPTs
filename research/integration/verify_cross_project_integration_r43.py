import json,re,math
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name('cross_project_integration_r43.json').read_text(encoding='utf-8'))
p=d['pins']; assert len(p)==18 and len({r['repo'] for r in p})==11 and d['research_owner']=='Kanutsanan Pongpanna'
assert all(re.fullmatch('[0-9a-f]{40}',r['sha']) and re.fullmatch('[0-9a-f]{40}',r['blob']) for r in p)
assert len(d['review'])==4 and all(not r['merge'] and any(x['repo']==r['repo'] and x['sha']==r['head'] for x in p) for r in d['review'])
for r in d['precision']['rows']:
    assert r['group_bound_max']<=r['global_bound_max'] and r['group_certified']<=r['actual_pass'] and r['actual_max']<=r['group_bound_max']
    assert r['group_certified']==(16 if r['bits']==56 else 0)
assert d['precision']['qpu_runs']==0 and not d['precision']['strict_inverse_gate_relaxed']
for r in d['qgr']['rows']:
    assert len({(x['lo'],x['hi']) for x in r['records']})==1
    assert r['certificate']==(int(r['records'][0]['lo'])>0)
assert d['cp']['vertices']==42 and all(r['lo']<=r['target']<=r['hi'] for r in d['cp']['bounds'].values())
s=d['synthetic_joint_failure']; points=[(x,1-x) for x in s['x_values']]; assert all(v in [p[i] for p in points] for i,v in enumerate(s['target'])) and sum(s['target'])!=1 and not s['joint_covered']
r=d['registry'];assert r['observed']['models']==35 and r['observed']['code_license_unknown']==2 and len(r['negative_controls'])==9 and r['native_devices']==0 and not r['authorization']
w=d['water'];c=w['cost'];f=c['derived']['equal_annual_fixed_cost_crossover_THB'];V=c['annual_base_L'];W=c['derived']['schedule_L'];tar=c['synthetic_tariff_THB_kWh'];assert math.isclose(f/V+tar*c['derived']['base_SEC'],f/W+tar*c['modeled_scheduled_SEC']) and c['actual_LCOW'] is None
q=w['quality'];assert math.isclose(q['derived']['logical_min'],6/23) and math.isclose(q['derived']['logical_max'],20/23) and q['accepted'] is None
assert math.isclose(w['pg_total_hay_cost_THB']/w['pg_total_hay_kg'],w['pg_generic_hay_cost_THB_kg']) and math.isclose(w['pg_daily_intake_kg']*w['pg_days']-w['pg_aggregate_intake_kg'],108.38)
for row in w['kc_daylight']:
    assert row['expect']['coarse_pp']==round(100/row['coarse'],3) and row['expect']['fine_pp']==round(100/row['fine'],3) and row['expect']['actual_glare'] is None and row['expect']['peace'] is None
s=d['dataset'];assert sum(s['prior'])+s['added']==s['combined']==42 and not s['complete_export']
print('R43: 18 exact pins, 11 projects, 4 review branches; dependence and denominator controls verified.')
