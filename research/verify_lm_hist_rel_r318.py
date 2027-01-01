import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
rows=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'];x=json.loads((p/'LM-HIST-REL-R318.json').read_text())
for q,rr in zip(x['hhi'],[rows[1:],rows]):
    n=len(rr)
    for k,v in enumerate(q['components']):
        a=[r['displayed'][k] for r in rr];total=sum(a);H=F(sum(t*t for t in a),total*total);norm=(n*H-1)/(n-1)
        assert v['component']==k and v['total']==total and F(v['hhi'])==H and F(v['normalized'])==norm and abs(float(H)-v['value'])<1e-12
        assert F(1,n)<=H<=1 and 0<=norm<=1
assert all(v is None for v in x['limits'].values())
print('R318 displayed reporting-organization composition only')
