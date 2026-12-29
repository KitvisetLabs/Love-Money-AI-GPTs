import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r36.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna" and d["date"]=="2026-12-30"
p=d["pins"]; assert len(p)==24 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==len(p)
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(len(p)))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[6,8,9,9]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; y2,y3,u,e2,e3,tariff,fee=map(F,[s[k] for k in ("unit2_y","unit3_y","yield_uncertainty","unit2_sec","unit3_sec","toy_tariff","toy_fixed_per_hour")])
def cost(y,e): return fee/y+tariff*e
assert y3>u>0 and cost(y2,e2)<cost(y3,e3)
assert cost(y2+u,e2)<cost(y3-u,e3) and cost(y2-u,e2)>cost(y3+u,e3)
assert all(s[k] is None for k in ("actual_tariff","actual_joint_yield","actual_accepted"))
w=d["host"]["wire"]
assert [r["actual_wire_consumed"] for r in w]==[2064,7440]
assert all(r["largest_read"]==16 and r["selected_outputs"]==16 and r["same_output_receipt"] and r["tamper_rejected"] for r in w)
rr=d["host"]["receipt"]
assert len(rr)==5 and [r["result"] for r in rr]==["existing","blocked","blocked","blocked","blocked"] and all(not r["new_release"] for r in rr)
print("R36: 24 pins, 11 repositories, 4 bounded reviews, conditional cost rank and actual host evidence")
