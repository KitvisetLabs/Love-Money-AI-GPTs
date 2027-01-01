import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r248.json').read_text());a=json.loads((p/'core_research_round_r248.json').read_text());b=json.loads((p/'special_research_round_r248.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r247.json').read_text());c0=json.loads((p/'cross_project_integration_r246.json').read_text());c=[(F(a),F(b),x,y) for a,b,x,y in c0['independent_checks']['candidates']];s0=json.loads((p/'cross_project_integration_r245.json').read_text());d={tuple(q[:6]):q[6:] for q in s0['independent_checks']['summary']};z=l['independent_checks'];rows=[];checks=0
for q in old['independent_checks']['envelopes']:
    label,k,dl,du,mode=(q[x] for x in ('floor_label','total_move_cap','down_cap','up_cap','mode'));j=('net_possible','gross_possible','net_robust','gross_robust').index(mode);e=[(a,b,x,y) for a,b,x,y in c if d[x,y,k,dl,du,label][4+j]];previous=None
    for lo,hi in ((F(1,4),F(4)),(F(1,2),F(2)),(F(3,4),F(5,4))):
        knots=sorted({lo,hi}|{F(t) for t in q['breakpoints'] if lo<F(t)<hi});probes=sorted(set(knots)|{(a+b)/2 for a,b in zip(knots,knots[1:])});opt={u:min(u*a+b for a,b,_,_ in e) for u in probes};vals=[]
        for a,b,x,y in e:
            A=lo*a+b-opt[lo];B=hi*a+b-opt[hi];worst=max(A,B);assert max(u*a+b-opt[u] for u in probes)==worst;checks+=1;vals.append((worst,-x-y,a,b,x,y,A,B))
        v,_,a,b,x,y,A,B=min(vals);assert previous is None or v<=previous;previous=v
        rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,ratio_band=list(map(str,(lo,hi))),regret=str(v),chosen=[str(a),str(b),x,y],endpoint_regrets=list(map(str,(A,B))),tie_count=sum(t[0]==v for t in vals),eligible_count=len(e),probe_count=len(probes)))
assert rows==z['regret_rows'] and (len(rows),checks,sum(F(q['regret'])>0 for q in rows),sum(q['tie_count']>1 for q in rows))==(2940,10488,673,221)
assert z['regret_exact'] and z['scm_frozen_margins_exact']
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1467,1469,4410)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3936,64,3872,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(q['unmerged'] for q in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None
assert l['prior_ci']['success']
print('R248 exact 2940 ratio regret profiles,10488 endpoint maximum checks,673 positive,221 ties')
