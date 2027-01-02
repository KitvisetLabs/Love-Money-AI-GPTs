import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R368.json').read_text());a,b=x['first'],x['later']
def v(t): return dict(closure=t['trade']+t['services']+t['transfers']+t['capital']+t['errors']+t['reserves'],transfer_residual=t['transfers']-t['private_transfers']-t['government_transfers'],service_residual=t['services']-t['service_receipts']+t['service_payments'],capital_residual=t['capital']-t['private_capital']-t['public_capital'])
assert v(a)==x['first_derived'] and v(b)==x['later_derived'] and all(z==0 for z in [*v(a).values(),*v(b).values()])
d={k:b[k]-a[k] for k in a};assert d==x['edition_delta'] and d['services']==d['service_receipts']==-1 and d['private_transfers']==d['transfers']==4225 and d['public_capital']==d['other_public_capital']==d['capital']==-201 and d['errors']==-4023 and d['reserves']==d['trade']==0
assert all(t is None for t in x['limits'].values())
print('R368 edition comparison and closures')
