import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r263.json').read_text());a=json.loads((p/'core_research_round_r263.json').read_text());b=json.loads((p/'special_research_round_r263.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==z['scan_mismatch']==0 and z['resolved']==51 and z['retained']==229 and z['total_exact']==280;old=json.loads((p/'cross_project_integration_r262.json').read_text())['independent_checks']['rows'];pending=[q for q in old if not q['globally_minimal']];assert len(pending)==51;groups=[(F(t['b']),F(t['H'])*F(t['c']),F(t['p']),t['count']) for t in json.loads((p/'cross_project_integration_r260.json').read_text())['independent_checks']['group_parameters']];scan=[]
for N in range(1001,1081):
    cov=0;mean=F(0);worst=F(0)
    for b,hc,p0,count in groups:
        d=p0.denominator;r=N*p0.numerator%d;gap=min(hc*r/(d*N),b*(d-r)/(d*N));cov+=count*(gap==0);mean+=count*gap;worst=max(worst,gap)
    scan.append((N,cov,mean/8820,worst))
assert scan==[(t['N'],t['coverage'],F(t['mean']),F(t['worst'])) for t in z['summary']['scan']]
for t,q in zip(z['rows'],pending):
    assert [t[k] for k in ('coverage_floor','worst_ceiling','mean_ceiling')]==[q[k] for k in ('coverage_floor','worst_ceiling','mean_ceiling')];assert t['prior_lower']==q['lower_bound']=='1001' and t['prior_upper']==q['certified_N'];ok=lambda v:v[1]>=t['coverage_floor'] and v[2]<=F(t['mean_ceiling']) and v[3]<=F(t['worst_ceiling']);a=next(v for v in scan if ok(v));assert a==(1080,t['actual_coverage'],F(t['actual_mean']),F(t['actual_worst'])) and t['minimum_N']==1080 and t['earlier_failures']==79
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4896,64,4832,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1557,1559,4680);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:assert len(sys.argv)==2 and json.loads(Path(sys.argv[1]).read_text())['exact_bracket_resolution']['rows']==z['rows']
print('R263 80 exact scan rows,51 bracket resolutions at N1080, all280 exact minima')
