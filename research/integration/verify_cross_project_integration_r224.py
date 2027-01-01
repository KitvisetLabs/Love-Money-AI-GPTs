import json,re,pathlib,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent;d0=json.loads((p/'cross_project_integration_r224.json').read_text());a=json.loads((p/'core_research_round_r224.json').read_text());b=json.loads((p/'special_research_round_r224.json').read_text())
assert d0['core_queue']==a and d0['special_queue']==b and len(a['tracks'])==11 and len(b['tracks'])==5
assert len(d0['pins'])==46 and len({x['repo'] for x in d0['pins']})==11 and all(x['owner_trailer_verified'] and len(x['blob'])==40 for x in d0['pins'])
k=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(k(a)&k(b)) and d0['prior']['historical_pins_reread']==46
sc=d0['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2400,64,2336,96)
z=d0['independent_checks'];assert z['scm_strip_match'] and z['scm_frozen_margins_exact']
import json
from fractions import Fraction as F
rows=z['scm_strip_rows']
for row in rows:
 q,t=map(F,row['q']);w=F(row['w']);a,b=map(F,row['rectangle'][0]);c,d=map(F,row['rectangle'][1]);ext=[list(map(F,z)) for z in row['external_ratios']]
 pp=lambda q,r:q/(q+r*(1-q))
 def cap(q,rs,m):
  lo,hi=pp(q,rs[1]),pp(q,rs[0]);candidates=[lo,hi]+([q] if lo<=q<=hi else [])
  return max(min(m,x/q,(1-x)/(1-q)) for x in candidates)
 u,v=cap(q,ext[0],b),cap(t,ext[1],d);assert a<=u and c<=v
 lo,hi=w*a+(1-w)*c,w*u+(1-w)*v;assert [lo,hi]==list(map(F,row['report_mass_interval']))
 for case in row['cases']:
  L,H=map(F,case['strip']);feas=max(L,lo)<=min(H,hi);assert feas==case['feasible']
  if feas:
   x,y,m,n,s=map(F,case['witness']);assert a<=m<=b and c<=n<=d and m*q<=x<=1-m*(1-q) and n*t<=y<=1-n*(1-t)
   assert pp(q,ext[0][1])<=x<=pp(q,ext[0][0]) and pp(t,ext[1][1])<=y<=pp(t,ext[1][0]) and L<=s==w*m+(1-w)*n<=H
  else:assert case['witness'] is None
 row['match']=True

assert len(rows)==18 and sum(c['feasible'] for r in rows for c in r['cases'])==108 and sum(not c['feasible'] for r in rows for c in r['cases'])==36
assert [x['total'] for x in z['scm_assignment_cases']]==[154,154,238,238]
assert z['fiscal_three_sum']['n']==552 and z['fiscal_three_sum']['pop']==3769542 and z['fiscal_three_sum']['rev'][3]==3761906
assert z['dpo_target'] is False and z['dpo_payment'] is None and z['dpo_sept_visual_pages']==3 and z['dpo_rows']==26 and z['dpo_collision']['unit']=='L'
assert d0['navigation']['actual_ci_tests']==3956 and d0['navigation']['packets']==1323
assert d0['dataset']['screened']==74 and not d0['dataset']['raw_publication'] and not sc['actual_sensing'] and not sc['actual_communication']
assert len(d0['review'])==4 and all(x['unmerged'] for x in d0['review']) and d0['prior_ci']['success']
assert d0['owner_parami']['priority']=='highest_crosscutting_research_ethics' and (p/'OWNER_PARAMI_RESTRAINT_PEACE_2027-01-01.md').exists()
print('R224 separate queues, exact mass witnesses, source denominators and owner essential ethical note')
