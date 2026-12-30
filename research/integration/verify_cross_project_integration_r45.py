import json,re,math
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name('cross_project_integration_r45.json').read_text(encoding='utf-8'))
p=d['pins'];assert len(p)==19 and len({x['repo'] for x in p})==11 and d['research_owner']=='Kanutsanan Pongpanna'
assert all(re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) and all(y['conclusion']=='success' for y in x['ci']) for x in p)
assert len(d['review'])==4 and all(not r['merge'] and any(x['repo']==r['repo'] and x['sha']==r['head'] for x in p) for r in d['review'])
n=d['navigation']; assert (n['packets'],n['records'],n['paths'],n['actual_ci_tests'],n['pass'],n['fail'])==(354,356,1071,1048,1048,0)
w=d['water'];s=w['season']; assert s['season_fog_L_m2_d']['winter'] is None and s['actual_calendar_annual'] is None
a=sum(v for v in s['season_fog_L_m2_d'].values() if v is not None)
assert math.isclose(a/3,s['derived']['equal_three_season_avg']) and math.isclose(a/4,2.125) and math.isclose((a+7)/4,3.875)
# Source uses published available-period 2.9 times ideal 3/4 coverage, not the equal-season arithmetic mean.
assert math.isclose(3*s['published_annual_label']/4,s['derived']['synthetic_equal_season_annual_if_zero']) and math.isclose((3*s['published_annual_label']+7)/4,s['derived']['synthetic_equal_season_annual_if_seven'])
r=w['recovery'];assert math.isclose(r['recovered_liquid_ml']/r['captured_moisture_g'],r['derived']['conditional_recovery']) and r['captured_moisture_g']-r['recovered_liquid_ml']==15.5
c=w['cycle']; assert c['elapsed_h']==23 and math.isclose(c['initial_release_g_g']/c['published_accumulated_g_g'],c['derived']['initial_fraction_of_total']) and c['actual_net_drained_liquid'] is None
q=w['quality']; assert q['fog_samples']+q['rain_samples']==15 and q['installation_period']!=q['quality_sampling_period']
k=w['cost']; assert k['synthetic_paid_capex_USD']/k['synthetic_daily_L']==30 and math.isclose(k['derived']['synthetic_capital_only_USD_per_accepted_L'][1],2*k['derived']['synthetic_capital_only_USD_per_accepted_L'][0]) and all(x['accepted'] is None for x in (s,r,c,q)) and k['actual_LCOW'] is None
u=d['route']; assert u['trials']==5 and u['cache_uncontrolled'] and u['qpu_runs']==0 and not u['full_inverse_certified'] and [x['certified'] for x in u['rows']]==[1,16,4,16] and all(x['selected_median_ns']<x['full_median_ns'] and x['matched_output'] and x['reference_tamper_denied'] and x['wire_tamper_denied'] for x in u['rows'])
t=d['thai']; assert sum(x['top2_relevant'] for x in t['rows'] if x['method']=='char-bigram')==4 and sum(x['top2_relevant'] for x in t['rows'] if x['method']=='whitespace')==0 and t['unknown_positive_false_matches']==3 and not t['threshold_heldout'] and not t['answer_permission']
assert sum(x['samples'] for x in d['qgr']['rows'])==750 and all(int(x['derivativeLo'])>0 and int(x['lo'])<=int(x['hi']) for x in d['qgr']['rows'])
assert d['cp']['tested']==60 and d['cp']['feasible']==0
assert d['aisu']['actual'] is None and [x['expect']['eligible'] for x in d['aisu']['cases']]==[True,False,False,False] and all(not x['expect']['authority'] and not x['expect']['followups'] for x in d['aisu']['cases'])
assert d['kc']['actual'] is None and all(x['expect']['peace'] is None and x['expect']['actual_savings'] is None and round(100*x['delayed']/x['initial'],2)==x['expect']['delayed_pct'] for x in d['kc']['cases'])
g=d['pg']; assert math.isclose(g['cash']-g['cost'],2677.44) and math.isclose(g['harvest']*g['frequency'],20239.8132) and g['actual_sale'] is None and g['period_matched'] is None
a=d['retrieval']; assert a['docs']==8 and len(a['actual'])==12 and sum(x['gate']=='scope_only' for x in a['actual'])==8 and all(not x['authority'] for x in a['actual'])
assert d['dataset']['published']==47 and not d['dataset']['complete_export'] and not d['dataset']['raw_public'] and d['registry']['entries']==46 and d['registry']['actual_model_inference']==0
print('R45: 19 exact pins, 11 repositories, four review branches; matched scope and held unknowns verified.')
