import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r30.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna" and d["date"]=="2026-12-30"
p=d["pins"]; assert len(p)==23 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==23
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(23))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[6,8,9,9]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; r=(F(s["capital_composite_usd"])/F(s["capital_silica_usd"]))/(F(s["november_composite_g_m2"])/F(s["november_silica_g_m2"]))
assert r==F(s["conditional_equal_days_area_cost_ratio_composite_silica"])==F(s["conditional_acceptance_ratio_comp_silica_threshold"])
a,b=map(F,s["toy_silica_acceptance"]); q=F(s["toy_composite_acceptance"])
assert r*a/q>1>r*b/q
assert b<1/r<a
assert all(s[k] is None for k in ("actual_cost","actual_qualified_water","actual_annual_output"))
print("R30: 23 pins, 11 repositories, 4 bounded reviews and conditional annual cost reversal")
