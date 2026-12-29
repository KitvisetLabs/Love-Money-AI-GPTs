import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r28.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]; assert len(p)==27 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==27
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(27))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[8,9,10,16]
for r in review:
    assert r["status"]=="ahead" and r["commits"]==2 and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; reported=F(s["reported_net_change_thb_rai_crop"]); printed=F(s["gross_less_printed_cost_change"]); listed=printed+F(s["trial_total_minus_listed"])-F(s["usual_total_minus_listed"])
assert listed==F(s["conditional_gross_less_listed_change"])
assert reported-printed==F(s["reported_minus_printed_gap"])
assert reported-listed==F(s["reported_minus_listed_gap"])
assert listed<printed<0<reported
assert all(s[k] is None for k in ("actual_corrected_profit","actual_invoice","actual_accepted_output"))
print("R28: 27 pins, 11 repositories, 4 bounded reviews and conditional cost closure")
