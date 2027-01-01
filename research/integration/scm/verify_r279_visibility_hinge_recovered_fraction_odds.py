import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r278-visibility-hinge-recovered-deficit-fraction.json').read_text());x=json.loads((p/'2027-01-01-r279-visibility-hinge-recovered-fraction-odds.json').read_text());e=F(r['recovered_fraction']);d=F(r['deficit_recovered']);assert e+d==1 and e>0 and d>0 and e/d==F(r['reciprocal_odds'])==F(x['recovered_ratio']);assert all(t is None for t in x['limits'].values());print('R279 recovered fraction odds identity')
