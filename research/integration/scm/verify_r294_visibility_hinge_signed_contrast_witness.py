import json
from pathlib import Path
from fractions import Fraction as F
d=Path(__file__).parent;r=json.loads((d/'2027-01-02-r293-visibility-hinge-deficit-inverse.json').read_text());x=json.loads((d/'2027-01-02-r294-visibility-hinge-signed-contrast-witness.json').read_text());D=F(r['deficit']);C=F(x['contrast']);A=2-D
assert A==F(x['amplification']) and C/A==F(x['prior_gap'])==F(x['recovered_gap']) and C*C==D*A==F(x['consistency_left'])==F(x['consistency_right'])
for t in x['sign_control']+[x['zero']]:
 c,e,g=F(t['C']),F(t['D']),F(t['g']);assert c*c==e*(2-e) and c/(2-e)==g
t=x['invalid_control'];c,e=F(t['C']),F(t['D']);assert c*c!=e*(2-e)
assert all(v is None for v in x['limits'].values())
print('R294 exact sign pair and invalid witness')
