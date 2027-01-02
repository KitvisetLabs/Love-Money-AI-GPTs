import json
from fractions import Fraction as F
from pathlib import Path
d=Path(__file__).parent;r=json.loads((d/'2027-01-02-r292-visibility-hinge-amplification-deficit.json').read_text());x=json.loads((d/'2027-01-02-r293-visibility-hinge-deficit-inverse.json').read_text());D=F(r['deficit']);g=F(r['gap'])
assert 0<D<1 and 2-D==F(x['denominator']) and D/(2-D)==g*g==F(x['inverse_gap_squared'])==F(x['prior_gap_squared'])
z=x['zero_control'];assert F(z['deficit'])/F(z['denominator'])==F(z['inverse'])==0 and z['prior_ratio'] is None
v=[]
for row in x['sign_controls']:
 h=F(row['gap']);e=2-2/(1+h*h);assert e==F(row['deficit']) and e/(2-e)==F(row['inverse'])==h*h;v.append((h,e))
assert v[0][0]==-v[1][0] and v[0][1]==v[1][1]
assert all(t is None for t in x['limits'].values())
print('R293 inverse magnitude and sign nonidentification')
