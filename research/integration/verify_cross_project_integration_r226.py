import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent;d=json.loads((p/'cross_project_integration_r226.json').read_text());a=json.loads((p/'core_research_round_r226.json').read_text());b=json.loads((p/'special_research_round_r226.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and a==d['core_queue'] and b==d['special_queue']
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in d['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
z=d['independent_checks'];sc=d['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2528,64,2464,96)
assert z['scm_frozen_margins_exact'] and z['fixed_population_warning_count']==0
rows=z['scm_fixed_population_rows'];checks=0
for r in rows:
 q,t=map(F,r['q']);w=F(r['w']);a0,b0=map(F,r['rectangle'][0]);c0,d0=map(F,r['rectangle'][1]);e0,e1=[list(map(F,z)) for z in r['external_ratios']]
 pp=lambda q,k:q/(q+k*(1-q))
 p0=[max(pp(q,e0[1]),a0*q),min(pp(q,e0[0]),1-a0*(1-q))]
 p1=[max(pp(t,e1[1]),c0*t),min(pp(t,e1[0]),1-c0*(1-t))]
 L=w*p0[0]+(1-w)*p1[0];H=w*p0[1]+(1-w)*p1[1];m0=w*a0+(1-w)*c0
 def cap(x,q,b):return min(b,x/q,(1-x)/(1-q))
 def solve(P):
  lo=max(p0[0],(P-(1-w)*p1[1])/w);hi=min(p0[1],(P-(1-w)*p1[0])/w)
  assert lo<=hi
  knots=[lo,hi,q*b0,1-(1-q)*b0,q]+[(P-(1-w)*j)/w for j in (t*d0,1-(1-t)*d0,t)]
  best=max(w*cap(x,q,b0)+(1-w)*cap((P-w*x)/(1-w),t,d0) for x in knots if lo<=x<=hi)
  return [lo,hi],[m0,best]
 for case in r['cases']:
  P=F(case['population']);assert P==L+F(case['fraction'])*(H-L)
  split,interval=solve(P);assert split==list(map(F,case['population_split_interval'])) and interval==list(map(F,case['mass_interval']))
  for i,key in enumerate(('minimum_witness','maximum_witness')):
   x,y,m,n=map(F,case[key]);assert p0[0]<=x<=p0[1] and p1[0]<=y<=p1[1] and a0<=m<=cap(x,q,b0) and c0<=n<=cap(y,t,d0)
   assert w*x+(1-w)*y==P and w*m+(1-w)*n==interval[i]
 for case in r['prior']:
  m=F(case['mass'])
  for P in map(F,case['population_interval']):
   _,interval=solve(P);assert interval[0]<=m<=interval[1];checks+=1
assert len(rows)==18 and sum(len(r['cases']) for r in rows)==90 and checks==180
assert len(z['scm_joint_cases'])==12 and [x['total'] for x in z['scm_joint_cases']]==[39690,154,7434,39690,154,7434,41454,238,41454,41454,238,41454]
assert all((r['t'][1][0]==r['audited'] if r['i'] else r['t'][1][2]==r['audited']) for r in z['scm_joint_cases'])
assert z['fiscal_scope_rows']==8 and z['fiscal_six_population']==31310 and z['fiscal_six_printed_revenue']==30621 and z['fiscal_province_population']==1565285
assert z['dpo_same_event'] and z['dpo_total_rai']==144 and z['dpo_pangola_rai']==44 and z['dpo_payment'] is None
assert d['navigation']['actual_ci_tests']==3992 and d['navigation']['final_ci_passed'] and d['navigation']['packets']==1335 and d['navigation']['json_records']==1337 and d['navigation']['blob_paths']==4014
assert d['dataset']['screened']==74 and not d['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['prior_ci']['success']
e=d['owner_parami']; assert len(e['repo_crosslinks'])==11 and all(x['exact'] and x['owner'] for x in e['repo_crosslinks'])
f=d['owner_practice_supplement'];assert len(f['repo_crosslinks'])==11 and len({x['repo'] for x in f['repo_crosslinks']})==11 and all(x['exact'] and x['owner'] and len(x['blob'])==40 for x in f['repo_crosslinks'])
assert all(x['central_link'] for x in f['repo_crosslinks'][4:])
print('R226 exact 90 fixed-population extrema, 180 prior endpoints, independent queues, philosophy crosslinks 11/11')
