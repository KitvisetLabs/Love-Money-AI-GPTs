"""R13 pin shapes and rounding-only/accepted-output sensitivity."""
import json,re
from pathlib import Path
from fractions import Fraction as F
d=json.loads(Path(__file__).with_name("cross_project_integration_r13.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==28 and len({x["repository"] for x in p})==11
assert {i for g in d["groups"] for i in g["indices"]}==set(range(28))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
a,b,w=map(lambda v:F(str(v)),(s["water_mL"],s["model_mL"],s["hypothetical_rounding_half_width"]))
r=[100*(a-w)/(b+w),100*(a+w)/(b-w)]
assert all(abs(float(x)-y)<1e-10 for x,y in zip(r,s["derived_efficiency_interval"]))
e=F(str(s["reported_efficiency_pct"])); z=F(str(s["hypothetical_printed_efficiency_half_width"]))
assert r[1]<e-z and not s["rounding_can_explain"]
Y30,Y45=map(lambda v:F(str(v)),s["pg_reported_cpy_2yr"]); n30,n45=s["pg_cut_counts"]
def threshold(f): return (f+n30)*Y45/((f+n45)*Y30)
for f,t in zip(s["synthetic_f_over_c"],s["required_relative_acceptance"]):
    assert abs(float(threshold(F(str(f))))-t)<1e-10
assert threshold(F(0))>1 and F(".95")<threshold(F(100))<1
assert s["actual_cost"] is None and s["actual_accepted_mass"] is None
print("R13: 28 immutable pin records, 11 projects, 4 groups; rounding and acceptance stress tests passed.")
