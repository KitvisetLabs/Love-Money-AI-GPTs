import json,re,pathlib,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r218.json').read_text());a=json.loads((p/'core_research_round_r218.json').read_text());b=json.loads((p/'special_research_round_r218.json').read_text())
assert d['schema_version']==2 and d['round']=='R218' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(2016,64,1952,96)
z=d['independent_checks'];assert len(z['scm_mass_strip_rows'])==18 and z['scm_strip_match'] and z['scm_frozen_margins_exact']
from itertools import product
mix=lambda w,a,b:w*a+(1-w)*b
bounds=lambda a:[min(a),max(a)]
for r in z['scm_mass_strip_rows']:
 w=F(r['w']);q,t=map(F,r['q']);m,n=map(F,r['mass']);M=mix(w,m,n);lo,hi=F(9,10)*M,min(F(1),F(11,10)*M)
 rect=[[m/2,min(F(1),3*m/2)],[n/2,min(F(1),3*n/2)]]
 cand=list(product(*rect))
 for h in (lo,hi):
  cand.extend((a,(h-w*a)/(1-w)) for a in rect[0]);cand.extend(((h-(1-w)*b)/w,b) for b in rect[1])
 vertices={(a,b) for a,b in cand if rect[0][0]<=a<=rect[0][1] and rect[1][0]<=b<=rect[1][1] and lo<=mix(w,a,b)<=hi}
 assert r['match'] and list(map(F,r['mass_interval']))==[lo,hi] and {tuple(map(F,v)) for v in r['vertices']}==vertices
 rw=[w*a/mix(w,a,b) for a,b in vertices]
 assert list(map(F,r['reported_weight']))==bounds(rw) and list(map(F,r['reported_tail']))==bounds([mix(x,q,t) for x in rw])
 p0,p1=map(F,r['outer_rectangle_weight']);a0,a1=map(F,r['reported_weight']);s0,s1=map(F,r['exact_slice_weight'])
 assert p0<=a0<=s0<=s1<=a1<=p1 and 'outer' in r['scope']
assert z['scm_theory_agreements']==['1/2','3/4','1/4'] and z['scm_theory_bits'][0]==0 and math.isclose(z['scm_theory_bits'][1],z['scm_theory_bits'][2])
assert z['lm_reports']==[593,7625] and z['lm_issues']==753
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3848
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['prior_ci']['success']
print('R218 46 current/46 prior exact, aggregate mass strips and opposite selection direction')
