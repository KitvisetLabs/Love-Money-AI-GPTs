"""Independent R07 artifact metadata and synthetic interval checks."""
import json, re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r07.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==21 and len({x["repository"] for x in p})==11
assert set(i for g in d["groups"] for i in g["indices"])==set(range(21))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
def classify(lo,hi):
    if lo is None or hi is None: return "hold"
    assert lo<=hi
    if lo>0: return "positive"
    if hi<0: return "negative"
    if lo==hi==0: return "tie"
    return "hold"
kc=[3220*F(5,10)-2900*F(6,10),3220*F(6,10)-2900*F(6,10)]
assert kc==s["kc_delta_interval"]==[-130,192]
assert classify(*kc)==s["kc_ranking"]=="hold"
fresh=F(8,10)/F(2149,10000); hay=F(25,10)/F(8852,10000)
cost=[hay/F(8,10),hay/F(7,10)]
delta=[x-fresh for x in cost]
assert all(abs(float(a)-b)<1e-12 for a,b in zip(delta,s["pg_hay_minus_fresh_interval"]))
assert classify(*delta)==s["pg_ranking"]=="hold"
assert classify(1,2)=="positive" and classify(-2,-1)=="negative" and classify(0,0)=="tie"
assert classify(None,1)=="hold" and classify(-1,0)=="hold"
print("R07: 21 exact pin metadata records, 11 repos; robust ranking and negative interval controls passed.")
