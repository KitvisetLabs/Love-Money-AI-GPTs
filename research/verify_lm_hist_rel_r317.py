import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets'
o=json.loads((p/'LM-HIST-REL-R316.json').read_text());x=json.loads((p/'LM-HIST-REL-R317.json').read_text())
a=o['difference']
for i,v in enumerate(x['sum_constraint']):
    others=[q for j,q in enumerate(a) if j!=i];lo=-sum(F(q['max']) for q in others);hi=-sum(F(q['min']) for q in others);L=F(a[i]['min']);U=F(a[i]['max'])
    assert list(map(F,v['sum_implied']))==[lo,hi] and list(map(F,v['intersection']))==[max(lo,L),min(hi,U)]==[L,U] and not v['strict']
lo=sum(F(q['min']) for q in a);hi=sum(F(q['max']) for q in a)
assert lo==F(x['sum_box']['sum_lower'])<0<hi==F(x['sum_box']['sum_upper'])
assert all(v is None for v in x['limits'].values())
print('R317 marginal outer box survives necessary zero-sum constraint, no joint exact claim')
