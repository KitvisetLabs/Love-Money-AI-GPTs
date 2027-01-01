import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
x=json.loads((p/'LM-HIST-REL-R310.json').read_text())
rows=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows']
for z,rr in zip(x['rows'],[rows[1:],rows]):
    assert len(rr)==z['n']
    for i,v in enumerate(z['range']):
        lo=[[2*r['displayed'][i]-1,2*r['displayed'][3]+1] for r in rr]
        hi=[[2*r['displayed'][i]+1,2*r['displayed'][3]-1+2*r['residual']] for r in rr]
        assert lo==v['loTerms'] and hi==v['hiTerms']
        for terms,k in [(lo,'min'),(hi,'max')]:
            assert abs(float(sum(F(*a) for a in terms)/len(rr))-v[k])<1e-12
assert all(v is None for v in x['limits'].values())
print('R310 equal organization ratio envelopes, conditional only')
