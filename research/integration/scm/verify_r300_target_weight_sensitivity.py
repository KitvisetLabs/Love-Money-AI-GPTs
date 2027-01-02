import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads(Path('research/integration/scm/2027-01-02-r300-scm-target-weight-sensitivity.json').read_text())
for x in r['rows']:
 l=F(x['lambda']);w=(1+l)/4;assert F(x['weight_supported'])==w and F(x['upper'])==1-w and F(x['lower'])==0
 for c in map(F,r['missing_common_cap_sensitivity']):assert 0<=c*(1-w)<=1-w
assert r['actual_causal_claim'] is None
print('R300 synthetic target mixture bounds passed')
