import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r34.json").read_text(encoding="utf-8"))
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
s=d["synthetic_extension"]; y,q,a,t=map(F,[s[k] for k in ("first_day_l_kg","accepted_fraction","availability","toy_material_target_usd_l")])
for c,N in zip(map(F,s["material_usd_kg"]),s["minimum_calendar_integer_days"]):
    assert c/(y*q*a*N)<=t<c/(y*q*a*(N-1))
assert s["minimum_calendar_integer_days"]==[108,201]
assert all(s[k] is None for k in ("actual_durability","actual_lcow","actual_accepted"))
h=d["host"]; env=h["envelope"]; assert len(env)==4 and all(r["wire_bytes"]==r["expanded_cap"] and r["same_output_receipt"] for r in env)
assert [r["frame_plus_task_manifest_tag"] for r in env]==[2423,516,7803,577]
chunks=h["chunk"]; assert len(chunks)==6 and all(r["max_chunk_expanded"]<=r["chunk_size"] and r["same_output_receipt"] for r in chunks)
assert [r["framed_bytes"] for r in chunks]==[1291,448,193,4757,1455,504]
a=h["committed_retry"]; assert len(a)==4 and all(r["child_exit"]==17 and not r["ack_received"] and r["repeated_same_result"] and not r["new_release_performed"] for r in a)
b=h["rolledback_retry"]; assert len(b)==4 and all(r["initial_rollback"] and r["precommit_exit"]==17 for r in b)
assert [r["receipt_count"] for r in b]==[1,0,0,0] and b[0]["first_retry"]=="new" and b[0]["second_retry"]=="existing"
print("R34: 29 pins, 11 repositories, 4 bounded reviews, material lifetime boundary and actual host controls")
