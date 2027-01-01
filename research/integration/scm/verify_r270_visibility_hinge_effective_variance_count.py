import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r269-visibility-hinge-variance-share-concentration.json').read_text());x=json.loads((p/'2027-01-01-r270-visibility-hinge-effective-variance-count.json').read_text());s=[F(t['share']) for t in r['variance_shares']];h=sum(t*t for t in s);assert len(s)==5 and sum(s)==1 and h==F(r['concentration']);e=1/h;assert e==F(x['effective_count']) and 5-e==F(x['gap_to_equal_count'])>0;assert all(t is None for t in x['limits'].values());print('R270 exact effective variance count and gap')
