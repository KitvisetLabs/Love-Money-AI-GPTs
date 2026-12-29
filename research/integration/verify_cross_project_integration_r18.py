import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r18.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==28 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==28
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(28))
s=d["synthetic_extension"]; n=s["n"]; t=n*F(s["mean_ml"]); lo=s["min_event_ml"]; hi=s["max_event_ml"]
assert t==s["total_ml"]==6450
def bounds(k):
    return max(k*lo,t-(n-k)*hi),min(k*hi,t-(n-k)*lo)
for case in ("body","abstract"):
    a,b=s["passing_count_"+case]; x=[bounds(k) for k in range(a,b+1)]
    actual=[min(v[0] for v in x),max(v[1] for v in x)]
    assert actual==s["passing_volume_"+case+"_ml"]
    assert [F(y,t) for y in actual]==list(map(F,s[case+"_fraction_bounds"]))
assert bounds(1)[0]==50 and bounds(10)[1]==5000
assert s["actual_passing_volume"] is None and s["actual_accepted_fraction"] is None
print("R18: 28 artifact identities, 11 repositories, exact event-volume partial identification")
