import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R353.json').read_text());x=json.loads((p/'LM-HIST-REL-R354.json').read_text());u=F(r['complement_share']);lo=F(r['inverse_gap_sum']);d=F(r['share_difference']);assert u+lo==1 and u-lo==d and d*d==F(x['squared_difference']) and u*lo==F(x['product']) and d*d+4*u*lo==1;assert all(t is None for t in x['limits'].values());print('R354 exact difference-square/product identity')
