import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r25.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==29 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==29
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(29))
review=d["review_slices"]
assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[8,9,10,16]
for r in review:
    assert r["status"]=="ahead" and r["commits"]==2 and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; r=F(s["large_area"])/F(s["small_area"]); l=F(s["large_yield"]); b=F(s["small_yield"]); e=F(s["toy_independent_error"])
lo=(l-e)/(b+e); hi=(l+e)/(b-e)
assert [lo,hi]==list(map(F,s["gross_ratio_interval"]))
threshold=lambda y:(r-y)/(y-1)
assert [threshold(hi),threshold(lo)]==list(map(F,s["fixed_area_threshold_interval"]))
assert threshold(l/b)==F(s["nominal_threshold"])
x=F(s["ambiguous_fixed_area_ratio"])
assert (x+r)/(x+1)/hi<1<(x+r)/(x+1)/lo
assert all(s[k] is None for k in ("actual_cost","actual_quality","actual_field_yield"))
print("R25: 29 pins, 11 repositories, 4 review slices; threshold uncertainty")
