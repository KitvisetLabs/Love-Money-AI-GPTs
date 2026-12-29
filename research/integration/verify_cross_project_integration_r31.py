import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r31.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna" and d["date"]=="2026-12-30"
p=d["pins"]; assert len(p)==25 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==len(p)
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(len(p)))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[6,8,9,9]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; h,a,m,e,q,Q=map(F,[s["reported_peak_highlight"],s["reported_peak_abstract"],s["annual_modeled"],s["rounding_half_unit"],s["toy_peak_accepted_fraction"],s["toy_annual_accepted_fraction"]])
assert 0<e<h<a<m and 0<q<=1 and Q==1
assert ((h+e)/q)/((m-e)/Q)<1<((a-e)/q)/((m+e)/Q)
assert all(s[k] is None for k in ("actual_cost","actual_qualified_water","actual_annual_output"))
print("R31: 25 pins, eleven repositories, four bounded reviews, conditional accepted-cost reversal")
