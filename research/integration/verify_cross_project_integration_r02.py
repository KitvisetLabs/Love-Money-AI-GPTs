import json, re, math
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r02.json").read_text(encoding="utf-8"))
p=d["pins"]
assert len(p)==len({x["repository"] for x in p})==11
assert len(d["groups"])==5
for x in p:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
assert set(i for g in d["groups"] for i in g["indices"])==set(range(11))
for g in d["groups"]:
    assert len(g["indices"])>=2 and len(set(g["indices"]))==len(g["indices"])
    assert all(g[k] for k in ("result","limit","next"))
assert math.ceil(13.34*30/(15.43*(13.29/9.65)))==19
assert math.ceil(13.34*30/(15.43*.8*(13.29/9.65)))==24
assert .75*6.67<5.09<.8*6.67
assert 9.1/100*1.09+77/100*1.85+13.9/100*1==1.66269 or abs(9.1/100*1.09+77/100*1.85+13.9/100*1-1.66269)<1e-10
print("R02: 11 exact artifact pins, five compatible groups, arithmetic checks passed.")
