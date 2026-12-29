import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r35.json").read_text(encoding="utf-8"))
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
s=d["synthetic_extension"]; C,r,H,duty,q,target=map(F,[s[k] for k in ("reported_annual_cost","modeled_rate_l_h","calendar_h","toy_duty","toy_accepted_fraction","target_usd_l")])
A=r*H*duty*q
assert A==F("12474.24")
threshold=(target*A/C-duty)/(1-duty)
lo,hi=map(F,s["toy_fixed_fraction_examples"])
assert 0<lo<threshold<hi<1
def cost(f): return C*(f+(1-f)*duty)/A
assert cost(lo)<target<cost(hi) and cost(threshold)==target
assert all(s[k] is None for k in ("actual_fixed_fraction","actual_qualified_output","actual_lcow"))
h=d["host"]; frames=h["serialized"]; sink=h["sink"]
assert len(frames)==len(sink)==6
assert [x["actual_frame_bytes"] for x in frames]==[1372,529,274,4838,1536,585]
assert all(x["global_header_bytes"]+x["fixture_tag_bytes"]==81 and x["same_output_receipt"] for x in frames)
assert all(x["actual_staged_bytes"]==y["expanded_total"] and x["largest_expanded_chunk"]<=x["chunk_size"] and x["exact_sink_digest"] and x["unowned_preserved"] for x,y in zip(sink,frames))
a,b=h["concurrent_retry"]; assert a["concurrent_results"]==["existing","new"] and b["concurrent_results"]==["blocked","blocked"] and a["receipt_count"]==1 and b["receipt_count"]==0
a,b=h["revoke_order"]; assert a["first"]=="retry" and a["revoke"]=="already-consumed" and a["subsequent_retry"]=="existing" and b["first"]=="revoke" and b["subsequent_retry"]=="blocked"
print("R35: 29 pins, 11 repositories, 4 bounded reviews, duty/fixed cost sensitivity and actual host controls")
