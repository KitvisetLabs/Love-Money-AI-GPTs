import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r37.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna" and d["date"]=="2026-12-30"
p=d["pins"]; assert len(p)==29 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==len(p)
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(len(p)))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[6,8,9,9]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; C,q,t=map(F,[s["prototype_usd"],s["toy_q"],s["toy_capital_target"]])
ys=[F(s[k]) for k in ("field_l_cycle","chamber_l_cycle","model_l_cycle")]
for y,N in zip(ys,s["minimum_cycles"]):
    assert C/(q*y*N)<=t<C/(q*y*(N-1))
assert s["minimum_cycles"]==[596,340,315] and C/(ys[0]*q*365)>t>C/(ys[1]*q*365)>C/(ys[2]*q*365)
assert all(s[k] is None for k in ("actual_cost","actual_accepted","actual_lifetime"))
h=d["host"]; rows=h["route"]
assert len(rows)==4 and all(r["same_output_receipt"] and r["routes"]["staged"]["joint_median_ns"]>r["routes"]["retained"]["joint_median_ns"] and r["routes"]["staged"]["traced_peak_bytes"]<r["routes"]["retained"]["traced_peak_bytes"] for r in rows)
w=h["weighted"]; assert len(w)==2 and all(r["selected"]==r["saved_prefix_pairs"]==16 and r["same_output"] and r["tamper_denied"] and r["weighted_scan_median_ns"]<r["direct_read_route_median_ns"] for r in w)
a=h["archive"]; assert len(a)==3 and [r["result"] for r in a]==["existing","blocked","blocked"] and all(not r["new_release"] for r in a)
a,b=h["historical"]; assert a["current_generation"]==2 and b["current_generation"]==3 and a["historical_review"]==b["historical_review"]=="existing" and a["current_receipt_candidate"] and not b["current_receipt_candidate"]
print("R37: 29 pins, 11 repositories, 4 bounded reviews, capital threshold and actual host controls")
