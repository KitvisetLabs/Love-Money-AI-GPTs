import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r16.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==30 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==30
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(30))
s=d["synthetic_extension"]; r=s["reuse_l"]; lo,hi=s["daily_generation_bounds_l"]
possible=(r+hi-1)//hi
guaranteed=(r+lo-1)//lo
assert possible==s["minimum_possible_days"]==32
assert guaranteed==s["minimum_guaranteed_days"]==42
assert 31*hi<r<=32*hi and 41*lo<r<=42*lo
x=s["days_40"]; a,b=x["volume_bounds_l"]
assert (a,b)==(40*lo,40*hi) and a<r<=b
assert list(map(F,x["possible_reuse_fraction"]))==[F(r,b),F(1)]
assert x["always_sufficient"] is False
assert all(s[k] is None for k in ["actual_days","actual_annual_generation","actual_utilization"])
print("R16: 30 artifact identities, 11 repositories, exact conditional operating-day and utilization bounds")
