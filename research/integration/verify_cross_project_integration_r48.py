import json,re,math
from pathlib import Path
d=json.loads(Path(__file__).with_name('cross_project_integration_r48.json').read_text(encoding='utf-8'))
p=d['pins'];assert len(p)==22 and len({x['repo'] for x in p})==11 and d['research_owner']=='Kanutsanan Pongpanna'
assert all(re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in p)
assert all(y['conclusion']=='success' for x in p[:21] for y in x['ci'])
assert len(d['review'])==4 and all(not r['merge'] and any(x['repo']==r['repo'] and x['sha']==r['head'] for x in p) for r in d['review'])
n=d['navigation'];assert (n['packets'],n['records'],n['paths'],n['actual_ci_tests'],n['fail'])==(369,371,1116,1093,0)
w=d['water'];f=w['fog'];assert math.isclose(f['reported_g_cm2_h']*10,126.4) and f['actual_net_atmospheric_water'] is None
g=w['power'];assert g['lower_SEC_kWh_kg']>g['higher_SEC_kWh_kg'] and g['derived']['lower_conditional_power_W']<g['derived']['higher_conditional_power_W'] and g['actual_matched_meter_W'] is None
r=w['reciprocal'];assert math.isclose(r['reported_morning_SEC']*r['reported_morning_L_kWh'],2.01) and r['actual_raw_paired_trial'] is None
q=w['quality'];assert len(q['reported_EU_exceedances'])==11 and q['physicochemical_parameters']==73 and not q['microbial_assessed']
c=w['cost'];assert math.isclose(c['derived']['discount_pct'],68.05) and math.isclose(c['derived']['conditional_same_cash_AWG_accepted_NGN_L'][1],2*c['derived']['gross_AWG_NGN_L']) and all(x['accepted'] is None for x in w.values())
u=d['pareto'];assert len(u['rows'])==8 and u['paired_repeats']==3 and all(x['same_output'] and x['max_traced_peak']['streamed']<x['max_traced_peak']['retained'] and x['median_ns']['streamed']>x['median_ns']['retained'] and x['physical_memory_peak'] is None for x in u['rows']) and u['trace_overhead_in_latency'] and u['qpu_runs']==0
t=d['binding'];assert len(t['rows'])==8 and sum(x['synthetic_value'] is not None for x in t['rows'])==2 and t['fixture_keys_public'] and not t['protected_key_or_currentness'] and all(not x['real_answer_authorized'] for x in t['rows'])
g=d['qgr'];x=g['x'];assert sum(x)==g['p']==15 and sum(a*a for a in x)==g['q']==75 and sum(a**3 for a in x)==g['r']==435 and g['dWdp']==0 and g['d2Wdp2']>0
c=d['cp']['results'];assert [x['epsilon'] for x in c]==[.3,.35,.4,.45] and all(x['witness'] is None for x in c[:2]) and all(x['witness'] is not None for x in c[2:])
a=d['aisu'];assert a['actual'] is None and [x['expect']['observed'] for x in a['cases']]==[True,False,False,False] and all(not x['expect']['authority'] for x in a['cases'])
k=d['kc'];assert k['actual'] is None and all(round((x['eui_base']-x['eui_new'])*x['area'],2)==x['expect']['annual_room_kwh'] and round((x['cooling_baseline']-x['cooling_new'])*12/((x['eui_base']-x['eui_new'])*x['area']),2)==x['expect']['conditional_ratio'] and x['expect']['peace'] is None for x in k['cases'])
g=d['pg'];assert math.isclose((g['planned_area']-g['installed_area'])*g['unit_estimate'],91938) and g['actual_savings'] is None and g['paid_purchase'] is None
m=d['money'];assert [x['total']['deposits'] for x in m['actual']]==[180,280,280,240] and [x['total']['reserves'] for x in m['actual']]==[250]*4 and all(x['rejected'] for x in m['negative']) and m['boundary']['actual_inequality_change'] is None and m['interest']['net_saver_interest_delta']==10==-m['interest']['net_borrower_interest_delta']
r=d['registry'];assert r['snapshot_equal'] and r['actual']['observed']==dict(models=55,full=53,abbreviated=2,code=12,code_license_unknown=2) and len(r['resolved'])==10 and len(r['held'])==2 and len(r['actual']['negative_controls'])==9 and not r['actual']['authorization']
assert all(x['revision'].startswith(x['old']) for x in r['resolved']) and d['dataset']['published']==50 and not d['dataset']['complete_export'] and not d['dataset']['raw_public']
print('R48: 22 exact pins across 11 projects; bounded monetary, power, Pareto and exact revision controls.')
