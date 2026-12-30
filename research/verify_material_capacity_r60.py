import json
from fractions import Fraction as F
from pathlib import Path
d=json.loads((Path(__file__).parent/'datasets/LM-MATERIAL-QUALIFICATION-CAPACITY-R60.json').read_text());s=d['synthetic'];a=d['dataset_audit']
assert a['new_records']==0 and a['screened_records']==57 and not a['raw_publication'] and not a['training_rights']
assert s['capacity_base']*F(s['utilization_base'])==s['output_base']
assert [s['capacity_future']*F(x) for x in s['future_utilization_cases']]==s['conditional_outputs']
assert s['conditional_outputs'][0]==s['output_base'] and s['conditional_outputs'][2]>s['output_base']
assert all(s[k] is None for k in ('actual_future_output','actual_material_qualification','actual_biomass_cost','actual_farmer_net_receipts'))
print('R60 capacity versus output and qualification held; no new screened record')
