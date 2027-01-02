import json
from pathlib import Path
from decimal import Decimal as D
x=json.loads(Path('research/datasets/LM-HIST-REL-R388.json').read_text());a,b=x['row1987'],x['row1988'];assert b[-1]-sum(b[:-1])==91 and b[-1]-a[-1]==1901
v=D(x['sdr_holdings_units'])*D(x['usd_per_sdr']);assert v==D(x['converted_holdings_usd']) and round(v/D(1000000))==61
assert x['sdr_holdings_units']!=x['sdr_allocations_units'] and x['actual_transaction'] is x['actual_gold_mass'] is None
print('R388 SDR conversion and unresolved component gap verified')
