import json,copy
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-MONETARY-SCOPE-R48.json').read_text(encoding='utf-8'))
def apply(s,delta):
    t=copy.deepcopy(s)
    for k,v in delta.items():
        for field,amount in v.items():t[k][field]+=amount
    for x in t.values():
        if min(x['reserves'],x['loans'],x['deposits'])<0 or x['reserves']+x['loans']!=x['deposits']+x['equity']:raise ValueError('identity or balance')
    return t
def total(s):return {k:sum(x[k] for x in s.values()) for k in s['A']}
s=d['initial'];a=[dict(name='initial',state=s,total=total(s))]
for step in d['steps']:
    s=apply(s,step['delta']);a.append(dict(name=step['name'],state=s,total=total(s)))
assert a==d['actual_v8']
assert [x['total']['reserves'] for x in a]==[250]*4 and [x['total']['deposits'] for x in a]==[180,280,280,240]
assert [x['total']['loans'] for x in a]==[0,100,100,60]
for n in d['negative_v8']:
    try:apply(s,n['delta'])
    except ValueError:assert n['rejected']
    else:raise AssertionError(n['name'])
i=d['synthetic_interest'];assert i['asset_side']*i['rate_shift_bp']/10000==i['net_saver_interest_delta']==-i['net_borrower_interest_delta']
assert d['boundaries']['actual_inequality_change'] is None and d['boundaries']['real_transactions']==0
print('R48: exact double-entry toy states and two adverse controls match V8; no real bank or inequality claims.')
