import json
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r287.json').read_text());a=json.loads((p/'core_research_round_r287.json').read_text());b=json.loads((p/'special_research_round_r287.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;prior=json.loads((p/'cross_project_integration_r286.json').read_text())['independent_checks']['rows'];breaks=sorted({F(v) for r in prior for t in r['points'] for v in (t['lambda_lower'],t['lambda_upper']) if v not in (None,'0')});assert list(map(str,breaks))==z['breakpoints'] and len(breaks)==23
edges=[F(0),*breaks,None];expected={('open_cell',str(a),str(b) if b is not None else None) for a,b in zip(edges,edges[1:])}|{('point',str(a),str(a)) for a in breaks};assert {(r['kind'],r['lower'],r['upper']) for r in z['agent_rows']}==expected;checks=0;held=0
for r in z['agent_rows']:
    w=F(r['lambda_witness']);lo=F(r['lower']);hi=F(r['upper']) if r['upper'] is not None else None;assert (r['kind']=='point' and w==lo==hi) or (r['kind']=='open_cell' and lo<w and (hi is None or w<hi));hist=Counter();Nmin=Nmax=Kmin=Kmax=tied=0;total=F(0)
    for b in prior:
        ps=b['points']
        if not ps:held+=1;continue
        checks+=1;best=min(F(t['N'])+w*t['K'] for t in ps);opts=[t for t in ps if F(t['N'])+w*t['K']==best];bc=[t for t in ps if F(t['lambda_lower'])<=w and (t['lambda_upper'] is None or w<=F(t['lambda_upper']))];assert opts==bc;Nmin+=min(t['N'] for t in opts);Nmax+=max(t['N'] for t in opts);Kmin+=min(t['K'] for t in opts);Kmax+=max(t['K'] for t in opts);tied+=len(opts)>1;total+=best;hist[tuple((t['N'],t['K']) for t in opts)]+=1
    assert (tied,Nmin,Nmax,Kmin,Kmax,total)==(r['tied_bands'],r['total_N_min'],r['total_N_max'],r['total_K_min'],r['total_K_max'],F(r['formal_total_at_witness']));assert hist=={tuple(map(tuple,t['choices'])):t['bands'] for t in r['choice_histogram']}
assert checks==26884 and held==705 and len(z['agent_rows'])==47 and max(t['tied_bands'] for t in z['agent_rows'])==40
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(6432,64,6368,96) and not sc['actual_sensing'] and not sc['actual_communication'] and not sc['deterministic_cap_certified'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'],l['navigation']['actual_ci_tests'])==(1701,1703,5112,5090);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success'];assert l['historical_finance_r287']['source_count']==3
print('R287 exact lambda sensitivity:47 scenarios,26884 feasible argmins')
