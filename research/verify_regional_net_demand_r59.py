import json
from fractions import Fraction as F
from pathlib import Path
r=json.loads((Path(__file__).parent/'datasets/LM-REGIONAL-NET-DEMAND-R59.json').read_text());s=r['synthetic'];a=r['dataset_audit']
assert a['new_records']==0 and a['screened_records']==57 and not a['raw_publication'] and not a['training_rights']
n=s['new_final_sales']-s['displaced_prior_sales']; assert n==s['net_final_demand']
A=[[F(v) for v in row] for row in s['A']]; x=[F(v) for v in s['output']]
assert all(x[i]-sum(A[i][j]*x[j] for j in range(2))==[n,0][i] for i in range(2))
assert sum(x)==F(s['gross_sum'])
va=sum(F(v)*z for v,z in zip(s['local_value_added'],x)); im=sum(F(v)*z for v,z in zip(s['imports'],x))
assert va==F(s['local_value_added_total']) and im==F(s['import_input_total']) and va+im==n and sum(x)>n>va
assert all(s[k] is None for k in ('actual_local_net_demand','actual_multipliers','actual_employment'))
print('R59 exact toy separates net demand, gross output, value added and imports; no actual local evidence')
