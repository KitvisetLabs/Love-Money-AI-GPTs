"""R10 offline provenance and conditional two-year weight / scalarization checks."""
import json,re,itertools
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r10.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==27 and len({x["repository"] for x in p})==11
assert {i for g in d["groups"] for i in g["indices"]}==set(range(27))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
def weight_range(r):
    vals=[]
    for a,b,c in itertools.product([F(-1,2),F(1,2)],repeat=3):
        v1,v2,m=F(r["fresh1"])+a,F(r["fresh2"])+b,F(r["fresh_printed"])+c
        assert v1!=v2
        vals.append((m-v2)/(v1-v2))
    return min(vals),max(vals)
a,b=map(weight_range,s["pg_rows"])
assert a==(F(112,343),F(114,343)) and b==(F(402,950),F(404,950))
assert a[1]<b[0] and not s["common_weight_exists"]
for r,t in zip((a,b),s["year1_weight_intervals"]):
    assert all(abs(float(q)-v)<1e-12 for q,v in zip(r,t))
# Positive control: same two-year weight is admissible for two different sequences.
assert weight_range(dict(fresh1=100,fresh2=0,fresh_printed=50))[0]<=F(1,2)
assert weight_range(dict(fresh1=200,fresh2=100,fresh_printed=150))[1]>=F(1,2)
cost=F(str(s["rail_50pct_expense"]))-F(str(s["bus_expense"]))
saved=F(str(s["bus_minutes"]))-F(str(s["rail_50pct_minutes"]))
v=cost/saved
assert v==F(177,190) and abs(float(v)-s["conditional_break_even_currency_per_minute"])<1e-12
assert cost-F(1,2)*saved>0 and cost-F(1)*saved<0
assert s["actual_local_market"] is None and s["actual_transport_utility"] is None
print("R10: 27 pin records, 11 projects, 4 groups; shared weight and scalarization controls passed.")
