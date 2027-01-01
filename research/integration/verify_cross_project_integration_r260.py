import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r260.json').read_text());a=json.loads((p/'core_research_round_r260.json').read_text());b=json.loads((p/'special_research_round_r260.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0;z=l['independent_checks'];assert z['exact'] and z['mismatch']==0 and z['rows']==1000 and z['groups']==33 and z['checks']==66000 and z['pareto']==92;g=z['group_parameters'];assert len(g)==33 and sum(t['count'] for t in g)==8820;groups=[(F(t['b']),F(t['H'])*F(t['c']),F(t['p']),t['count']) for t in g];rows=[];front=[]
for N in range(1,1001):
    total=F(0);coverage=0;worst=F(0)
    for b,hc,p0,count in groups:
        d=p0.denominator;r=N*p0.numerator%d;gap=min(hc*r/(d*N),b*(d-r)/(d*N));total+=gap*count;coverage+=count*(gap==0);worst=max(worst,gap)
    row=[N,coverage,total/8820,worst];rows.append(row)
    if not any(q[1]>=coverage and q[2]<=row[2] and q[3]<=worst for q in front):front.append(row)
coerce=lambda q:[q[0],q[1],F(q[2]),F(q[3])];assert front==[coerce(q) for q in z['frontier']];assert len(front)==92
for t in z['caps']:
    subset=rows[:t['cap']];assert max(subset,key=lambda q:q[1])==coerce(t['max_coverage']) and min(subset,key=lambda q:q[2])==coerce(t['min_mean_gap']) and min(subset,key=lambda q:q[3])==coerce(t['min_worst_gap'])
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(4704,64,4640,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert len(l['scm']['band_partitions'])==1 and len(z['prior_band_pins'])==3;assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1539,1541,4626);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    assert len(sys.argv)==2;raw=json.loads(Path(sys.argv[1]).read_text())['modular_residue_coverage_gap'];assert rows==[coerce(q) for q in raw['rows']] and front==[coerce(q) for q in raw['resource_aware_pareto']]
print('R260 exact recomputation of 1000 N rows and 92 resource-aware Pareto points')
