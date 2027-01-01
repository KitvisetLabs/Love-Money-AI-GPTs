import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R301.json').read_text());r=x['province_rows'];s=x['three_province_sum'];n=x['national_reported']
assert [a['id'] for a in r]==[29,44,49]
assert all(sum(a[k] for a in r)==s[k] for k in ('n','pop','area')) and [sum(a['rev'][i] for a in r) for i in range(4)]==s['rev']
assert (s['n'],s['pop'],s['rev'][3])==(552,3769542,3761906)
for a,b in zip(r+[s,n],x['derived_metrics']):
 v=a['rev'];assert b==dict(per_capita_THB=round(float(F(v[3]*10000,a['pop'])),6),per_org_m=round(float(F(v[3],100*a['n'])),6),own_pct=round(float(F(100*v[0],v[3])),6),subsidy_pct=round(float(F(100*v[2],v[3])),6),residual=sum(v[:3])-v[3])
assert [b['residual'] for b in x['derived_metrics']]==[0,0,0,0,1]
assert all(v is None for v in x['limits'].values());print('R301 DLA geographic ratios not person receipts')
