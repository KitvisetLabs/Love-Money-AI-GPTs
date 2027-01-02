import json
from fractions import Fraction as F
from pathlib import Path
d=Path(__file__).parent;r=json.loads((d/'2027-01-02-r290-visibility-hinge-bounded-reciprocal-contrast.json').read_text());x=json.loads((d/'2027-01-02-r291-visibility-hinge-contrast-amplification.json').read_text());p,q,g,c=[F(r[k]) for k in ('p','q','raw_gap','contrast')]
assert p>0 and q>0 and p+q==1 and g==p-q!=0
assert c/g==1/(p*p+q*q)==2/(1+g*g)==F(x['amplification'])==F(x['computed_ratio']) and 1<c/g<2
z=x['equal_control'];a,b=F(z['p']),F(z['q']);assert a==b and a-b==F(z['gap'])==F(z['contrast'])==0 and z['ratio'] is None and 1/(a*a+b*b)==F(z['continuous_extension'])==2
assert x['boundary']['endpoint_in_domain'] is False and all(v is None for v in x['limits'].values())
print('R291 exact amplification, zero-gap hold')
