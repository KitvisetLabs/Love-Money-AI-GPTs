import json
from pathlib import Path
from fractions import Fraction as F
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R300.json').read_text());a=x['class_rows'];g=x['first_three_reported'];n=x['national_reported'];r=x['residual'];d=x['derived']
assert len(a)==5 and len(g)==len(n)==4 and all(len(z)==6 for z in n)
assert [[sum(c[i][j] for c in a)-n[i][j] for j in range(6)] for i in range(4)]==r['class_sum_minus_national']
assert [[sum(c[i][j] for c in a[:3])-g[i][j] for j in range(6)] for i in range(4)]==r['first_three_sum_minus_reported']
assert [[sum(c[i][j] for i in range(3))-c[3][j] for j in range(6)] for c in a]==r['within_class']
assert all(abs(v)<=1 for grid in r.values() for row in grid for v in row)
ch=[[k[5]-k[4] for k in c] for c in a];assert ch==d['change_by_class'];s=[k[2] for k in ch];assert s==d['subsidy_change_by_class'] and sum(s)==4619891
assert n[2][5]-n[2][4]==d['national']==4619892 and sum(s)-d['national']==r['class_sum_minus_national'][2][5]-r['class_sum_minus_national'][2][4]==-1
assert [round(float(F(100*k,d['national'])),6) for k in s]==d['contribution_percent']
assert [k[5]-k[4] for k in g]==d['first3_change'] and [sum(k[i] for k in ch[:3]) for i in range(4)]==d['first3_change_from_individual']
assert round(float(F(100*d['first3_change'][3],n[3][5]-n[3][4])),6)==d['first3_share']
assert all(v is None for v in x['limits'].values());print('R300 full cross-tab source and displayed rounding reconciled only')
