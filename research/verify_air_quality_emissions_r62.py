import json
from pathlib import Path
r=json.loads((Path(__file__).parent/'datasets/LM-AIR-QUALITY-EMISSIONS-SCOPE-R62.json').read_text());s=r['synthetic'];p=r['reported']
assert sum(p['estimated_share_pct'])+p['other_conditional_share_pct']==100
assert s['agriculture_share']*(1-s['assumed_agriculture_reduction_fraction'])==s['conditional_new_agriculture_mass']
assert s['other_combined']+s['conditional_new_agriculture_mass']==s['conditional_new_inventory_total']
assert s['normalized_inventory_mass']-s['conditional_new_inventory_total']==s['conditional_mass_reduction_pct']
assert all(s[k] is None for k in ('actual_local_concentration','actual_health_effect','actual_farm_net_receipts','actual_lifecycle_energy'))
print('R62 estimated national emission shares and independent local exposure held; no actual effect')
