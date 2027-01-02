import json,itertools,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-02-r295-scm-humidity-mean-positivity-negative-control.json').read_text())
for case in ('unmatched','balanced'):
 t=x[case];a,b=t['A'],t['B'];r=a+b;y=[int(v==50) for v in r];obs=sum(y[4:])-sum(y[:4])
 assert sum(a)/4==sum(b)/4==t['mean_A']==t['mean_B']==50 and sum(y[:4])==t['outcome_A'] and sum(y[4:])==t['outcome_B']
 combos=list(itertools.combinations(range(8),4)); assert len(combos)==70
 def diff(s): return 2*sum(y[i] for i in s)-sum(y)
 def count(s,z): return sum(r[i]==z for i in s)
 valid=[s for s in combos if all(count(s,z)==b.count(z) for z in set(r))]
 tail=sum(diff(s)>=obs for s in combos)
 assert len(valid)==t['conditioned_count']
 if case=='unmatched':
  assert tail==t['global_one_sided_tail']==1 and len(valid)==1 and not any(a.count(z) and b.count(z) for z in set(r)) and t['conditional_contrast'] is None and t['conditional_p'] is None
 else:
  assert tail==t['global_tail_at_zero']==53 and len(valid)==24 and all(diff(s)==0 for s in valid) and all(a.count(z) and b.count(z) for z in set(r))
assert all(v is None for v in x['limits'].values())
print('R295 exact RH-bin overlap negative and balanced control')
