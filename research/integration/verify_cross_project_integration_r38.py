import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r38.json").read_text(encoding="utf-8"))
p=d["pins"]; assert d["research_owner"]=="Kanutsanan Pongpanna" and len(p)==29 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==len(p)
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in p)
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(len(p)))
assert sorted(len(r["paths"]) for r in d["review_slices"])==[6,8,9,9]
for r in d["review_slices"]:
    assert r["status"]=="ahead" and any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
s=d["synthetic_extension"]
assert F(s["pg_lower_gross"],s["pg_higher_gross"])==F(s["pg_ratio_threshold"])
assert F(4,5)*s["pg_higher_gross"]<s["pg_lower_gross"]
a,b=F(s["awg_watts_8"])/F(s["awg_rate_8"]),F(s["awg_watts_11"])/F(s["awg_rate_11"])
assert abs(float(b/a)-float(s["awg_energy_ratio_threshold"]))<1e-14
assert F(s["awg_rate_8"])/F(s["awg_rate_11"])==F(s["awg_throughput_ratio_threshold"])
assert b/F(4,5)<a/F(4,5) and b/F(2,5)>a/F(4,5)
assert all(s[k] is None for k in ("actual_acceptance","actual_lcow","actual_buyer_price"))
h=d["host"]; assert len(h["route"])==4
for r in h["route"]:
    v=r["routes"]; assert r["same_output_receipt"] and v["weighted"]["joint_median_ns"]<min(v["retained"]["joint_median_ns"],v["direct-staged"]["joint_median_ns"])
    assert v["weighted"]["traced_peak_bytes"]<v["retained"]["traced_peak_bytes"]
for r in h["storage"]:
    assert r["required_logical"]==r["retained_source"]+r["expanded_stage"]+367
    assert r["accepted"]==(r["mode"]=="exact")
    assert r["created_bytes"]==(r["expanded_stage"]+367 if r["accepted"] else 0)
assert [r["guarded_candidate"] for r in h["selector"]]==[False,False,True]
assert not any(r["new_release"] for r in h["selector"])
for r in h["quota"]:
    assert r["required_logical"]==r["old_bytes"]+r["compressed_source_bytes"]+r["expanded_bytes"] and not r["published"]
    assert r["created_bytes"]==(r["expanded_bytes"] if r["mode"]=="exact" else 0)
print("R38: exact pins, accepted-output threshold, bounded reviews and actual host controls")
