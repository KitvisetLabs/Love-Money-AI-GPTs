import json
from pathlib import Path
from fractions import Fraction as F
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R348.json').read_text());x=json.loads((p/'LM-HIST-REL-R349.json').read_text());a=F(r['asymmetry']);lo=(1+a)/2;hi=(1-a)/2;assert 0<lo<hi<1 and lo+hi==1;assert (lo,hi)==(F(x['lower_gap_share']),F(x['upper_gap_share']));s=sorted(F(t['share']) for t in r['shares']);assert (s[1]-s[0])/(s[2]-s[0])==lo and (s[2]-s[1])/(s[2]-s[0])==hi;assert all(t is None for t in x['limits'].values());print('R349 exact adjacent gap fractions')
