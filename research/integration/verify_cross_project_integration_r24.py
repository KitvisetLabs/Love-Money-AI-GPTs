import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r24.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==27 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==27
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(27))
review=d["review_slices"]
assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[5,9,10,16]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; w=F(s["toy_power_w"]); lo=F(s["low_yield_ml_h"]); hi=F(s["high_yield_ml_h"]); e=F(s["toy_error_ml_h"])
assert [w/(lo+e),w/(lo-e)]==list(map(F,s["low_sec_range"]))
assert [w/(hi+e),w/(hi-e)]==list(map(F,s["high_sec_range"])) and w/(hi-e)<w/(lo+e)
assert all(s[k] is None for k in ("actual_matched_power","actual_quality","actual_cost"))
c=d["peace_revision"]
for key in ("hardware","institution"):
    p0=F(c[key+"_effect"]); se=F(c[key+"_se"]); z=F("1.96")
    assert [p0-z*se,p0+z*se]==list(map(F,c["normal_approx_ci_"+key]))
assert c["actual_KC_effect"] is None
print("R24: 27 pins, 11 repositories, 4 review slices, bounded energy and longitudinal revision")
