import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r23.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==29 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==29
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(29))
review=d["review_slices"]
assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[8,9,10,16]
for r in review:
    assert r["status"]=="ahead" and r["commits"]==2 and len(set(r["paths"]))==len(r["paths"])
    assert re.fullmatch("[0-9a-f]{40}",r["base"]) and re.fullmatch("[0-9a-f]{40}",r["head"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; dry=s["toy_common_dry_count"]; wet=s["toy_wet_count"]; n=s["nights"]
assert dry==n-max(s["pvc2_event_count"],s["pvc3_event_count"]) and wet+dry==n
spread=[0,1]*dry+[1]*(wet-dry); cluster=[0]*dry+[1]*wet
assert len(spread)==len(cluster)==n and sum(spread)==sum(cluster)==wet
def longest(seq):
    return max(len(run) for run in "".join(map(str,seq)).split("1"))
assert longest(spread)==s["min_max_dry_run"]==1 and longest(cluster)==s["max_max_dry_run"]==102
assert 20*longest(spread)==s["toy_low_run_stock_l"] and 20*longest(cluster)==s["toy_high_run_stock_l"]
assert all(s[k] is None for k in ("actual_dry_run","actual_storage","actual_usable_volume"))
print("R23: 29 exact pins, 11 repos, 4 bounded review slices; chronology bounds")
