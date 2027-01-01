import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r269.json').read_text());a=json.loads((p/'core_research_round_r269.json').read_text());b=json.loads((p/'special_research_round_r269.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r268.json').read_text())['independent_checks'];hist=old['ratio_histogram'];assert len(hist)==34;cum=0;regions=[]
for cap,count in hist:
    lower=cum;cum+=count;regions.append(dict(target_min=lower+1,target_max=cum,minimum_ratio_cap=cap,admitted_at_cap=cum,admitted_strictly_below=lower))
assert cum==245 and regions==z['regions'];rows=[]
for target in range(1,281):
    t=next((r for r in regions if r['target_min']<=target<=r['target_max']),None)
    if t is None: rows.append(dict(target=target,minimum_ratio_cap=None,admitted_at_cap=None,admitted_strictly_below=None,status='impossible_count'))
    else: rows.append(dict(target=target,minimum_ratio_cap=t['minimum_ratio_cap'],admitted_at_cap=t['admitted_at_cap'],admitted_strictly_below=t['admitted_strictly_below'],status='exact'))
assert rows==z['rows'] and z['exact_count']==245 and z['impossible_count']==35;assert len(rows)==280
ratios=[F(t['joint_over_coverage']) for t in old['rows']]
for t in rows[:245]:
    cap=F(t['minimum_ratio_cap']);assert sum(v<=cap for v in ratios)==t['admitted_at_cap'] and sum(v<cap for v in ratios)==t['admitted_strictly_below']<t['target']<=t['admitted_at_cap']
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5280,64,5216,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1593,1595,4788);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_inverse_ratio_cap_minima'];assert all(raw[k]==z[k] for k in raw)
print('R269 exact inverse cap targets:245 exact35 impossible,34 regions')
