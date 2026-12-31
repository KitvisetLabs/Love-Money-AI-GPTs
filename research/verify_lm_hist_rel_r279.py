from pathlib import Path
from decimal import Decimal as D
import json
p=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R279.json').read_text()); t=p['table']
sub=lambda a,b:[x-y for x,y in zip(a,b)]
assert t['may_july_same'] and t['preliminary_as_of']=='2022-06-02'
for year in ('old','new'):
    for k in ('h1','q2'):
        a=t[k+year];assert a[0]==sum(a[1:4]) and a[0]-a[4]==a[5]
    assert sub(t['h1'+year],t['q2'+year])==t['inferredQ1'+year]
assert sub(t['inferredQ1new'],t['prior_april_q1'])==t['revision']==[10027,-7,2498,7536,10026,1]
assert sub(t['h1new'],t['h1old'])==t['deltaH1']==[27435,3471,13952,10012,-14004,41439]
assert t['categoryResidual']==t['deltaH1'][4]-sum(t['categoryH1'])==-6389
for i in range(7): assert t['gross'][i]-t['loans'][i]==t['netbank'][i] and t['netbank'][i]+t['treasury'][i]==t['combined'][i]
assert t['bankH1']==t['netbank'][-1]-t['netbank'][0]==36721
assert t['treasuryH1']==t['treasury'][-1]-t['treasury'][0]==25556
assert t['bankH1']+t['treasuryH1']==t['h1new'][5]==62277
assert abs(D(str(t['treasuryShare']))-D(25556)/D(62277))<D('0.0000000001')
assert t['combined'][3]-t['combined'][0]==t['inferredQ1new'][5] and t['combined'][-1]-t['combined'][3]==t['q2new'][5]
assert all(x is None for x in t['limits'].values())
print('R279 preliminary same-vintage Q2/H1, header conflict, revisions and stock proxy verified')
