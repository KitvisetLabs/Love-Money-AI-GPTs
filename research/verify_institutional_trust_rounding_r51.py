import json
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-INSTITUTIONAL-TRUST-ROUNDING-R51.json').read_text())
assert len(d['rows'])==7
for x in d['rows']:
 c=x['last']-x['first'];assert x['display_change']==c and x['conditional_rounding_change_interval']==[c-2,c+2]
 assert x['sign']==('positive' if c-2>0 else 'negative' if c+2<0 else 'indeterminate')
assert [x['sign'] for x in d['rows']]==['positive','positive','indeterminate','positive','negative','indeterminate','indeterminate']
p=d['composition_hypothesis'];assert p['conditional_extra_group_voice_gap']==39.75 and p['conditional_extra_group_gap_interval']==[24.25,55.25] and p['actual_extra_country_estimate'] is None
assert all(d[k] is None for k in ['actual_sampling_interval','actual_causal_effect','actual_individual_transition'])
print('R51 conservative display scope and composition sensitivity passed; no empirical sampling interval.')
