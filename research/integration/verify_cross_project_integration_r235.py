import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r235.json').read_text());a=json.loads((p/'core_research_round_r235.json').read_text());b=json.loads((p/'special_research_round_r235.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];r=z['case_radii'];old=json.loads((p/'cross_project_integration_r234.json').read_text())['independent_checks']['shared_case_radii']
assert len(r)==len(old)==96 and all(q['radii']==v['radii'] for q,v in zip(r,old))
L={F(x['radii'][0]) for x in r}|{F(0)};U={F(x['radii'][1]) for x in r}|{F(0)}
wins=trade=changed=0
for q in z['policy_profiles']:
    groups={}
    for x in r:
        k=('wide' if abs(F(x['weight_endpoints'][0])-F(x['weight_endpoints'][1]))==F(3,5) else 'narrow') if q['partition']=='width' else str(tuple(x['pair']))
        groups.setdefault(k,set()).add(x['i'])
    assert {k:len(v) for k,v in groups.items()}==q['cohort_sizes']
    cl,cu=q['unit_costs'];grid=[]
    for a in L:
        for b in U:
            c=cl*a+cu*b
            if c>F(q['budget']):continue
            ids=[x['i'] for x in r if F(x['radii'][0])<=a and F(x['radii'][1])<=b];counts={k:len(set(ids)&v) for k,v in groups.items()};rates={k:F(n,len(groups[k])) for k,n in counts.items()}
            grid.append((len(ids),min(rates.values()),c,a,b,ids,counts,rates))
    t=min(grid,key=lambda x:(-x[0],x[2],x[3],x[4]));m=min(grid,key=lambda x:(-x[1],-x[0],x[2],x[3],x[4]))
    for x,y in [(t,q['total_first']),(m,q['maximin_first'])]:
        assert (x[0],x[1],x[2],list(x[3:5]),x[5],x[6],x[7])==(y['total'],F(y['minimum_rate']),F(y['cost']),list(map(F,y['radii'])),y['covered_indices'],y['cohort_counts'],{k:F(v) for k,v in y['cohort_rates'].items()})
    assert q['strict_minimum_rate_gain']==(m[1]>t[1]) and q['total_count_tradeoff']==t[0]-m[0]
    assert q['total_objective_ties']==sum(x[0]==t[0] for x in grid) and q['maximin_objective_ties']==sum(x[1]==m[1] for x in grid) and q['maximin_secondary_ties']==sum(x[:2]==m[:2] for x in grid) and q['verified']
    wins+=m[1]>t[1];trade+=m[0]<t[0];changed+=m[5]!=t[5]
assert len(z['policy_profiles'])==100 and (wins,trade,changed)==(11,11,11) and z['policy_mismatch']==0 and z['prior_asymmetry_exact'] and z['scm_frozen_margins_exact']
assert z['root_scm_pool_comparison']==[{'budget':5,'independent':3,'equal':0},{'budget':10,'independent':5,'equal':2}]
assert z['fiscal_scope_n']==[5,6] and z['pg_overlap']==[66,96] and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1389,1391,4176)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3104,64,3040,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R235 exact 100 fair-policy comparisons and 11 tradeoffs; distinct lanes')
