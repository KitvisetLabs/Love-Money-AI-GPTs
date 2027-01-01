import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r271-visibility-hinge-effective-variance-fraction.json').read_text());x=json.loads((p/'2027-01-01-r272-visibility-hinge-concentration-reciprocal.json').read_text());h=5*F(r['concentration']);e=1/h;assert h>1 and e==F(r['effective_fraction']) and h==F(x['normalized_concentration']) and e==F(x['reciprocal']);assert all(t is None for t in x['limits'].values());print('R272 exact normalized concentration reciprocal')
