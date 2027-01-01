import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r268-visibility-hinge-normalized-variance-contributions.json').read_text());x=json.loads((p/'2027-01-01-r269-visibility-hinge-variance-share-concentration.json').read_text());s=[F(t['share']) for t in r['variance_shares']];assert len(s)==5 and sum(s)==1 and all(t>0 for t in s);h=sum(t*t for t in s);assert h==F(x['concentration']) and F(x['equal_reference'])==F(1,5) and h-F(1,5)==F(x['excess'])>0;assert all(t is None for t in x['limits'].values());print('R269 exact concentration and strict excess')
