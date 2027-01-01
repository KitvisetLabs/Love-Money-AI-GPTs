import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent;r=json.loads((p/'2027-01-01-r259-visibility-hinge-mean-reachability.json').read_text());x=json.loads((p/'2027-01-01-r262-visibility-hinge-pairwise-intersection.json').read_text());iv=[list(map(F,t['open_interval'])) for t in r['reachable_mean_intervals'] if t['open_interval'] is not None];m=[[max(F(0),min(b,d)-max(a,c)) for c,d in iv] for a,b in iv];assert x['k_order']==[1,2,3,4,5] and m==[list(map(F,t)) for t in x['pair_intersection_measure']];assert all(m[i][j]==m[j][i] and 0<m[i][j]<=F(1,2) for i in range(5) for j in range(5)) and all(m[i][i]==F(1,2) for i in range(5));assert all(t is None for t in x['limits'].values());print('R262 exact symmetric pairwise intersection length matrix')
