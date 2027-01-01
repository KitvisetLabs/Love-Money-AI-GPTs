import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r261.json').read_text());a=json.loads((p/'core_research_round_r261.json').read_text());b=json.loads((p/'special_research_round_r261.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and z['queries']==280 and z['feasible']==117 and z['held']==163 and z['max_min_N']==945;old=json.loads((p/'cross_project_integration_r260.json').read_text())['independent_checks'];groups=[(F(t['b']),F(t['H'])*F(t['c']),F(t['p']),t['count']) for t in old['group_parameters']];rows=[]
for N in range(1,1001):
    total=F(0);coverage=0;worst=F(0)
    for b,hc,p0,count in groups:
        den=p0.denominator;r=N*p0.numerator%den;gap=min(hc*r/(den*N),b*(den-r)/(den*N));total+=gap*count;coverage+=count*(gap==0);worst=max(worst,gap)
    rows.append([N,coverage,total/8820,worst])
front=[rows[t[0]-1] for t in old['frontier']];assert len(front)==92
for t in z['rows']:
    ok=lambda q:q[1]>=t['coverage_floor'] and q[2]<=F(t['mean_ceiling']) and q[3]<=F(t['worst_ceiling']);a=[q for q in rows if ok(q)];b=[q for q in front if ok(q)];assert len(a)==t['feasible_count'] and len(b)==t['frontier_feasible_count'];assert (a[0][0] if a else None)==t['minimum_N']==(b[0][0] if b else None);assert (a[0][1:] if a else None)==([t['achieved'][0],F(t['achieved'][1]),F(t['achieved'][2])] if t['achieved'] else None)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4768,64,4704,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1545,1547,4644);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:assert len(sys.argv)==2 and json.loads(Path(sys.argv[1]).read_text())['epsilon_constrained_denominator']['rows']==z['rows']
print('R261 exact 280 epsilon constrained minima across full finite grid and Pareto')
