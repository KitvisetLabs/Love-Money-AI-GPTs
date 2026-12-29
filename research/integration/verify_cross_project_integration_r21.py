import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r21.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==19 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==19
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(19))
s=d["synthetic_extension"]
b=F(s["baseline_gross_l"]); g=F(s["gross_gain"]); debit=F(s["unrecovered_startup_l"]); a=F(s["extra_energy_kwh"]); e=F(s["baseline_energy_kwh"])
r=1+g-debit/b
assert r==F(s["net_ratio"]) and a/g==F(s["threshold_without_debit"]) and a/(g-debit/b)==F(s["threshold_with_debit"])
assert (e+a)/(e*(1+g))==F(s["sec_ratio_without_debit"])<1
assert (e+a)/(e*r)==F(s["sec_ratio_with_debit"])>1
assert all(s[k] is None for k in ("actual_startup_loss","actual_net_yield","actual_cost"))
print("R21: 19 artifact identities; 11 repositories; stock debit reversal")
