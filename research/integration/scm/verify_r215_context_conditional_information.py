import json,math
from collections import Counter
from pathlib import Path
x=json.loads((Path(__file__).parent/'2027-01-01-r215-context-conditional-information.json').read_text());r=x['toy']['rows']
def h(keys):
 c=Counter(tuple(row[k] for k in keys) for row in r);n=len(r)
 return -sum(v/n*math.log2(v/n) for v in c.values())
def i(a,b): return h(a)+h(b)-h(a+b)
v={'M_Y':i(['M'],['Y']),'M_Y_given_T':h(['M','T'])+h(['Y','T'])-h(['T'])-h(['M','Y','T']),'M_Y_T':i(['M'],['Y','T']),'M_Y_Z':i(['M'],['Y','Z']),'M_T':i(['M'],['T'])}
assert len(r)==8 and all(row['Y']==row['M']^row['T'] for row in r)
assert v==x['toy']['information_bits'] and all(v is None for v in x['limits'].values())
print('R215 context only in stipulated abstract joint distribution')
