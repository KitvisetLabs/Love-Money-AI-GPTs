import json,re
from pathlib import Path
from fractions import Fraction as F
from math import ceil
d=json.loads(Path(__file__).with_name("cross_project_integration_r40.json").read_text(encoding="utf-8"))
p=d["pins"]; assert d["research_owner"]=="Kanutsanan Pongpanna" and len(p)==26 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==len(p)
assert all(re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"]) for x in p)
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(len(p)))
assert sorted(len(r["paths"]) for r in d["review_slices"])==[5,6,6,9]
for r in d["review_slices"]:
    assert r["status"]=="ahead" and r["commits"]==1 and any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
s=d["synthetic_extension"]; C=s["program_budget_eur"]; Y=s["reported_mixed_season_L"]; q=F(s["toy_q"]); t=F(s["target_eur_L"])
assert C/(3*Y*q*t)==F(s["three_season_fog_threshold"])
assert ceil(C/(Y*q*t))==3 and ceil(C/(Y*q*t*F(1,2)))==5
assert s["observed"]+s["missing"]==s["participants"]
for k in range(s["observed"]+1):
    lo=F(k,s["participants"]); hi=F(k+s["missing"],s["participants"])
    assert 0<=lo<=hi<=1 and hi-lo==F(3,5)
assert all(s[k] is None for k in ("actual_fog_share","actual_accepted","actual_paid_cost","actual_paid_success"))
h=d["host"]
for row in h["alias"]+h["fd"]:
    assert row["consumed_candidate_accepted"]==(row["mode"]=="copy") and row["candidate_digest_matches"]==row["consumed_candidate_accepted"] and not row["published"]
assert all(r["stage_path_absent"] and r["writable_descriptor_still_live"] for r in h["fd"])
for row in h["consume"]:
    assert row["accepted"]==(row["mode"]=="exact") and row["largest_read"]<=65536 and not row["published"]
    if row["mode"] in ("short","unknown"): assert row["actual_read_bytes"]==0
for row in h["preflight"]:
    assert row["digest_matches"] and row["candidate"]==row["path_identity_same"] and not row["published"]
print("R40: 26 exact pins, partial coverage bounds, actual host identity controls")
