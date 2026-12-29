import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r20.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==27 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==27
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(27))
s=d["synthetic_extension"]
c=F(s["total_cost_dual"],s["total_cost_single"]); g=F(s["gross_ratio"]); q=F(s["single_quality"])
assert c*q/g==F(s["dual_threshold"])==F(38,45)
assert c*q/(g*F(s["dual_quality_case_low"]))==F(19,18)>1
assert c*q/(g*F(s["dual_quality_case_high"]))==F(76,81)<1
assert all(s[k] is None for k in ("actual_dual_accepted_ratio","actual_cost","actual_farm_decision"))
print("R20: 27 exact artifact pins, 11 repositories; joint eligibility cost reversal")
