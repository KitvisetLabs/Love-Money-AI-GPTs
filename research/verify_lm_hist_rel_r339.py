import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R338.json').read_text());x=json.loads((p/'LM-HIST-REL-R339.json').read_text());a,b=map(F,r['descriptive_sum']);assert 0<a<=b<3;assert [a/3,b/3]==list(map(F,x['unweighted_mean'])) and [3-b,3-a]==list(map(F,x['residual_magnitude_sum']));assert all(t is None for t in x['limits'].values());print('R339 exact descriptive mean and residual magnitude sum')
