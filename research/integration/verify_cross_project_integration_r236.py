import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
l=json.loads((p/'cross_project_integration_r236.json').read_text());a=json.loads((p/'core_research_round_r236.json').read_text());b=json.loads((p/'special_research_round_r236.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];r=z['case_radii'];old=json.loads((p/'cross_project_integration_r235.json').read_text())['independent_checks'];assert r==old['case_radii']
L={F(x['radii'][0]) for x in r}|{F(0)};U={F(x['radii'][1]) for x in r}|{F(0)};total_checks=ties_count=0
for q in z['floor_profiles']:
    groups={}
    for x in r:
        k=('wide' if abs(F(x['weight_endpoints'][0])-F(x['weight_endpoints'][1]))==F(3,5) else 'narrow') if q['partition']=='width' else str(tuple(x['pair']))
        groups.setdefault(k,set()).add(x['i'])
    fs={k:F(v) for k,v in q['floors'].items()};assert {k:(len(groups[k])*v.numerator+v.denominator-1)//v.denominator for k,v in fs.items()}==q['required_counts']
    cl,cu=q['unit_costs'];grid=[]
    for a in L:
        for b in U:
            ids=[x['i'] for x in r if F(x['radii'][0])<=a and F(x['radii'][1])<=b];counts={k:len(set(ids)&v) for k,v in groups.items()};rates={k:F(n,len(groups[k])) for k,n in counts.items()}
            if all(rates[k]>=v for k,v in fs.items()):grid.append((cl*a+cu*b,-len(ids),-min(rates.values()),a,b,ids,counts,rates))
    c=min(t[0] for t in grid);ties=[t for t in grid if t[0]==c];win=min(ties,key=lambda t:t[:5]);assert (c,list(win[3:5]),win[5],win[6],win[7])==(F(q['minimum_budget']),list(map(F,q['radii'])),q['covered_indices'],q['counts'],{k:F(v) for k,v in q['rates'].items()})
    assert len(ties)==q['minimum_cost_ties'] and sum(t[1]==win[1] for t in ties)==q['secondary_total_ties'] and q['verified'];ties_count+=len(ties)>1
    n=0
    if q['floor_label'].startswith('uniform'):
        for t in old['policy_profiles']:
            if t['partition']==q['partition'] and t['unit_costs']==q['unit_costs']:
                assert (F(t['budget'])>=c)==(F(t['maximin_first']['minimum_rate'])>=next(iter(fs.values())));n+=1
    assert n==q['prior_budget_checks'];total_checks+=n
assert len(z['floor_profiles'])==70 and (total_checks,ties_count)==(500,3) and z['floor_mismatch']==0 and z['prior_asymmetry_exact'] and z['scm_frozen_margins_exact']
assert z['fiscal_scope_n']==[5,6] and z['pg_overlap']==[139,169] and z['pg_actual'] is None
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1395,1397,4194)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3168,64,3104,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(x['unmerged'] for x in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_new']==sum(x['strict'] for x in n['KC']['independent_checks'])==1 and n['LMH']['adverse_holds']==11
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
print('R236 70 exact inverse floor profiles and 500 prior checks; distinct lanes')
