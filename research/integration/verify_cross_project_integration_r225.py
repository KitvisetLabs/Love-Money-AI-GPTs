import json,pathlib
from fractions import Fraction as F
p=pathlib.Path(__file__).parent;d=json.loads((p/'cross_project_integration_r225.json').read_text());a=json.loads((p/'core_research_round_r225.json').read_text());b=json.loads((p/'special_research_round_r225.json').read_text())
assert (len(a['tracks']),len(b['tracks']))==(11,5) and d['core_queue']==a and d['special_queue']==b
assert len(d['pins'])==46 and len({x['repo'] for x in d['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in d['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and d['prior']['historical_pins_reread']==46 and d['prior']['mismatch']==0
z=d['independent_checks'];sc=d['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2464,64,2400,96)
assert z['scm_frozen_margins_exact'] and z['fixed_mass_warning_count']==0
rows=z['scm_fixed_mass_rows'];inside=0
for r in rows:
 q,t=map(F,r['q']);w=F(r['w']);a0,b0=map(F,r['rectangle'][0]);c0,d0=map(F,r['rectangle'][1]);e0,e1=[list(map(F,z)) for z in r['external_ratios']]
 pp=lambda q,x:q/(q+x*(1-q))
 p0,p1=([pp(q,e0[1]),pp(q,e0[0])],[pp(t,e1[1]),pp(t,e1[0])])
 def cap(q,p,m):
  cand=p+([q] if p[0]<=q<=p[1] else [])
  return max(min(m,x/q,(1-x)/(1-q)) for x in cand)
 U,V=cap(q,p0,b0),cap(t,p1,d0)
 pl,ph=map(F,r['report_mass_interval']);assert (pl,ph)==(w*a0+(1-w)*c0,w*U+(1-w)*V)
 L,H=map(F,r['original_strip'])
 for case in r['cases']:
  s=F(case['mass']);assert s==pl+F(case['fraction'])*(ph-pl)
  lo=max(a0,(s-(1-w)*V)/w);hi=min(U,(s-(1-w)*c0)/w)
  assert lo<=hi and [lo,hi]==list(map(F,case['mass_split_interval']))
  knots=[lo,hi,p0[0]/q,(1-p0[1])/(1-q),(s-(1-w)*p1[0]/t)/w,(s-(1-w)*(1-p1[1])/(1-t))/w]
  knots=[m for m in knots if lo<=m<=hi];bounds=[]
  for m in knots:
   n=(s-w*m)/(1-w)
   bounds.append([w*max(p0[0],m*q)+(1-w)*max(p1[0],n*t),w*min(p0[1],1-m*(1-q))+(1-w)*min(p1[1],1-n*(1-t))])
  expect=[min(v[0] for v in bounds),max(v[1] for v in bounds)]
  assert expect==list(map(F,case['population_interval']))
  for i,key in enumerate(['minimum_witness','maximum_witness']):
   x,y,m,n=map(F,case[key]);assert a0<=m<=U and c0<=n<=V and w*m+(1-w)*n==s
   assert max(p0[0],m*q)<=x<=min(p0[1],1-m*(1-q)) and max(p1[0],n*t)<=y<=min(p1[1],1-n*(1-t)) and w*x+(1-w)*y==expect[i]
  assert (L<=s<=H)==case['inside_original_strip'];inside+=case['inside_original_strip']
assert len(rows)==18 and sum(len(r['cases']) for r in rows)==90 and inside==21
assert len(z['scm_weight_cases'])==12 and [x['total'] for x in z['scm_weight_cases']]==[39690,154,7434,39690,154,7434,41454,238,41454,41454,238,41454]
assert z['fiscal_sum']['area']==24200 and z['fiscal_sum']['pop']==31310 and z['fiscal_sum']['r']==[660,13157,16805,30621]
assert z['dpo_headline_year']==2567 and z['dpo_scan_year']==2566 and z['dpo_excluded_rows']==8 and z['dpo_prior_rows']==33 and z['dpo_payment'] is None
assert d['navigation']['actual_ci_tests']==3974 and d['navigation']['final_ci_passed'] and d['navigation']['packets']==1329 and d['navigation']['json_records']==1331 and d['navigation']['blob_paths']==3996
assert d['dataset']['screened']==74 and not d['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(d['review'])==4 and all(x['unmerged'] for x in d['review']) and d['prior_ci']['success']
e=d['owner_parami'];assert e['priority']=='highest_crosscutting_research_ethics' and len(e['repo_crosslinks'])==11 and len({x['repo'] for x in e['repo_crosslinks']})==11 and all(x['exact'] and x['owner'] and len(x['blob'])==40 for x in e['repo_crosslinks'])
print('R225 separate A/B, exact fixed-mass conditional extrema, source denominators, owner ethics 11/11')
