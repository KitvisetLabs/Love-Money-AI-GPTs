import json,sys
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent
l=json.loads((p/'cross_project_integration_r271.json').read_text());a=json.loads((p/'core_research_round_r271.json').read_text());b=json.loads((p/'special_research_round_r271.json').read_text());assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==l['core_queue'] and b==l['special_queue'];assert len(l['pins'])==46 and len({x['repo'] for x in l['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in l['pins']);key=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']};assert not(key(a)&key(b)) and l['prior']['historical_pins_reread']==46 and l['prior']['mismatch']==0
z=l['independent_checks'];assert z['exact'] and z['mismatch']==0;old=json.loads((p/'cross_project_integration_r270.json').read_text())['independent_checks']['regions'];rows=[]
for t in old:
    for i,(n,r,c) in enumerate(t['frontier']):
        n0=int(n);r0=F(r);lo=F(0);hi=None
        for j,(n1,r1,c1) in enumerate(t['frontier']):
            if j<i: lo=max(lo,F(n0-int(n1))/(F(r1)-r0))
            elif j>i:
                v=F(int(n1)-n0)/(r0-F(r1));hi=v if hi is None else min(hi,v)
        supported=hi is None or lo<=hi;tie=supported and hi is not None and lo==hi;w=(lo if lo>0 else F(1) if hi is None else hi/2) if supported else None
        if supported: assert w>0 and all(F(n0)+w*r0<=F(n1)+w*F(r1) for n1,r1,_ in t['frontier'])
        rows.append(dict(target_min=t['target_min'],target_max=t['target_max'],absolute_cap=n,ratio_cap=r,admitted=c,lambda_lower=str(lo),lambda_upper=None if hi is None else str(hi),supported=supported,single_weight_tie=tie,witness=None if w is None else str(w)))
assert rows==z['rows'] and len(old)==z['regions']==107 and len(rows)==359;assert sum(t['supported'] for t in rows)==z['supported']==344 and sum(not t['supported'] for t in rows)==z['unsupported']==15 and sum(t['single_weight_tie'] for t in rows)==z['single_weight_ties']==1
sc=l['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(5408,64,5344,96) and not sc['actual_sensing'] and not sc['actual_communication'];assert (l['navigation']['packets'],l['navigation']['json_records'],l['navigation']['blob_paths'])==(1605,1607,4824);assert l['dataset']['screened']==74 and not l['dataset']['raw_publication'] and len(l['review'])==4 and all(t['unmerged'] for t in l['review']);n=l['noncoercion_additive'];assert n['KC']['expected']['new_consent']==0 and n['KC']['peace_efficacy'] is None and n['LMH']['empirical_peace'] is None;assert l['prior_ci']['success']
if len(sys.argv)>1:
    raw=json.loads(Path(sys.argv[1]).read_text())['exact_supported_cap_tradeoffs'];assert all(raw[k]==z[k] for k in raw)
print('R271 359 exact scalarization intervals:344 supported,15 unsupported nondominated and1 tie')
