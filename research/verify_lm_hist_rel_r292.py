import json,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R292.json').read_text());t=x['table'];d=x['derived'];n=t['universe']
for name,stat in zip(['timely','unmodified','revision','modified'],d['mean_stats']):
 a=t[name];assert math.isclose(stat['mean'],sum(a)/4) and math.isclose(stat['meanRate'],sum(v/z for v,z in zip(a,n))/4*100) and math.isclose(stat['pooled'],sum(a)/sum(n)*100)
assert sum(d['added_coverage'])==149 and d['national_local_residual']==8224-7843==8218-7837==381
assert all(v[0]==v[1]+v[2] for v in d['province'].values())
assert all(v is None for v in x['limits'].values());print('R292 source scope and distinct means verified')
