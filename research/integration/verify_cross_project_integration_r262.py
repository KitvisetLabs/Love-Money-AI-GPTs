import json,sys,math
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r262.json').read_text());a=json.loads((p/'core_research_round_r262.json').read_text());b=json.loads((p/'special_research_round_r262.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and z['queries']==280 and z['exact_minima']==229 and z['brackets']==51;prior=json.loads((p/'cross_project_integration_r261.json').read_text())['independent_checks']['rows'];front=json.loads((p/'cross_project_integration_r259.json').read_text())['independent_checks']['stats'][-1]['frontier'];groups=[(F(t['b']),F(t['H'])*F(t['c']),F(t['p']),t['count']) for t in json.loads((p/'cross_project_integration_r260.json').read_text())['independent_checks']['group_parameters']];LCM=math.lcm(*(q[2].denominator for q in groups));assert LCM==285610222471654080
for t,r in zip(z['rows'],prior):
    assert [t[k] for k in ('coverage_floor','worst_ceiling','mean_ceiling')]==[r[k] for k in ('coverage_floor','worst_ceiling','mean_ceiling')];f=t['coverage_floor'];w=F(t['worst_ceiling']);m=F(t['mean_ceiling']);N=int(t['certified_N']);lo=int(t['lower_bound']);base=int(t['base_multiple']);assert N>=lo
    if r['minimum_N'] is not None:assert N==lo==r['minimum_N']==base
    elif w==0 or m==0:assert N==lo==base==LCM
    else:
        candidates=[];minbase=int(next(q['n'] for q in front if q['count']>=f));assert lo==max(1001,minbase)
        for q in front:
            if q['count']<f:continue
            B=int(q['n']);miss=[(b,hc,count) for b,hc,p0,count in groups if B%p0.denominator];W=max((max(b,hc)/2 for b,hc,count in miss),default=F(0));M=sum((max(b,hc)/2*count for b,hc,count in miss),F(0))/8820;threshold=max(lo,math.ceil(max(W/w,M/m)));candidates.append(((threshold+B-1)//B*B,B))
        assert (N,base)==min(candidates)
    cov=0;mean=F(0);worst=F(0)
    for b,hc,p0,count in groups:
        d=p0.denominator;r0=N*p0.numerator%d;gap=min(hc*r0/(d*N),b*(d-r0)/(d*N));cov+=count*(gap==0);mean+=count*gap;worst=max(worst,gap)
    mean/=8820;assert (cov,mean,worst)==(t['actual_coverage'],F(t['actual_mean']),F(t['actual_worst']));assert cov>=f and mean<=m and worst<=w and t['globally_minimal']==(N==lo)
assert sum(t['globally_minimal'] for t in z['rows'])==229;sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4832,64,4768,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1551,1553,4662,4640);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:assert len(sys.argv)==2 and json.loads(Path(sys.argv[1]).read_text())['certified_extended_epsilon_feasibility']['rows']==z['rows']
print('R262 280 exact witnesses,229 exact minima,51 brackets independently reproduced')
