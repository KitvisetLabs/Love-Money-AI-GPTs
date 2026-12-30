import json,re,math
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name('cross_project_integration_r44.json').read_text(encoding='utf-8'))
p=d['pins'];assert len(p)==18 and len({x['repo'] for x in p})==11 and d['research_owner']=='Kanutsanan Pongpanna'
assert all(re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in p)
assert len(d['review'])==4 and all(not r['merge'] and any(x['repo']==r['repo'] and x['sha']==r['head'] for x in p) for r in d['review'])
s=d['signed']; assert all(r['signed_certified']==r['exact_pass'] and r['reference_elements_read']==1024 for r in s['rows'])
assert [r['signed_certified'] for r in s['rows'] if r['bits']==32]==[1,4] and not s['full_inverse_certified'] and s['qpu_runs']==0
z=s['zero_sum_control']; assert z['sum_a']==z['sum_b']==0 and F(z['value_a'])==-F(z['value_b'])!=0
assert sum(r['matches'] for r in d['qgr']['rows'])==243 and d['cp']['candidateCount']==0 and d['cp']['witness'] is None
b=d['budget'];assert len(b['rows'])==9 and sum(r['active_only_fits'] and not r['core_plus_extras_fits'] for r in b['rows'])==5 and not any(r['actual_device_eligible'] for r in b['rows'])
assert b['actual_runtime_memory'] is None and d['registry']['observed']['models']==37 and len(d['registry']['negative_controls'])==9
w=d['water'];c=w['cost'];i=c['i'];n=c['n'];crf=i*(1+i)**n/((1+i)**n-1);assert math.isclose(crf,c['derived']['crf'])
assert all(9.9<r['CPL']/p<10.1 for r,p in zip(c['derived']['cost_rows'],c['reported_CPL'])) and c['actual_paid_cost'] is None
f=w['field'];N=sum(x['n'] for x in f['blocks']);S=sum(x['sum'] for x in f['blocks']);SS=sum(x['sum2'] for x in f['blocks']);assert N==52!=f['stated_days'] and round(S/N,2)==f['reported_daily_L'] and round(math.sqrt((SS-S*S/N)/(N-1)),3)==f['reported_sd_L'] and f['actual_missing_day'] is None
q=w['quality'];assert q['fog_chloride_mg_L'] is None and q['spring_iron_mg_L']<q['iron_threshold_mg_L'] and q['source_iron_flag']=='fail' and q['accepted'] is None
pg=w['pg'];assert pg['late_pangola_g']>pg['early_pangola_g'] and F(pg['late_pangola_g'],pg['late_total_g'])<F(pg['early_pangola_g'],pg['early_total_g']) and pg['setaria_protein_pct']>pg['pangola_protein_pct'] and pg['setaria_early_g']<pg['early_pangola_g'] and pg['actual_sale'] is None
for r in w['kc']:
    assert round(100*r['wave3']/r['analysis_n'],2)==r['expect']['wave3_pct'] and r['expect']['causal_estimate'] is None and r['expect']['actual_energy'] is None
assert [r['expect']['eligible'] for r in d['aisu']]==[True,False,False,False] and all(r['expect']['followups']==0 and not r['expect']['authority'] for r in d['aisu'])
s=d['dataset'];assert sum(s['prior'])+s['added']==s['combined']==47 and not s['complete_export']
print('R44: 18 exact pins, 11 repos, 4 review branches; count/decimal/authority cross-project controls verified.')
