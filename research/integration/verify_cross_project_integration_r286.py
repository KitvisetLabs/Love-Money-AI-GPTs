import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r286.json').read_text());a=json.loads((p/'core_research_round_r286.json').read_text());b=json.loads((p/'special_research_round_r286.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;prior=json.loads((p/'cross_project_integration_r285.json').read_text())['independent_checks']['rows'];rows=[];count=0
for r,actual in zip(prior,z['agent_rows']):
    points=[];assert actual['status']==r['status']
    for (N,K),w in zip(r['resource_frontier'],actual['points']):
        lo=F(0);hi=None
        for (M,J) in r['resource_frontier']:
            if (N,K)==(M,J):continue
            assert K!=J;v=F(M-N,K-J)
            if K>J:hi=v if hi is None else min(hi,v)
            else:lo=max(lo,v)
        supported=hi is None or lo<=hi and hi>0;tie=supported and hi is not None and lo==hi;point=dict(N=N,K=K,lambda_lower=str(lo),lambda_upper=str(hi) if hi is not None else None,supported=supported,single_weight_tie=tie);assert point=={k:v for k,v in w.items() if k!='witness'};points.append(point)
        if supported:
            t=F(w['witness']);assert t>0 and t>=lo and (hi is None or t<=hi);assert all(N+t*K<=M+t*J for M,J in r['resource_frontier']);count+=1
    rows.append(dict(target=r['target'],cap_lower=r['cap_lower'],cap_upper=r['cap_upper'],points=points))
assert rows==z['rows'] and len(rows)==587 and count==z['supported']==842 and z['unsupported']==z['ties']==0 and sum(not t['points'] for t in rows)==15
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(6368,64,6304,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1695,1697,5094,5072);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success'];assert l['historical_finance_r286']['source_count']==3
print('R286 exact scalarization:587 regions,842 supporting witnesses,15 held')
