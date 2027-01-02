import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R369.json').read_text());a,b=x['first'],x['later']
def v(t): return dict(closure=t['trade']+t['services']+t['transfers']+t['capital']+t['errors']+t['reserves'],trade_residual=t['trade']-t['exports']+t['imports'],transfer_residual=t['transfers']-t['private_transfers']-t['government_transfers'],service_residual=t['services']-t['service_receipts']+t['service_payments'],capital_residual=t['capital']-t['private_capital']-t['public_capital'],private_capital_residual=t['private_capital']-t['direct_investment']-t['medium_long_private']-t['other_private'])
assert v(a)==x['first_derived'] and v(b)==x['later_derived'] and all(z==0 for z in [*v(a).values(),*v(b).values()])
d={k:b[k]-a[k] for k in a};assert d==x['edition_delta'] and d['trade']==d['exports']-d['imports']==-3893 and d['services']==75 and d['transfers']==d['private_transfers']==15805 and d['capital']==d['private_capital']==d['medium_long_private']+d['other_private']==8460 and d['errors']==-20447 and d['reserves']==0
assert all(z is None for z in x['limits'].values())
print('R369 historical printed account decomposition')
