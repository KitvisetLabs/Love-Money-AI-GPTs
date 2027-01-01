import json,math
from pathlib import Path
x=json.loads((Path(__file__).parent/'datasets/LM-HIST-REL-R291.json').read_text());t=x['table'];d=x['derived']
n=t['universe'][-1];m=t['opinion_total'][-1]
assert n==7802+35+6==7843 and m==7570+235+2+30==5709+2128==7373+464==7837
for i in range(4):
 assert t['unmodified'][i]+t['qualified'][i]+t['adverse'][i]+t['disclaimer'][i]==t['opinion_total'][i]
 assert t['revision_or_incomplete'][i]+t['no_revision_or_incomplete'][i]==t['opinion_total'][i]
assert d['missing']==n-m==6 and d['revision_delta_67_to_68']==5709-5237==472 and d['unmodified_delta_67_to_68']==7570-7552==18
for k,v,den in [('revision_pct_universe',5709,n),('revision_pct_audited',5709,m),('unmodified_pct_universe',7570,n),('unmodified_pct_audited',7570,m)]: assert math.isclose(d[k],100*v/den)
assert d['conditional_overlap_bounds']==[max(0,5709+7570-m),min(5709,7570)]==[5442,5709]
assert sum(t['dla_2025_12_16'][:-1])==7842 and d['dla_minus_sao_universe']==7842-n==-1
assert all(v is None for v in x['limits'].values())
print('R291 audit denominator and conditional overlap; actual matched cohort unknown')
