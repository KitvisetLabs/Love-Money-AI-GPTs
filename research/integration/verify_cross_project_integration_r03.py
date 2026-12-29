import json, re, math
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r03.json").read_text(encoding="utf-8"))
p=d["pins"]
assert len(p)==17 and len({x["repository"] for x in p})==11
assert len({(x["repository"],x["commit"],x["path"]) for x in p})==17
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
assert len(d["groups"])==5 and set(i for g in d["groups"] for i in g["indices"])==set(range(17))
assert all(len(set(g["indices"]))>=2 and all(g[k] for k in ("result","limit","next")) for g in d["groups"])
assert math.comb(20,10)*3==554268
assert [math.ceil(554268/x) for x in (3,192,12288)]==[184756,2887,46]
assert 136795<8411859 and 142912<2241232
assert abs(3.375-2.809-2.159+1.764-.171)<1e-9
assert abs(.65-.29-.18+.12-.30)<1e-9
assert 5200==1500+800+2900 and 7280==3580+800+2900
assert 13<26<49
print("R03: 17 exact pins, 11 repositories, 5 groups; arithmetic passed.")
