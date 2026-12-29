"""R12 exact pin shapes and synthetic aggregate-presence counterexamples."""
import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r12.json").read_text())
p=d["pins"]; s=d["synthetic_extensions"]
assert len(p)==26 and len({x["repository"] for x in p})==11
assert {i for g in d["groups"] for i in g["indices"]}==set(range(26))
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
a=s["reported_aggregate"]; N=a["person_days"]; C=a["car"]; M=a["motorcycle"]; T=a["main_trips"]
K=s["assumed_max_trips_per_person_day"]
assert K==4 and s["assumed_min"]==1 and s["synthetic"]
def make(c_spread):
    rows=[[0,0,0] for _ in range(N)]
    i=0
    for mode,n,spread in [(0,C,c_spread),(1,M,not c_spread)]:
        while n:
            v=1 if spread else min(K,n)
            rows[i][mode]=v
            n-=v
            i+=1
    left=T-C-M
    for r in rows:
        if sum(r)==0:
            r[2]=1
            left-=1
    for r in rows:
        v=min(left,K-sum(r))
        r[2]+=v
        left-=v
    assert left==0 and all(1<=sum(r)<=K for r in rows)
    assert [sum(r[j] for r in rows) for j in range(3)]==[C,M,T-C-M]
    return dict(car_presence=sum(r[0]>0 for r in rows),motorcycle_presence=sum(r[1]>0 for r in rows))
a1=make(True); a2=make(False)
assert a1==s["synthetic_car_spread"] and a2==s["synthetic_moto_spread"]
assert a1["car_presence"]>a1["motorcycle_presence"] and a2["car_presence"]<a2["motorcycle_presence"]
assert s["actual_mode_presence"] is None and s["population_share"] is None
print("R12: 26 immutable pin records, 11 projects, 4 method groups; synthetic aggregate-presence counterexamples passed.")
