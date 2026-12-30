import json
from pathlib import Path
p=Path(__file__).parent/'datasets/LM-INSTITUTIONAL-CAPACITY-R57.json'
r=json.loads(p.read_text());s=r['synthetic'];a=s['approved_by_category']
for name in ('A','B'):
 b=s['outturn_'+name]; ratio=sum(b)/sum(a); dev=sum(abs(v*ratio-w) for v,w in zip(a,b))/sum(b)
 assert ratio==s['aggregate_ratio_'+name] and dev==s['composition_absolute_deviation_'+name]
assert s['composition_absolute_deviation_A']!=s['composition_absolute_deviation_B']
assert s['actual_service_outcomes'] is None and s['actual_perception_index'] is None
print('equal aggregate expenditure, unequal category deviations; actual delivery and perception held')
