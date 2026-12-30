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

# Bounded current handoff integrity (no access or inference claim)
import re
h=json.loads((Path(__file__).parent/'integration/owner_cross_disciplinary_handoff_2026-12-30.json').read_text(encoding='utf-8'))
assert h['owner']=='Kanutsanan Pongpanna' and len(h['pins'])==11 and len({p['repo'] for p in h['pins']})==11
assert all(re.fullmatch('[0-9a-f]{40}',p['sha']) and re.fullmatch('[0-9a-f]{40}',p['blob']) for p in h['pins'])
assert len([p for p in h['pins'] if p['branch'].startswith('review PR')])==4
assert h['model_count']==h['exact_full_revisions']+h['abbreviated']+h['unresolved']==32
assert h['model_registries'][0]['blob']==h['model_registries'][1]['blob'] and not h['model_runtime_tested']
print('All 11 direction pins and 32 model metadata entries; no inferred deployment.')
