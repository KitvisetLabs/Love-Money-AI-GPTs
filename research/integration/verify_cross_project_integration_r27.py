import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r27.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]; assert len(p)==18 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==18
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(18))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[5,6,9,9]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; a,b=F(s["rainy_gross_l"]),F(s["dry_gross_l"]); t=b/a
assert t==F(s["conditional_rainy_acceptance_threshold"])
q0,q1=map(F,s["toy_rainy_acceptance"]); assert q0<t<q1
assert [a*q0,a*q1]==list(map(F,s["toy_rainy_accepted_l"]))
assert b*F(s["toy_dry_acceptance"])==F(s["toy_dry_accepted_l"])
assert a*q0<b<a*q1
assert all(s[k] is None for k in ("actual_paid_cost","actual_accepted_l","actual_annual_delivery"))
print("R27: 18 pins, 11 repositories, 4 bounded reviews and seasonal acceptance crossover")
