import json
from pathlib import Path
from fractions import Fraction
d=json.loads((Path(__file__).parent/'datasets/LM-TYPED-EVENT-R47.json').read_text(encoding='utf-8'))
def run(rows):
    m={}
    for x in rows:
        k=(x['event'],x['commodity'],x['unit'])
        t=m.setdefault(k,dict(event=k[0],commodity=k[1],unit=k[2],stage_values={},mentions=0))
        t['mentions']+=1
        assert str(Fraction(x['amount']))==x['amount'] and Fraction(x['amount'])>=0
        a=t['stage_values'].setdefault(x['stage'],[])
        if x['amount'] not in a:a.append(x['amount'])
    out=[]
    for k,t in sorted(m.items()):
        s=t['stage_values']
        for a in s.values():a.sort()
        conflict=any(len(a)>1 for a in s.values())
        o=s.get('order',[None])[0];r=s.get('linked_receipt_statement',[None])[0]
        status='held_stage_conflict' if conflict else ('linked_receipt_same_amount' if o==r else 'held_amount_mismatch') if o and r else 'order_unconfirmed' if o else 'receipt_statement_only' if s.get('receipt_stated') or r else 'context_only'
        out.append(dict(t,status=status,physical_settlement=None))
    return out
assert len(d['cases'])==7
for c in d['cases']:assert run(c['rows'])==c['actual_v8']
cases={c['id']:c['actual_v8'] for c in d['cases']}
assert [x['status'] for x in cases['S1-mixed']]==['linked_receipt_same_amount','order_unconfirmed']
assert cases['S2-receipt-only'][0]['status']=='receipt_statement_only'
assert [x['status'] for x in cases['S3-conflict-isolation']]==['held_stage_conflict','linked_receipt_same_amount']
assert cases['S4-mismatch'][0]['status']=='held_amount_mismatch'
assert len(cases['P517'])==2 and {x['status'] for x in cases['P517']}=={'receipt_statement_only','context_only'}
assert len(cases['P516'])==2 and {x['unit'] for x in cases['P516']}=={'artaba','choinix'}
assert len(cases['P4887'])==2 and {x['status'] for x in cases['P4887']}=={'context_only','order_unconfirmed'}
assert all(x['physical_settlement'] is None for c in cases.values() for x in c)
assert not d['boundaries']['held_out_claim'] and d['boundaries']['cross_unit_total'] is None
print('R47 typed event: seven V8 fixture outcomes replayed in Python; no cross-unit total, no physical settlement.')
