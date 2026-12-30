import json,math
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-BOT-MONETARY-SCOPE-R49.json').read_text(encoding='utf-8'))
assert len(d['rows'])==6 and all(s['unit']=='million THB' for s in d['sources'])
for x,y in zip(d['rows'],d['actual_v8']):
    assert x['period']==y['period'] and math.isclose(x['broad']/x['base'],y['broad_to_base'])
    assert x['broad']-x['narrow']-x['quasi']==y['broad_residual']
    assert x['narrow']-x['outside_currency']-x['transferable']==y['narrow_residual']
    assert x['base']-x['circulation']-x['odc_deposit']-x['private_deposit']==y['base_residual']
    assert all(abs(y[k])<=1 for k in ('broad_residual','narrow_residual','base_residual'))
a,b,c=d['rows'][:3]
assert a['broad']-b['broad']==41864 and a['base']-b['base']==178770
assert b['broad']-c['broad']==314993 and b['base']-c['base']==-53522
assert len({round(r['broad_to_base'],3) for r in d['actual_v8']})>1
for x in d['loan_deposit_oct_p']:assert math.isclose(100*x['credit']/x['deposit'],x['computed_pct']) and round(x['computed_pct'],2)==x['published']
for x in d['observed_broad_money_vintages']:assert x['later']-x['earlier']==x['delta']
assert d['boundaries']['causal_effect'] is None and d['boundaries']['household_distribution'] is None
print('R49: six dated Thai monthly aggregate observations, identity residuals, vintage differences and denominator-specific ratios verified.')
