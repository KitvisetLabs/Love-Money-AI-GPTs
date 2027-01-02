import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R370.json').read_text());a,b=x['first'],x['later']
def v(t): return dict(closure=t['trade']+t['services']+t['transfers']+t['capital']+t['errors']+t['reserves'],capital_residual=t['capital']-t['private_capital']-t['public_capital'],private_capital_residual=t['private_capital']-t['direct']-t['medium_long']-t['other'])
assert v(a)==x['first_derived'] and v(b)==x['later_derived'] and all(z==0 for z in [*v(a).values(),*v(b).values()])
d={k:b[k]-a[k] for k in a};assert d==x['edition_delta'] and d['capital']==d['private_capital']==d['direct']+d['medium_long']==161 and d['errors']==-161 and all(d[k]==0 for k in ('trade','services','transfers','reserves','public_capital','other'))
assert all(z is None for z in x['limits'].values())
print('R370 third historical vintage, closure')
