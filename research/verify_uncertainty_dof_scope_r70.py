import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'/'LM-UNCERTAINTY-DOF-SCOPE-R70.json'
d=json.loads(p.read_text()); s=d['synthetic']
assert s['uA']**2+s['uB']**2==s['combined_u']**2
for r in s['rows']:
    q=F(s['combined_u']**4)/(F(s['uA']**4,r['nuA'])+F(s['uB']**4,r['nuB']))
    assert q==F(r['nu_eff']) and q<=r['nuA']+r['nuB']
assert F(s['rows'][0]['nu_eff'])>F(s['rows'][1]['nu_eff'])
assert all(s[k] is None for k in ['actual_dof','actual_coverage_factor','actual_coverage_probability'])
print('R70 synthetic independent uncertainty degrees of freedom controls pass')
