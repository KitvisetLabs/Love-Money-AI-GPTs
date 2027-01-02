import json
from pathlib import Path
from fractions import Fraction as F
d=Path(__file__).parent
r=json.loads((d/'2027-01-02-r291-visibility-hinge-contrast-amplification.json').read_text());x=json.loads((d/'2027-01-02-r292-visibility-hinge-amplification-deficit.json').read_text());g,a=F(r['gap']),F(r['amplification']);D=2-a
assert 0<abs(g)<1 and a==2/(1+g*g) and D==a*g*g==F(x['deficit'])==F(x['product_check']) and g*g<D<2*g*g and D/(g*g)==a==F(x['normalized_deficit'])
z=x['equal_control'];assert F(z['gap'])==F(z['deficit'])==0 and z['ratio'] is None and F(z['extension'])==2
assert all(v is None for v in x['limits'].values())
print('R292 quadratic amplification deficit and ratio hold')
