import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R302.json').read_text());r=x['rows'];t=x['total']
assert [a['id'] for a in r]==[24,110,111,112,113,114]
assert all(sum(a[k] for a in r)==t[k] for k in ('area','pop')) and [sum(a['r'][i] for a in r) for i in range(4)]==t['r']
assert (t['area'],t['pop'],t['r'])==(24200,31310,[660,13157,16805,30621])
assert [sum(a['r'][:3])-a['r'][3] for a in r]==x['residual']==[0,1,0,0,0,0]
assert all(abs(float(F(a['r'][3]*10000,a['pop']))-b)<1e-9 for a,b in zip(r,x['perPop']))
assert abs(float(F(4351*100,30621))-x['banDuShare'])<1e-9 and abs(float(F(30621*10000,31310))-x['sumPerPop'])<1e-9
assert all(v is None for v in x['limits'].values());print('R302 six Na Pho labels, denominator and rounding only')
