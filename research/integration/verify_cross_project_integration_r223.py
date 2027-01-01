import json,re,pathlib,itertools,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent
d0=json.loads((p/'cross_project_integration_r223.json').read_text());a=json.loads((p/'core_research_round_r223.json').read_text());b=json.loads((p/'special_research_round_r223.json').read_text())
assert d0['schema_version']==2 and d0['round']=='R223' and d0['core_queue']==a and d0['special_queue']==b
assert len(a['tracks'])==11 and len(b['tracks'])==5 and a['all_primary'] and b['all_primary']
assert len(d0['pins'])==46 and len({x['repo'] for x in d0['pins']})==11
assert all(x['owner_trailer_verified'] and re.fullmatch('[0-9a-f]{40}',x['sha']) and re.fullmatch('[0-9a-f]{40}',x['blob']) for x in d0['pins'])
assert all(x['source_pins'] and x['accepted_endpoint'] is None for x in a['tracks']+b['tracks'])
keys=lambda q:{(x['repo'],x['sha'],x['path']) for y in q['tracks'] for x in y['source_pins']}
assert not(keys(a)&keys(b)) and d0['prior']['historical_pins_reread']==46 and d0['prior']['mismatch']==0
sc=d0['scm']['actual_host'];assert (sc['focused'],sc['accepted'],sc['held'],sc['source_margins'])==(2336,64,2272,96)
z=d0['independent_checks'];assert z['scm_four_dimensional_match'] and z['scm_frozen_margins_exact']
import itertools,json,math
from fractions import Fraction as F
rows=z['scm_four_dimensional_rows']
def det(a):
 a=[r[:] for r in a]; s=1; last=1
 for j in range(len(a)-1):
  k=next((i for i in range(j,len(a)) if a[i][j]),None)
  if k is None:return 0
  if k!=j:a[k],a[j]=a[j],a[k];s=-s
  p=a[j][j]
  for i in range(j+1,len(a)):
   for z in range(j+1,len(a)):a[i][z]=(a[i][z]*p-a[i][j]*a[j][z])//last
   a[i][j]=0
  last=p
 return s*a[-1][-1]
def ints(v,k):
 nums=list(map(F,v))+[F(k)];m=math.lcm(*(a.denominator for a in nums));return [int(a*m) for a in nums]
for row in rows:
 q,t=map(F,row['q']);w=F(row['w']);L,H=map(F,row['mass_interval']);(a,b),(c,d)=[tuple(map(F,z)) for z in row['rectangle']];ext=[tuple(map(F,z)) for z in row['external_ratios']]
 p=lambda q,r:q/(q+r*(1-q))
 h=[((1,0,0,0),p(q,ext[0][1])),((-1,0,0,0),-p(q,ext[0][0])),((0,1,0,0),p(t,ext[1][1])),((0,-1,0,0),-p(t,ext[1][0])),((0,0,1,0),a),((0,0,-1,0),-b),((0,0,0,1),c),((0,0,0,-1),-d),((1,0,-q,0),0),((-1,0,-(1-q),0),-1),((0,1,0,-t),0),((0,-1,0,-(1-t)),-1),((0,0,w,1-w),L),((0,0,-w,-(1-w)),-H)]
 h=[ints(v,k) for v,k in h];verts=set()
 for active in itertools.combinations(h,4):
  mat=[x[:4] for x in active];den=det(mat)
  if not den:continue
  v=tuple(F(det([x[:j]+[r[-1]]+x[j+1:] for x,r in zip(mat,active)]),den) for j in range(4))
  if all(sum(x*y for x,y in zip(v,k[:4]))>=k[4] for k in h):verts.add(v)
 score=lambda z:w*z[0]+(1-w)*z[1]
 assert len(verts)==row['vertices'] and math.comb(len(h),4)==row['active_constraint_sets']==1001
 lo,hi=min(map(score,verts)),max(map(score,verts));assert [lo,hi]==list(map(F,row['population_interval']))==list(map(F,row['projected_interval']))
 a0,b0=tuple(map(F,row['minimum_witness'])),tuple(map(F,row['maximum_witness']));assert a0 in verts and b0 in verts and score(a0)==lo and score(b0)==hi
 row['match']=True

assert len(rows)==18 and sum(r['vertices'] for r in rows)==351 and all(r['projection_agrees'] for r in rows)
out=[]
for maxc in [4,6]:
 for i,r in enumerate(z['scm_theory_retained']):
  vals=[]
  for c in range(2,maxc+1):
   for u in range(max(0,c-4),min(c,4)+1):
    j,k,l,m=[v+w for v,w in zip(r,[u,4-u,c-u,4-c+u])];det0=j*m-k*l;assert det0==8*(j+m-8)
    vals.append(dict(c=c,u=u,det=det0,agreement=j+m))
  count=lambda a:[sum(z['det']<0 for z in a),sum(z['det']==0 for z in a),sum(z['det']>0 for z in a)]
  k=2 if maxc==4 else 3;selected=[q for q in vals if q['u']<=1] if i else [q for q in vals if q['u']>=k]
  witness=next(q for q in vals if q['u']==(2 if i else k-1) and q['det']==0)
  out.append(dict(max=maxc,i=i,n=len(vals),signs=count(vals),threshold='le1' if i else f'ge{k}',chosen=len(selected),chosen_signs=count(selected),weak_witness=witness))
assert out==z['scm_theory_audits']
assert all(abs(v)<=1 for row in z['fiscal_national_residual']+z['fiscal_first_three_residual'] for v in row)
assert z['fiscal_subsidy_sum']==4619891 and z['fiscal_subsidy_national']==4619892
assert z['dpo_aug_target'] is False and z['dpo_sept_target'] is None and z['dpo_payment'] is None
assert not sc['actual_sensing'] and not sc['actual_communication'] and sc['measured_false_positive_rate'] is None
assert d0['navigation']['actual_ci_tests']==3938 and d0['navigation']['packets']==1317
assert d0['dataset']['screened']==74 and d0['dataset']['releases']==25 and not d0['dataset']['raw_publication']
assert d0['publication']['all_16_internal_required'] and d0['publication']['external_credit_required'] and len(d0['publication']['examples'])==5
assert d0['publication']['caption_gate']['all_six_verified'] and len(d0['publication']['caption_gate']['updated_automation_prompts'])==6
assert len(d0['review'])==4 and all(x['unmerged'] for x in d0['review']) and d0['prior_ci']['success']
assert d0['lkl_correction']['conclusion']=='success' and d0['lkl_correction']['exact']==11 and not d0['lkl_correction']['normalize_global']
print('R223 46 exact pins; independent 4D 351 vertices, finite sign audit, full DLA cross-tab')
