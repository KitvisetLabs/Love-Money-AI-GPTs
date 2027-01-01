import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';a,b,c,d=[json.loads((p/f'LM-HIST-REL-R{i}.json').read_text()) for i in (324,326,327,328)]
for i,q in enumerate(d['widths']):
    u=b['unnormalized_outer'][i];v=c['derivatives'][i]['extrema'];wo=F(u['max'])-F(u['min']);we=F(v[1])-F(v[0]);f=we/wo;assert 0<we<wo and (wo,we,f,1-f)==tuple(F(q[t]) for t in ('raw_outer_width','raw_exact_width','raw_fraction_remaining','raw_reduction'))
    assert F(q['normalized_fraction_remaining'])==F(a['widths'][i]['relative_to_r321'][1]) and F(q['normalized_reduction'])==1-F(q['normalized_fraction_remaining'])
assert all(t is None for t in d['limits'].values())
print('R328 exact raw and normalized width reductions')
