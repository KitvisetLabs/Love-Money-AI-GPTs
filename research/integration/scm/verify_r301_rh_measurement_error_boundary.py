import json,itertools
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r301-scm-rh-measurement-error-boundary.json').read_text());a=r['recorded_A'];b=r['recorded_B'];assert a==b
for row in r['rows']:
 e=F(row['epsilon']);closed=[];opened=[]
 for x in a:
  l,h=F(x)-e,F(x)+e;closed.append({0,1} if max(l,45)<=min(h,55) else {0});opened.append({0,1} if max(l,45)<min(h,55) else {0})
 for opts,key in ((closed,'closed_counts'),(opened,'open_counts')):
  v=[sum(z) for z in itertools.product(*opts)];assert [min(v)-max(v),max(v)-min(v)]==row[key]
for k,e,strict in [('closed_positive_witness',F(5),False),('closed_negative_witness',F(5),False),('open_positive_witness_at_51_10',F('51/10'),True)]:
 w=r[k];A=list(map(F,w['A']));B=list(map(F,w['B']));assert all(abs(z-x)<=e for arm in (A,B) for z,x in zip(arm,a))
 inside=lambda z:45<z<55 if strict else 45<=z<=55
 assert sum(map(inside,B))-sum(map(inside,A))==w['B_minus_A']
assert r['actual_threshold'] is r['actual_sensing'] is r['actual_causal_claim'] is None
print('R301 closed/open exact reporting error boundary: synthetic only')
