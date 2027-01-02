import json
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets'/'LM-HIST-REL-R367.json').read_text())
a,b=x['first'],x['later']
def derive(t):
    tr=t['exports']-t['imports']-t['nonmonetary_gold_imports']
    p=t['trade']+t['services']+t['transfers']+t['capital']+t['errors']+t['reserves']
    return dict(trade_components=tr,printed_trade_residual=t['trade']-tr,printed_closure=p,component_closure=p+tr-t['trade'],capital_component_residual=t['capital']-t['private_capital']-t['public_capital'])
v,w=derive(a),derive(b)
assert v==x['first_derived'] and w==x['later_derived']
assert v['printed_trade_residual']==v['printed_closure']==-500 and v['component_closure']==w['printed_closure']==w['component_closure']==0
d={k:b[k]-a[k] for k in a}
assert d==x['edition_delta'] and d['trade']==441 and d['exports']==-59 and d['trade']-d['exports']==500
assert d['private_capital']+d['public_capital']==d['capital']==-31 and d['errors']==90 and d['reserves']==d['nonmonetary_gold_imports']==0
assert all(t is None for t in x['limits'].values())
print('R367 printed versus component closure; intact source discrepancy')
