import json
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'research/datasets/LM-UNCERTAINTY-COVARIANCE-SCOPE-R69.json').read_text());s=r['synthetic'];a=s['uA'];b=s['uB']
for x in s['rows']:
 assert x['variance']==a*a+b*b+2*x['rho']*a*b==x['combined_u']**2
 assert x['expanded_u']==s['coverage_factor']*x['combined_u']
assert all(s[k] is None for k in ('actual_correlation','actual_measured_uncertainty','actual_coverage_probability'))
c=json.loads((root/'datasets/chatgpt-context-summary/coverage-audit-r69.json').read_text());assert c['combined_records']==59 and c['new_records']==0 and not c['complete_account_export'] and c['unconsumed_cursors']==17
print('R69 covariance scope and screened coverage controls passed')
