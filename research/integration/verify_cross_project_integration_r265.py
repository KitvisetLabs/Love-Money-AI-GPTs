import json,sys,math
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r265.json').read_text());a=json.loads((p/'core_research_round_r265.json').read_text());b=json.loads((p/'special_research_round_r265.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and len(z['rows'])==280 and z['scan_cap']==2160;old=json.loads((p/'cross_project_integration_r264.json').read_text())['independent_checks']['rows'];front=json.loads((p/'cross_project_integration_r259.json').read_text())['independent_checks']['stats'][-1]['frontier'];groups=[(F(t['b']),F(t['H'])*F(t['c']),F(t['p']),t['count']) for t in json.loads((p/'cross_project_integration_r260.json').read_text())['independent_checks']['group_parameters']];LCM=math.lcm(*(q[2].denominator for q in groups));rows=[]
for N in range(1,2161):
    cov=0;mean=F(0);worst=F(0)
    for b,hc,p0,count in groups:
        d=p0.denominator;r=N*p0.numerator%d;gap=min(hc*r/(d*N),b*(d-r)/(d*N));cov+=count*(gap==0);mean+=count*gap;worst=max(worst,gap)
    rows.append((N,cov,mean/8820,worst))
counts={}
for q,t in zip(z['rows'],old):
    f=t['coverage_floor']+1;w=F(t['worst_ceiling'])/2;m=F(t['mean_ceiling'])/2;assert (q['coverage_floor'],F(q['worst_ceiling']),F(q['mean_ceiling']),q['prior_N'])==(f,w,m,t['minimum_N']);status=q['status'];counts[status]=counts.get(status,0)+1;ok=lambda r:r[1]>=f and r[2]<=m and r[3]<=w
    if f>8820:assert status=='impossible_coverage' and q['minimum_N'] is None and q['lower_bound'] is None and q['upper_bound'] is None;continue
    if t['same_exact_minimum']['joint']:assert status=='retained' and q['minimum_N']==q['lower_bound']==q['upper_bound']==t['minimum_N'];continue
    result=next((r for r in rows if ok(r)),None)
    if result:assert status=='exact_bounded_scan' and q['minimum_N']==q['lower_bound']==q['upper_bound']==str(result[0]) and (q['actual_coverage'],F(q['actual_mean']),F(q['actual_worst']))==result[1:]
    else:
        lo=max(2161,int(next(z['n'] for z in front if z['count']>=f)));assert status=='held_exact_minimum' and q['minimum_N'] is None and int(q['lower_bound'])==lo and int(q['upper_bound'])==LCM
assert counts==z['counts']=={'retained':107,'exact_bounded_scan':114,'held_exact_minimum':24,'impossible_coverage':35};sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5024,64,4960,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1569,1571,4716);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:assert len(sys.argv)==2 and json.loads(Path(sys.argv[1]).read_text())['tightened_joint_minima']['rows']==z['rows']
print('R265 exact tightened constraints 221 exact,24 held,35 impossible coverage only')
