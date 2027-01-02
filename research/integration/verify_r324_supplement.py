from pathlib import Path
from itertools import combinations
from collections import Counter
import json
z=json.loads(Path('research/integration/scm/2027-01-02-r324-mask-probability.json').read_text());w=json.loads(Path('research/integration/LM_STRATEGY_G4_R324_INDUSTRIAL_WATER_TAXONOMY.json').read_text());x=z['map'];c=Counter(2*sum(x[i] for i in b)-3*sum(x[i] for i in a) for a in combinations(range(4),2) for b in combinations(range(4),3));assert {str(k):v for k,v in c.items()}==z['uniform_independent']['counts'];assert sum(c.values())==24 and c[4]==2 and sum(k*v for k,v in c.items())==0
assert 2*sum(x[i] for i in range(4) if z['directed']['mask_B']>>i&1)-3*sum(x[i] for i in range(4) if z['directed']['mask_A']>>i&1)==4
assert z['actual_effect'] is None and z['not_empirical_p_value']
assert w['classes'][0]['reported_m3_day']*3==w['classes'][0]['diagram_reference_m3_day'] and w['classes'][1]['reported_freshwater_displacement_m3_year']==25000 and w['actual_local_qualified_water'] is None and w['actual_partner'] is None
print('R324 supplemental documentary and probability boundaries verified')
