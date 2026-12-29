import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r29.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]; assert len(p)==26 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==26
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(26))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[6,8,9,9]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; c=F(s["toy_cost_ratio"]); a,b,f,g=map(F,(s["clear_mean_65"],s["clear_mean_85"],s["cloud_mean_65"],s["cloud_mean_85"]))
m=lambda p,x,y:(1-p)*x+p*y
z=F(s["conditional_cloud_share_crossover"]); o=F(s["observed_nonrain_share"])
assert a/b>c>f/g and m(z,a,f)/m(z,b,g)==c
r=m(o,a,f)/m(o,b,g); assert r==F(s["observed_gross_ratio"])
t=c/r; assert t==F(s["conditional_q65_q85_threshold"])
assert 1<t<F(s["toy_q65"])/F(s["toy_q85"])
assert all(s[k] is None for k in ("actual_cost","actual_quality","actual_annual_weather_mix"))
print("R29: 26 pins, 11 repositories, 4 bounded reviews and joint weather/acceptance cost crossover")
