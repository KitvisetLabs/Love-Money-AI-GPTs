"""R09 offline pin and common-factor negative control."""
import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r09.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==17 and len({x["repository"] for x in p})==11
assert {i for g in d["groups"] for i in g["indices"]}==set(range(17))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
def bounds(a,b,da,db):
    a,b,da,db=map(F,[a,b,da,db])
    return [(a-da)/(b+db),(a+da)/(b-db)]
def common(a,b): return max(a[0],b[0])<=min(a[1],b[1])
sa=bounds("16.8","6.51",".05",".005"); au=bounds("12","6.14",".05",".005")
ca=bounds("73.68","55",".005",".5"); bu=bounds("16.96","18",".005",".5")
for a,k in [(sa,"aw_summer_factor_interval"),(au,"aw_autumn_factor_interval"),(ca,"civilian_car_factor_interval"),(bu,"civilian_bus_factor_interval")]:
    assert all(abs(float(x)-y)<1e-12 for x,y in zip(a,s[k]))
assert not common(sa,au) and not common(ca,bu)
assert common([1,2],[2,3]) and common([1,3],[1.5,2])
assert s["common_single_factor_aw_possible"] is False and s["common_single_factor_civilian_possible"] is False
print("R09: 17 exact pin records, 11 projects, four method groups; common-factor rounding controls passed.")
