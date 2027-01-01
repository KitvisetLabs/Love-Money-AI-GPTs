import json,re,pathlib,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r214.json').read_text());a=json.loads((p/'core_research_round_r214.json').read_text());b=json.loads((p/'special_research_round_r214.json').read_text())
assert d['schema_version']==2 and d['round']=='R214' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(1760,64,1696,96)
z=d['independent_checks'];assert len(z['scm_mass_rows'])==20 and len(z['scm_pair_bounds'])==6 and z['scm_mass_and_pair_match'] and z['scm_frozen_margins_exact']
inv=lambda q,r:q/(q+r*(1-q))
for r in z['scm_mass_rows']:
 q,m=F(r['q']),F(r['mass']);lo,hi=q*m,1-m*(1-q)
 assert r['match'] and (F(r['mass_lower']),F(r['mass_upper']))==(lo,hi)
 if r['ratio_bound']:
  a0,a1=map(F,r['ratio_bound']);assert a0==max(F(1,4),q*(1-hi)/(hi*(1-q))) and a1==min(F(4),q*(1-lo)/(lo*(1-q)))
  assert list(map(F,r['p_bounds']))==[inv(q,a1),inv(q,a0)]
for r in z['scm_pair_bounds']:
 q1,q2=map(F,r['q']);(a0,a1),(b0,b1)=[list(map(F,x)) for x in r['ratio_bounds']]
 mean=lambda x,y:(x+y)/2
 assert r['match'] and list(map(F,r['independent']))==[mean(inv(q1,a1),inv(q2,b1)),mean(inv(q1,a0),inv(q2,b0))]
 lo,hi=max(a0,b0),min(a1,b1)
 if lo>hi: assert r['shared_mean'] is None and r['shared_ratio'] is None
 else:
  assert list(map(F,r['shared_ratio']))==[lo,hi]
  assert list(map(F,r['shared_mean']))==[mean(inv(q1,hi),inv(q2,hi)),mean(inv(q1,lo),inv(q2,lo))]
assert sum(r['shared_ratio'] is None for r in z['scm_pair_bounds'])==1
i=z['scm_theory_information_bits'];assert i[0]==i[4]==1 and i[2]==0 and math.isclose(i[1],i[3]) and z['lm_audit_conditional_overlap']==[5442,5709]
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3776
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['prior_ci']['success']
print('R214 46 current/46 prior exact, mass/ratio bounds and abstract channel ambiguity')
