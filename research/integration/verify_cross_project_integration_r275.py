import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r275.json').read_text());a=json.loads((p/'core_research_round_r275.json').read_text());b=json.loads((p/'special_research_round_r275.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r272.json').read_text())['independent_checks']['rows'];rows=[]
for i,t in enumerate(old):
    lo,hi=map(F,t['strict_both_weight_interval']);w=hi-lo;bound=1//w+1;assert bound*w>1;fails=[N for N in range(1,bound) if F(lo.numerator*N//lo.denominator+1,N)>=hi];last=max(fails);rows.append(dict(index=i,target_min=t['target_min'],target_max=t['target_max'],open_interval=t['strict_both_weight_interval'],width=str(w),analytic_tail_bound=bound,last_failure=last,eventual_threshold=last+1,all_failures=fails))
assert rows==z['rows'] and len(rows)==15;bound=max(t['analytic_tail_bound'] for t in rows);last=max(t['last_failure'] for t in rows);scan=[]
for N in range(1,bound+1):
    missing=[t['index'] for t in rows if N in t['all_failures']];scan.append(dict(N=N,coverage=15-len(missing),missing_indices=missing))
assert scan==z['scan'] and bound==z['analytic_tail_bound']==40 and last==z['last_failed_N']==39 and last+1==z['exact_eventual_common_threshold']==40
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5664,64,5600,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1629,1631,4896,4874);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_eventual_common_mixture_grid'];assert all(raw[k]==z[k] for k in raw)
print('R275 exact eventual threshold40 and last failure39 with finite exceptions')
