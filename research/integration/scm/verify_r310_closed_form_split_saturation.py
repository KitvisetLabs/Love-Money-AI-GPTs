import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads(Path('research/integration/scm/2027-01-02-r310-closed-form-split-saturation.json').read_text());assert len(x['rows'])==96
def length(d,w):
 return max(F(0),min(d,F(5))-abs(5-w)) if w<=10 else max(F(0),min(d,w-5)-5)
def val(d,k,w):return min(k,length(d,w))/(2*w)
def g(z,w):return (min(F(1),max(F(0),(w-5+z)/w))+max(F(0),(w-5-z)/w))/F(2)
for r in x['rows']:
 d,k,w=map(F,(r['delta'],r['kappa'],r['width']));l=length(d,w);v=min(k,l);a,b=map(F,r['witness']);e=F(r['first_saturation_eta'])
 assert F(r['slope_length'])==l and F(r['exact_contrast'])==val(d,k,w)==g(b,w)-g(a,w)
 assert 0<=a<=d and 0<=b<=d and abs(a-b)<=k and e==v/2 and F(r['shared_budget_at_saturation'])==d-e
 assert val(d,min(2*e,k),w)==val(d,k,w)
 if e>0:assert val(d,min(e,k),w)<val(d,k,w)
a=json.loads(Path('research/integration/scm/2027-01-02-r308-continuous-arm-dependence.json').read_text())['rows'];b=json.loads(Path('research/integration/scm/2027-01-02-r309-mixed-shared-arm-offsets.json').read_text())['rows']
assert len(a)==80 and len(b)==144
for r in a:assert val(*map(F,(r['delta'],r['kappa'],r['width'])))==F(r['arm_contrast'])
for r in b:assert val(*map(F,(r['projected_delta'],r['projected_kappa'],r['width'])))==F(r['mixed_contrast'])
assert x['actual_response'] is x['actual_effect'] is None
print('96 new and 224 prior exact saturation profiles passed')
