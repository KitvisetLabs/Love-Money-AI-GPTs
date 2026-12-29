"""R11 offline pin check and shared capacity counterexample."""
import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r11.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==26 and len({x["repository"] for x in p})==11
assert {i for g in d["groups"] for i in g["indices"]}==set(range(26))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
D=s["two_demands_L"]; B=s["existing_each_L"]; A=s["awg_qualified_capacity_each_L"]; C=s["one_shared_public_capacity_L"]
def unmet(a,b): return sum(max(0,k-B-A-u) for k,u in zip(D,(a,b)))
def split(x):
    assert 0<=x<=C
    return unmet(x,C-x)
vals=[split(x) for x in range(C+1)]
assert min(vals)==s["total_unmet_min_L"]==10 and max(vals)==s["total_unmet_max_L"]==35
assert [x for x,y in enumerate(vals) if y==10]==list(range(25,36))
assert split(30)==s["balanced_unmet_L"]==10 and split(0)==split(60)==35
assert unmet(0,0)==s["baseline_unmet_without_new_supply_L"]==70
assert unmet(C,C)==0 and 2*C>C # deceptive duplicate attribution; invalid
assert all(s[k] is None for k in ("actual_public_supply","actual_allocation","actual_rights"))
print("R11: 26 pins, 11 projects, four method groups; shared-capacity non-duplication counterexample passed.")
