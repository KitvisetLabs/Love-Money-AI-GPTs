import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R339.json').read_text());x=json.loads((p/'LM-HIST-REL-R340.json').read_text());a,b=map(F,r['unweighted_mean']);lo,hi=map(F,x['residual_mean']);assert 0<a<=b<1 and [lo,hi]==[1-b,1-a]==[F(t)/3 for t in r['residual_magnitude_sum']];assert hi-lo==b-a and x['attenuation_mean']==r['unweighted_mean'];assert all(t is None for t in x['limits'].values());print('R340 exact complementary residual mean and invariant width')
