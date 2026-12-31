import json,pathlib
from decimal import Decimal as D
p=json.loads((pathlib.Path(__file__).parent/'datasets/LM-HIST-REL-R274.json').read_text(),parse_float=D);t=p['table'];c=t['stock_components'];a,b,d=t['printed_total']
assert [sum(r) for r in c]==[a,b,d]==[14397,21384,28275]
assert [c[2][i]-c[0][i] for i in range(5)]==t['stock_component_deltas'] and sum(t['stock_component_deltas'])==d-a==13878
assert c[2][2]-c[0][2]==t['bank_delta']==12206
assert [round(D(r[2])/D(n)*100,6) for r,n in zip(c,[a,b,d])]==[D('35.173995'),D('51.094276'),D('61.078691')]
assert round(D(t['bank_delta'])/D(t['total_delta'])*100,6)==D('87.952154')
assert all(x is None for x in t['limits'].values()) and len(p['lane_status'])==8
print('R274 historical lender-component stocks and scope verified')
