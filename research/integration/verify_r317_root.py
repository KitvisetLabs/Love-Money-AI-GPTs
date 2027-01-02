from itertools import product
from pathlib import Path
import json
h=json.loads(Path('research/datasets/LM-HIST-REL-R394.json').read_text());g=json.loads(Path('research/integration/LM_STRATEGY_G0_R317_FY1991_1992_VINTAGES.json').read_text());s=json.loads(Path('research/integration/scm/2027-01-02-r317-relaxed-margin-contrast.json').read_text())
assert [b-a for a,b in zip(h['row1993'],h['row1994'])]==h['component_delta'] and sum(h['component_delta'][:4])==4839
assert sum(h['bop']['component_movements'])==-4840 and [a+b for a,b in zip(h['component_delta'],h['bop']['component_movements'])]==[0,0,0,-1]
assert h['stock_vs_overall']==4839-4175 and h['numeric_stock_vs_authority_residual']==-1 and h['actual_gold_mass'] is None
assert g['matched199091']==g['matched199091_b'] and [b-a for a,b in zip(g['row199192_1995'],g['row199192_1996'])]==g['vintage_delta']
for n in (g['matched199091'],g['row199192_1995'],g['row199192_1996']): assert n[0]==n[1]+n[2]==n[3]+n[4]+n[5]
tables=[n for n in product(range(2),repeat=8) if sum(n)]
def margins(n):return tuple(n[i]+n[i+k] for k in (1,2,4) for i in range(8) if not i&k)
for p in s['byTotal']:
 T=p['T'];ns=[n for n in tables if sum(n)==T];assert len(ns)==p['tables']
 for c in p['cases']:
  e=c['e'];pairs=common=nonzero=maxd=maxc=0
  for a in ns:
   for b in ns:
    if max(abs(x-y) for x,y in zip(margins(a),margins(b)))>e:continue
    pairs+=1;d=sum(max(0,y-x) for x,y in zip(a,b));maxd=max(maxd,d)
    if any(x==y==0 for x,y in zip(a,b)):common+=1;nonzero+=d>0;maxc=max(maxc,d)
  assert (pairs,common,nonzero,maxd,maxc)==tuple(c[k] for k in ('eligible','commonZero','nonzeroCommon','maxDiff','maxCommon'))
assert s['actual_effect'] is None and len(tables)==s['tables']==255
print('R317 verified',s['totals'])
