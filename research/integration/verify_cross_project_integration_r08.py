"""R08 independent metadata and joint-scenario controls."""
import json,re
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r08.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==22 and len({x["repository"] for x in p})==11
assert {i for g in d["groups"] for i in g["indices"]}==set(range(22))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
oldc,newc=F("793.45"),F("703.824")
oldm,newm=F("77.588"),F("98.7624")
tc,tm=oldc/newc,oldm/newm
assert tm<tc and abs(float(tc)-s["car_threshold"])<1e-12 and abs(float(tm)-s["motorcycle_threshold"])<1e-12
def sign(v): return "rise" if v>0 else "fall" if v<0 else "tie"
def result(kc,km): return [sign(kc*newc-oldc), sign(km*newm-oldm)]
assert result(F(3,4),F(3,4))==["fall","fall"]
assert result(1,1)==["fall","rise"]
assert result(F(5,4),F(5,4))==["rise","rise"]
# Shared k cannot be >tc and <tm because tm<tc.
assert result(F(5,4),F(3,4))==["rise","fall"]==s["shared_impossible_signs"][0]
assert result(tc,tc)==["tie","rise"] and result(tm,tm)==["fall","tie"]
v=[100*(1-F("3.50")/F(x)) for x in ["9.91","19.71"]]
assert all(abs(float(a)-b)<1e-10 for a,b in zip(v,s["guatemala_arithmetic_difference_pct_interval"]))
print("R08: 22 pin records, 11 repos, 4 transfer groups; independent and joint scenario negative controls.")
