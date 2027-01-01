import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r267.json').read_text());a=json.loads((p/'core_research_round_r267.json').read_text());b=json.loads((p/'special_research_round_r267.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and len(z['regions'])==17 and len(z['comparisons'])==245
front=json.loads((p/'cross_project_integration_r259.json').read_text())['independent_checks']['stats'][-1]['frontier'];groups=[(F(t['b']),F(t['H'])*F(t['c']),F(t['p']),t['count']) for t in json.loads((p/'cross_project_integration_r260.json').read_text())['independent_checks']['group_parameters']];assert len(front)==17
for i,(t,q) in enumerate(zip(z['regions'],front)):
    N=int(q['n']);cov=0;mean=F(0);worst=F(0)
    for b,hc,p0,count in groups:
        d=p0.denominator;r=N*p0.numerator%d;gap=min(hc*r/(d*N),b*(d-r)/(d*N));cov+=count*(gap==0);mean+=count*gap;worst=max(worst,gap)
    mean/=8820;assert (t['coverage_floor_min'],t['coverage_floor_max'],t['minimum_N'],t['coverage_count'])==(0 if i==0 else front[i-1]['count']+1,q['count'],q['n'],cov);assert (F(t['minimum_mean_ceiling']),F(t['minimum_worst_ceiling']))==(mean,worst);assert (t['strict_mean_tightening_fails'],t['strict_worst_tightening_fails'])==(mean>0,worst>0)
old=json.loads((p/'cross_project_integration_r265.json').read_text())['independent_checks']['rows'];resolved=json.loads((p/'cross_project_integration_r266.json').read_text())['independent_checks']['rows'];keys=('coverage_floor','worst_ceiling','mean_ceiling');lookup=lambda q:tuple(q[k] for k in keys);fix={lookup(q):q for q in resolved};solved=[q if q['minimum_N'] is not None else fix[lookup(q)] for q in old if q['status']!='impossible_coverage'];assert len(solved)==245
for t,q in zip(z['comparisons'],solved):
    N=next(r['n'] for r in front if r['count']>=q['coverage_floor']);assert lookup(t)==lookup(q) and t['coverage_only_N']==N and t['joint_N']==q['minimum_N'];assert int(t['extra_N'])==int(t['joint_N'])-int(N)>=0 and t['coverage_endpoint_sufficient']==(N==q['minimum_N'])
assert sum(t['coverage_endpoint_sufficient'] for t in z['comparisons'])==z['coverage_endpoint_sufficient']==50 and z['extra_N_required']==195 and z['prior_impossible']==35
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5152,64,5088,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1581,1583,4752);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_coverage_threshold_regions'];assert raw['regions']==z['regions'] and raw['comparisons']==z['comparisons']
print('R267 17 exact coverage intervals, 245 comparisons:50 coverage suffice,195 extra N,35 impossible floor')
