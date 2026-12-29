"""R06 structural + independently derived synthetic controls."""
import json, re
from itertools import product
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r06.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==17 and len({x["repository"] for x in p})==11
assert set(i for g in d["groups"] for i in g["indices"])==set(range(17))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
def gate(v): return all(x is True for x in v)
v=list(product([False,True],repeat=4))
assert len(v)==s["known_combinations"] and sum(map(gate,v))==s["known_positive_combinations"]
assert not gate([True,True,None,True]) and not gate([True,True,True,False])
fresh=F(8,10)/F(2149,10000); hay=F(25,10)/F(8852,10000)
assert hay<fresh<hay/F(7,10)
assert abs(float(hay/fresh)-s["pg_relative_hay_acceptance_floor"])<1e-12
assert abs(float(hay/F(7,10))-s["pg_hypothetical_accepted_cost"][1])<1e-12
assert abs(float(F(189,100)/F(812,10000))-s["tec_paired_energy"])<1e-12
assert s["tec_invalid_unpaired"]<17<s["tec_paired_energy"]
print("R06: 17 pin records, 11 repos, four transfer groups; 16 gates and paired denominator/reversal controls.")
