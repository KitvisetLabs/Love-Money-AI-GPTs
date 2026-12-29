import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r32.json").read_text(encoding="utf-8"))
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
s=d["synthetic_extension"]
price,L1,S1,L2,S2,q1,q2,fs=map(F,[s[k] for k in ("energy_price","single_l","single_sec","dual_l","dual_sec","single_q","dual_q","toy_single_fixed")])
A,B=L1*q1,L2*q2
e1,e2=price*L1*S1,price*L2*S2
assert e1==F("27.086") and e2==F("35.433") and A==467 and B==F("571.5")
threshold=(B/A)*(fs+e1)-e2
lo,hi=map(F,s["dual_fixed_examples"])
assert lo<threshold<hi
assert (lo+e2)/B<(fs+e1)/A<(hi+e2)/B
assert all(s[k] is None for k in ("actual_cost","actual_qualified_water","actual_annual_output"))
rows=d["actual_host_gate_results"]
assert len(rows)==4 and all(r["archive_read_bytes"]==3010 and r["same_output_and_receipt"] and r["archive_median_ns"]-r["literal_median_ns"]==r["delta_ns"] for r in rows)
assert [r["delta_ns"] for r in rows]==[38226,55132,120710,45087]
permission=d["actual_host_permission_rows"]
assert len(permission)==6 and all(r["replay_denied"] and r["released"]==r["token_consumed"]==(r["mode"]=="good") for r in permission)
print("R32: 29 pins, eleven repositories, four bounded reviews, unequal fixed cost crossover")
