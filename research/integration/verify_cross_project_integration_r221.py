import json,re,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d=json.loads((p/'cross_project_integration_r221.json').read_text());a=json.loads((p/'core_research_round_r221.json').read_text());b=json.loads((p/'special_research_round_r221.json').read_text())
assert d['schema_version']==2 and d['round']=='R221' and d['core_queue']==a and d['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
keys=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(keys(a)&keys(b))
assert d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
sc=d['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2208,64,2144,96)
z=d['independent_checks'];rows=z['scm_conditional_rows'];assert len(rows)==90 and z['scm_conditional_match'] and z['scm_frozen_margins_exact']
grid=list(map(F,['1/4','1/2','1','2','4']))
mix=lambda w,a,b:w*a+(1-w)*b
inv=lambda q,r:q/(q+r*(1-q))
for r in rows:
 w=F(r['w']);r1=F(r['r1']);q1,q2=map(F,r['q']);m,n=map(F,r['mass']);L,H=map(F,r['mass_interval']);ext=[list(map(F,x)) for x in r['external_ratios']]
 (a0,b0),(c0,d0)=[[m/2,min(F(1),3*m/2)],[n/2,min(F(1),3*n/2)]]
 assert [[a0,b0],[c0,d0]]==[list(map(F,x)) for x in r['rectangle']]
 p1=inv(q1,r1);u1=min(b0,p1/q1,(1-p1)/(1-q1));need=max(c0,(L-w*u1)/(1-w));assert need==F(r['needed_mass2'])
 bounds=None
 if ext[0][0]<=r1<=ext[0][1] and a0<=u1 and mix(w,a0,c0)<=H and need<=d0:
  lo=max(ext[1][0],need*q2/(1-need*(1-q2)));hi=min(ext[1][1],(1/need-q2)/(1-q2))
  if lo<=hi:bounds=[lo,hi]
 if bounds is None:assert r['r2_interval'] is None and r['population_interval'] is None and not r['prior_grid_r2'] and r['grid_count']==0
 else:
  assert bounds==list(map(F,r['r2_interval'])) and [mix(w,p1,inv(q2,bounds[1])),mix(w,p1,inv(q2,bounds[0]))]==list(map(F,r['population_interval']))
  chosen=[x for x in grid if bounds[0]<=x<=bounds[1]]
  assert chosen==list(map(F,r['prior_grid_r2'])) and r['grid_count']==len(chosen)
 assert r['match']
assert sum(r['r2_interval'] is not None for r in rows)==59
assert F(z['independence_first_cell'])==F(7,2)
for i,r in enumerate(z['scm_theory_completions']):
 values=[]
 for u in range(4):
  aa,bb,cc,dd=[v+w for v,w in zip(r['retained'],[u,4-u,3-u,1+u])]
  assert [aa+bb,cc+dd,aa+cc,bb+dd]==[8,8,7,9]
  values.append((u,[aa,bb,cc,dd],F(aa+dd,16),F(aa*dd,bb*cc)))
 assert [(x['u'],x['full'],F(x['agreement']),F(x['odds_ratio'])) for x in r['completions']]==values
 odds=[x[3] for x in values];assert min(odds)<1<max(odds) and F(1) not in odds
assert z['fiscal_displayed_residual']==[0,0,1,0,0,1] and z['fiscal_institution_change']==[674537,4030569,259477,36306,233638]
assert F(str(z['dpo_contract'][0]))*F(str(z['dpo_contract'][1]))==F(str(z['dpo_contract'][2]))==273600 and z['dpo_historical_delivery_status']=='delivery_in_progress'
assert not sc['actual_sensing'] and not sc['actual_communication'] and sc['measured_false_positive_rate'] is None
assert d['navigation']['actual_ci_tests']==3902 and d['navigation']['packets']==1305
assert d['dataset']['screened']==74 and d['dataset']['releases']==25 and not d['dataset']['raw_publication']
assert d['publication']['all_16_internal_required'] and d['publication']['external_credit_required'] and len(d['publication']['examples'])==5
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['prior_ci']['success']
print('R221 46 current/46 prior exact; 90 ratio slices, 8 asymmetric tables, DLA and DPO arithmetic')
