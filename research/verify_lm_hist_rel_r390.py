import json
from pathlib import Path
x=json.loads(Path('research/datasets/LM-HIST-REL-R390.json').read_text());a,b=x['row1989'],x['row1990'];assert b==x['comparator_1990'] and sum(b[:-1])==b[-1]==14273
assert [v-u for u,v in zip(a,b)]==x['component_delta'] and b[-1]-a[-1]==3765
p=x['bop_1990'];assert -p['monetary_authorities']-p['valuation_changes']==p['overall_balance']==3785 and 3765-3785==-20
assert x['commercial_bank_net'] is x['actual_reconciled_flow'] is x['actual_gold_mass'] is None
print('R390 matching stocks and separate BOP scope verified')
