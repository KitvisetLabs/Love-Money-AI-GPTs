import json,re,pathlib,itertools
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d0=json.loads((p/'cross_project_integration_r222.json').read_text());a=json.loads((p/'core_research_round_r222.json').read_text());b=json.loads((p/'special_research_round_r222.json').read_text())
assert d0['schema_version']==2 and d0['round']=='R222' and d0['core_queue']==a and d0['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d0['pins'])==46 and len({x['repo'] for x in d0['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d0['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
keys=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(keys(a)&keys(b)) and d0['prior']['historical_pins_reread']==46 and d0['prior']['mismatch']==0
sc=d0['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2272,64,2208,96)
z=d0['independent_checks'];assert z['scm_polygon_match'] and z['scm_frozen_margins_exact']
import json,itertools
from fractions import Fraction as F
d=z['scm_joint_rows']
for row in d:
 q,t=map(F,row['q']);w=F(row['w']);L,H=map(F,row['mass_interval']);(a,b),(c,e)=[tuple(map(F,z)) for z in row['rectangle']];external=[tuple(map(F,z)) for z in row['external_ratios']]
 p=lambda q,r:q/(q+r*(1-q))
 xl=max(p(q,external[0][1]),a*q);xh=min(p(q,external[0][0]),1-a*(1-q));yl=max(p(t,external[1][1]),c*t);yh=min(p(t,external[1][0]),1-c*(1-t))
 hs=[(1,0,xl),(-1,0,-xh),(0,1,yl),(0,-1,-yh)]
 cap1=[(0,b),(1/q,0),(-1/(1-q),1/(1-q))];cap2=[(0,e),(1/t,0),(-1/(1-t),1/(1-t))]
 hs += [(w*x,(1-w)*y,L-w*cx-(1-w)*cy) for x,cx in cap1 for y,cy in cap2]
 verts=set()
 if w*a+(1-w)*c<=H:
  for (A,B,C),(D,E,G) in itertools.combinations(hs,2):
   de=A*E-B*D
   if de:
    x,y=(C*E-B*G)/de,(A*G-C*D)/de
    if all(k*x+l*y>=v for k,l,v in hs):verts.add((x,y))
 got=[list(map(F,v)) for v in row['vertices']]
 assert verts=={(x,y) for x,y,_,_ in got}
 for x,y,m,n in got:
  assert a<=m<=min(b,x/q,(1-x)/(1-q)) and c<=n<=min(e,y/t,(1-y)/(1-t)) and L<=w*m+(1-w)*n<=H
 ex=[min(w*x+(1-w)*y for x,y in verts),max(w*x+(1-w)*y for x,y in verts)]
 assert ex==list(map(F,row['population_interval']))
 lo,hi=map(F,row['grid_population_interval']);assert ex[0]<=lo<=hi<=ex[1] and row['strict_extension']==(ex[0]<lo or ex[1]>hi)
 row['match']=True

assert len(d)==18 and sum(len(r['vertices']) for r in d)==84 and sum(r['strict_extension'] for r in d)==12
for i,r in enumerate(z['scm_theory_completions']):
 out=[]
 for c in range(2,7):
  for u in range(max(0,c-4),min(4,c)+1):
   aa,bb,cc,dd=[v+w for v,w in zip(r['retained'],[u,4-u,c-u,4-c+u])]
   assert [aa+bb,cc+dd,aa+cc,bb+dd]==[8,8,4+c,12-c]
   out.append((c,u,[aa,bb,cc,dd],F(aa+dd,16),F(aa*dd,bb*cc),aa*dd-bb*cc))
 assert [(v['col'],v['u'],v['full'],F(v['agreement']),F(v['odds_ratio']),v['det']) for v in r['completions']]==out and len(out)==19
 assert [v[0] for v in out if v[5]==0]==[2,4,6]
assert z['fiscal_municipality_change']==[428383,1027756,2574430,4030569] and z['fiscal_subdistrict_change']==[-142981,-773739,1176196,259477]
assert z['combined_subsidy_change']==3750626
x,y,diff=map(lambda n:F(str(n)),z['dpo_aggregate']);assert x-y==diff==F('3660156.37') and z['dpo_paid_amount'] is None
assert not sc['actual_sensing'] and not sc['actual_communication'] and sc['measured_false_positive_rate'] is None
assert d0['navigation']['actual_ci_tests']==3920 and d0['navigation']['packets']==1311
assert d0['dataset']['screened']==74 and d0['dataset']['releases']==25 and not d0['dataset']['raw_publication']
assert d0['publication']['all_16_internal_required'] and d0['publication']['external_credit_required'] and len(d0['publication']['examples'])==5
assert not d0['publication']['caption_gate']['repost'] and not d0['publication']['caption_gate']['edit_sent']
assert len(d0['review'])==4 and all(x['unmerged'] for x in d0['review']) and d0['prior_ci']['success']
print('R222 46 new/46 prior exact; 18 polytopes 84 witnesses; 38 cases; source cross-tab and publication gate')
