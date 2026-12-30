import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'/'LM-UNCERTAINTY-SERIAL-DEPENDENCE-SCOPE-R71.json'
d=json.loads(p.read_text()); s=d['synthetic']; n=s['n']; v=s['marginal_variance']
for r in s['rows']:
    rho=F(r['rho']); q=F(v,n*n)*sum(rho**abs(i-j) for i in range(n) for j in range(n))
    assert q==F(r['variance_mean'])
assert F(s['rows'][0]['variance_mean'])<1<F(s['rows'][2]['variance_mean'])
assert all(s[k] is None for k in ['actual_serial_dependence','actual_measured_uncertainty','actual_coverage_probability'])
print('R71 synthetic serial dependence uncertainty controls pass')
