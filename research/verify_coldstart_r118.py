import json
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-COLDSTART-R118.json').read_text(encoding='utf-8'))
def run(rows):
    o={}; r={}; conflict=False
    for x in rows:
        t=o if x['stage']=='order' else r if x['stage']=='independent_delivery_receipt' else None
        if t is None: continue
        k=(x['event'],x['commodity'],x['unit'])
        if k in t and t[k]!=x['amount']: conflict=True
        t[k]=x['amount']
    naive=sum(x['amount'] for x in rows)
    if conflict: return dict(orders=None,documented_delivery=None,naive=naive,status='hold')
    orders=sum(o.values())
    valid=bool(o) and all(r.get(k)==a for k,a in o.items())
    return dict(orders=orders,documented_delivery=orders if valid else None,naive=naive,status='documented' if valid else 'unconfirmed')
assert len(d['cases'])==6 and len(d['v8_actual'])==6
for c,actual in zip(d['cases'],d['v8_actual']):
    assert run(c['rows'])==c['expected']==actual['observed'] and actual['pass']
assert d['cases'][0]['source_class']=='source_annotated'
assert all(c['source_class']=='synthetic' for c in d['cases'][1:])
print('R118: source-annotated order plus five synthetic event-scope controls passed; no external delivery claim.')
