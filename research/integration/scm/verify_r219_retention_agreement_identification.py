import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'2027-01-01-r219-retention-agreement-identification.json').read_text())
for r in x['toy']['rows']:
 a,b,c,d=r['retained'];n=sum(r['retained']);q=F(a+d,n);m=F(r['mass'])
 assert n==8 and q==F(r['q']) and F(a*d,b*c)==F(r['retained_odds_ratio'])
 possible=[(F(a+d)+k)/16 for k in range(9)]
 assert list(map(F,r['population_agreement']))==[min(possible),max(possible)]==[m*q,m*q+1-m] and F(1,2) in possible
assert all(v is None for v in x['limits'].values());print('R219 agreement bounds under unknown retention, no actual observation')
