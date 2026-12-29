import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r39.json").read_text(encoding="utf-8"))
p=d["pins"]; assert d["research_owner"]=="Kanutsanan Pongpanna" and len(p)==22 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==len(p)
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in p)
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(len(p)))
assert sorted(len(r["paths"]) for r in d["review_slices"])==[5,6,6,9]
for r in d["review_slices"]:
    assert r["status"]=="ahead" and r["commits"]==1 and any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
s=d["synthetic_extension"]; q=F(s["q"]); h=s["hours"]
m=F(s["awg_mean_rate"])*q*h; r=F(s["awg_rounded_rate"])*q*h
assert m==F("5.312") and r==F("6.4") and F(s["toy_cost"])/m>F(s["toy_target"])>F(s["toy_cost"])/r
assert F(s["pg_plot_kg"])*s["plot_scale"]==5644 and 5644*s["toy_value_thb_kg"]<s["toy_cost_thb"]<s["pg_reported_kg"]*s["toy_value_thb_kg"]
assert all(s[k] is None for k in ("actual_accepted","actual_paid","actual_lcow"))
for row in d["host"]["link"]:
    assert not row["publication_authorized"]
    if row["mode"]=="link": assert row["actual_unique_logical"]<row["path_sum"] and row["candidate_exists"]
    if row["mode"]=="copy": assert row["actual_unique_logical"]==row["path_sum"] and row["candidate_exists"]
    if row["mode"]=="copy-short": assert not row["candidate_exists"] and row["cap"]+1==row["required_unique_logical"]
for row in d["host"]["transport"]:
    assert not row["published"] and row["largest_expanded_chunk"]<=65536
    if row["mode"] in ("short","unknown","collision"): assert row["temporary_written"]==0
    if row["mode"]=="exact": assert row["retained_bytes"]+row["temporary_written"]==row["required_logical"]
print("R39: 22 exact pins, 11 repositories; rounding and scale reversals, actual host scopes")
