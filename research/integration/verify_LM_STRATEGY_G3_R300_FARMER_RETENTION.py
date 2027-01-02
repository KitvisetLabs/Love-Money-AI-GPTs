import json
from pathlib import Path
r=json.loads(Path('research/integration/LM_STRATEGY_G3_R300_FARMER_RETENTION.json').read_text());g=r['giz_model_THB_rai_season'];assert [a+b-c for a,b,c in zip(g['rice_revenue'],g['straw_revenue'],g['cost'])]==g['profit']
assert g['profit'][1]-g['profit'][0]==-100 and g['cost'][1]-g['cost'][0]==g['tie_straw_revenue']==600
assert 8100+500-g['executive_cost']-g['executive_profit']==1
x=r['oae_interview'];a,b,c=x['reported_grower_margin_THB_rai'];assert b-a==2908 and c-b==10193 and x['collector_no_advance_contract']==x['collector_n']==20
assert all(v is None for v in r['voluntary_template'].values()) and r['local_accepted_endpoint'] is None and not r['actual_contact']
print('R300 farmer retention modeled tie and independent source scopes passed')
