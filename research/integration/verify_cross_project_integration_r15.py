import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r15.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==26 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==26
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(26))
s=d["synthetic_extension"]
a,b,v=s["full_area"],s["active_area"],s["volume_l"]
comp=F(s["comparator_l_per_m2"])
full=F(v,a)/comp
active=F(v,b)/comp
assert full==F(s["full_yield_ratio"]) and active==F(s["active_yield_ratio"])
r=F(s["synthetic_full_cost_ratio"])
rebased=r*F(a,b)
assert rebased==F(s["rebased_active_cost_ratio"])
assert r>full and r<active and rebased>active
assert r/full==rebased/active
assert s["actual_cost_ratio"] is None and s["active_area_assumption_unverified"] is True
print("R15: 26 artifact identities, 11 repositories, exact area-normalization invariant")
