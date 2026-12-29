import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r33.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna" and d["date"]=="2026-12-30"
p=d["pins"]; assert len(p)==24 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==len(p)
for x in p:
    assert x["path"] and re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(len(p)))
review=d["review_slices"]; assert len(review)==4 and sorted(len(r["paths"]) for r in review)==[5,6,9,9]
for r in review:
    assert r["status"]=="ahead" and r["commits"] in (1,2) and len(set(r["paths"]))==len(r["paths"])
    assert r["compare"]=="https://github.com/"+r["repo"]+"/compare/"+r["base"]+"..."+r["head"]
    assert any(x["repo"]==r["repo"] and x["sha"]==r["head"] for x in p)
s=d["synthetic_extension"]; A,B,e,qA,fB,qBA=map(F,[s[k] for k in ("A_cpl","B_cpl","rounding_half_unit","A_joint","B_air_fraction","B_accept_given_air")])
qB=fB*qBA
assert qB==F("0.696") and qA*(B-e)/(A+e)<qB<qA*(B+e)/(A-e)
assert (B-e)/qB<(A+e)/qA and (B+e)/qB>(A-e)/qA
assert all(s[k] is None for k in ("actual_cpl","actual_air_fraction","actual_accepted"))
rows=d["host_compression"]
assert len(rows)==6 and all(r["wire"]==r["decoded_limit"] and 0<r["compressed"]<r["wire"] and r["exact"] for r in rows)
assert [r["compressed"] for r in rows]==[175,159,157,254,217,214]
a,b=d["host_recovery"]
assert a["mode"]=="before-commit" and b["mode"]=="after-commit" and a["child_exit"]==b["child_exit"]==17
assert not a["ack_received"] and not b["ack_received"]
assert all(not a[k] and b[k] for k in ("release_visible","permit_consumed","receipt_visible"))
print("R33: 24 pins, 11 repositories, 4 bounded reviews, joint source/quality rounding reversal and actual host controls")
