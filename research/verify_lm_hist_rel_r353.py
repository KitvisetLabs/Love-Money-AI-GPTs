import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R352.json').read_text());x=json.loads((p/'LM-HIST-REL-R353.json').read_text());u=F(r['complement_share']);lo=F(r['inverse_gap_sum']);assert u+lo==1 and 0<lo<u<1 and u-lo==F(x['share_difference'])==-F(r['asymmetry']);assert all(t is None for t in x['limits'].values());print('R353 exact complementary difference identity')
