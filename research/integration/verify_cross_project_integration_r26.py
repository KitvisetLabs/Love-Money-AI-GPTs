import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r26.json").read_text(encoding="utf-8"))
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
s=d["synthetic_extension"]; x=F(s["toy_fixed_to_material_ratio"]); r=F(s["high_cover"])/F(s["low_cover"]); c=(x+r)/(x+1)
a=F(s["lower_gross_ml"]); b=F(s["higher_gross_ml"]); e=F(s["hypothetical_independent_spread_ml"])
assert c==F(s["relative_cost"])
assert c/(b/a)==F(s["nominal_relative_q_threshold"])
lo,hi=c/((b+e)/(a-e)),c/((b-e)/(a+e))
assert [lo,hi]==list(map(F,s["relative_q_threshold_interval"]))
assert lo<1<hi and F(98,100)<c/(b/a)<1
assert all(s[k] is None for k in ("actual_cost","actual_quality","actual_field_yield"))
print("R26: 29 exact pins, 11 repositories, 4 review slices; accepted-cost reversals")
