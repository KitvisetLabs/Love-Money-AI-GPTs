import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r22.json").read_text(encoding="utf-8"))
assert d["research_owner"]=="Kanutsanan Pongpanna"
p=d["pins"]
assert len(p)==27 and len({x["repo"] for x in p})==11
assert len({(x["repo"],x["sha"],x["path"]) for x in p})==27
for x in p:
    assert x["path"] and x["repo"].startswith("KitvisetLabs/")
    assert re.fullmatch("[0-9a-f]{40}",x["sha"]) and re.fullmatch("[0-9a-f]{40}",x["blob"])
assert sorted(i for g in d["groups"] for i in g["indices"])==list(range(27))
s=d["synthetic_extension"]
i=F(s["initial_air_g"]); c=F(s["first_capture_g"]); rem=F(s["first_remaining_g"]); n=s["toy_windows"]
assert i-c==rem and n*c==F(s["repeated_target_total_g"])
assert max(0,n*c-i)==F(s["minimum_new_inflow_end_zero_g"])==F(2159,100)
assert max(0,n*c+rem-i)==F(s["minimum_new_inflow_end_first_remainder_g"])==F(1111,50)
assert all(s[k] is None for k in ("actual_new_inflow","actual_collected_water","actual_repeated_rate"))
print("R22: 27 exact artifact identities, 11 repositories; finite moisture inventory")
