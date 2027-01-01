import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r272-visibility-hinge-concentration-reciprocal.json').read_text());x=json.loads((p/'2027-01-01-r273-visibility-hinge-normalized-excess-deficit.json').read_text());h=F(r['normalized_concentration']);e=h-1;d=e/h;assert h>1 and e==F(x['normalized_excess']) and d==F(x['deficit'])==1-F(r['reciprocal']) and 0<d<1;assert all(t is None for t in x['limits'].values());print('R273 exact normalized excess and deficit relationship')
