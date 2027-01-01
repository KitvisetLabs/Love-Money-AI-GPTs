import json,re,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r220.json').read_text());a=json.loads((p/'core_research_round_r220.json').read_text());b=json.loads((p/'special_research_round_r220.json').read_text())
assert d['schema_version']==2 and d['round']=='R220' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
s=d['scm']['actual_host'];assert (s['focused'],s['accepted'],s['held'],s['source_margins'])==(2144,64,2080,96)
z=d['independent_checks'];assert len(z['scm_continuous_rows'])==18 and z['scm_continuous_match'] and z['scm_frozen_margins_exact']
mix=lambda w,a,b:w*a+(1-w)*b
inv=lambda q,r:q/(q+r*(1-q))
for r in z['scm_continuous_rows']:
 w=F(r['w']);q,t=map(F,r['q']);m,n=map(F,r['mass']);lo,hi=map(F,r['mass_interval']);ext=[list(map(F,x)) for x in r['external_ratios']]
 rect=[[m/2,min(F(1),3*m/2)],[n/2,min(F(1),3*n/2)]]
 assert rect==[list(map(F,x)) for x in r['rectangle']]
 rl,rh=max(ext[0][0],ext[1][0]),min(ext[0][1],ext[1][1])
 if r['ratio_inner'] is None:
  assert rl>rh and r['ratio_outer'] is None and r['population_inner'] is None;continue
 def feasible(rr):
  if not rl<=rr<=rh:return False
  a,b=inv(q,rr),inv(t,rr)
  u=min(rect[0][1],a/q,(1-a)/(1-q));v=min(rect[1][1],b/t,(1-b)/(1-t))
  return u>=rect[0][0] and v>=rect[1][0] and mix(w,u,v)>=lo and mix(w,rect[0][0],rect[1][0])<=hi
 pop=lambda rr:mix(w,inv(q,rr),inv(t,rr))
 inner=list(map(F,r['ratio_inner']));outer=list(map(F,r['ratio_outer']))
 assert all(map(feasible,inner)) and all(x==y or not feasible(x) for x,y in zip(outer,inner))
 assert [inner[0]-outer[0],outer[1]-inner[1]]==list(map(F,r['boundary_widths']))
 assert [pop(inner[1]),pop(inner[0])]==list(map(F,r['population_inner']))
 assert [pop(outer[1]),pop(outer[0])]==list(map(F,r['population_outer']))
 assert r['match']
assert sum(r['ratio_inner'] is None for r in z['scm_continuous_rows'])==3
for i,r in enumerate(z['scm_theory_completions']):
 vals=[]
 for u in range(5):
  a0,b0,c0,d0=[v+w for v,w in zip(r['retained'],[u,4-u,4-u,u])]
  vals.append((u,[a0,b0,c0,d0],F(a0+d0,16),F(a0*d0,b0*c0)))
 assert [(k['u'],k['full'],F(k['agreement']),F(k['odds_ratio'])) for k in r['completions']]==vals
 assert vals[1 if i==0 else 3][3]==1
assert z['fiscal_displayed_residual']==[0,0,1,0,0,1] and z['fiscal_displayed_change']==[135483,479152,4619892,5234526]
assert F(str(z['dpo_award'][0]))*F(str(z['dpo_award'][1]))==F(str(z['dpo_award'][2]))==271200
assert not s['actual_sensing'] and not s['actual_communication'] and s['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3884 and d['navigation']['packets']==1299
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review'])
assert d['prior_ci']['success'] and d['lkl_correction']['conclusion']=='success' and not d['lkl_correction']['normalize_global']
print('R220 46 current/46 prior exact; shared ratio and balanced marginals; DLA and DPO arithmetic')
