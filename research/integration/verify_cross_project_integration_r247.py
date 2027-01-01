import json,itertools
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r247.json').read_text());a=json.loads((p/'core_research_round_r247.json').read_text());b=json.loads((p/'special_research_round_r247.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue']
assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins'])
key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
old=json.loads((p/'cross_project_integration_r246.json').read_text());prev=json.loads((p/'cross_project_integration_r245.json').read_text());d={tuple(q[:6]):q[6:] for q in prev['independent_checks']['summary']};z=l['independent_checks'];candidate=[(F(a),F(b),c,d) for a,b,c,d in old['independent_checks']['candidates']];ref={}
for v in old['independent_checks']['threshold_rows']:ref.setdefault(tuple(v[2:6]),[]).append(v)
rows=[];checks=discrete=0
for (label,k,dl,du),refs in sorted(ref.items()):
    for j,mode in enumerate(('net_possible','gross_possible','net_robust','gross_robust')):
        e=[(a,b,c,f) for a,b,c,f in candidate if d[c,f,k,dl,du,label][4+j]];lo,hi=F(1,4),F(4);cuts={lo,hi}
        for a,b,c,f in e:
            for g,h,_,_ in e:
                if a!=g:
                    q=(h-b)/(a-g)
                    if lo<=q<=hi:cuts.add(q)
        cuts=sorted(cuts);intervals=[]
        for a,b,c,f in e:
            wins=[q for q in cuts if all(q*a+b<=q*g+h for g,h,_,_ in e)]
            if wins:intervals.append([str(a),str(b),c,f,str(wins[0]),str(wins[-1])])
        ends=sorted({lo,hi}|{F(v) for s in intervals for v in s[4:]});probes=sorted(set(ends)|{(a+b)/2 for a,b in zip(ends,ends[1:])})
        for q in probes:
            actual={(a,b,c,f) for a,b,c,f in e if q*a+b==min(q*g+h for g,h,_,_ in e)};pred={(F(a),F(b),c,f) for a,b,c,f,x,y in intervals if F(x)<=q<=F(y)};assert actual==pred;checks+=1
        for v in refs:
            lc,uc=v[:2];q=F(lc,uc);best=min((q*a+b,-c-f,a,b,c,f) for a,b,c,f in e);assert str(best[0]*uc)==v[6+j][0] and list(map(str,best[2:4]))==v[6+j][1:3];discrete+=1
        rows.append(dict(floor_label=label,total_move_cap=k,down_cap=dl,up_cap=du,mode=mode,eligible_count=len(e),intervals=intervals,breakpoints=list(map(str,ends)),probe_count=len(probes),discrete_checks=len(refs)))
assert rows==z['envelopes'] and (len(rows),checks,discrete,sum(len(q['intervals'])>1 for q in rows),sum(len(q['breakpoints'])-2 for q in rows))==(980,3402,4900,231,231)
assert z['envelope_exact'] and z['scm_frozen_margins_exact']
assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1461,1463,4392,4370)
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(3872,64,3808,96) and not sc['actual_sensing'] and not sc['actual_communication']
assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review'])
n=l['noncoercion_additive'];assert n['KC']['expected']['strict_replay']==2 and n['KC']['expected']['new_consent']==0 and n['LMH']['adverse_holds']==12
assert n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None and l['prior_ci']['success']
assert l['publication']['ref_gate_r247']['six_prompt_updates'] and not l['publication']['ref_gate_r247']['repost']
print('R247 exact 980 continuous intervals, 3402 probes, 4900 discrete comparisons')
