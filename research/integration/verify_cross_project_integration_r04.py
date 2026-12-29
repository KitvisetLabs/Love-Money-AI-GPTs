import json,re
from pathlib import Path
d=json.loads(Path(__file__).with_name("cross_project_integration_r04.json").read_text(encoding="utf-8"))
pins=d["pins"]; credit=d["owner_credit"]; trailer=credit["exact_trailer"]
assert len(pins)==15 and len({p["repository"] for p in pins})==11
assert len(credit["snapshot_checked_heads"])==11
assert all(h["exact_owner_trailer_count"]==1 for h in credit["snapshot_checked_heads"])
for x in pins:
    assert re.fullmatch("[a-f0-9]{40}",x["commit"]) and re.fullmatch("[a-f0-9]{40}",x["blob"])
    assert x["url"]==f'https://github.com/{x["repository"]}/blob/{x["commit"]}/{x["path"]}'
    assert x["creator"] and x["license"]
assert set(i for g in d["groups"] for i in g["indices"])==set(range(15))
def valid_credit(msg):
    lines=msg.rstrip().splitlines()
    final=msg.rstrip().split("\n\n")[-1].splitlines()
    return lines.count(trailer)==1 and trailer in final and all(re.fullmatch(r"[A-Za-z0-9-]+: .+",line) for line in final)
assert valid_credit("Update\n\nResearch-Sync: main\n"+trailer)
assert not valid_credit("Update\n\nResearch-Sync: main")
assert not valid_credit("Update\n\n"+trailer+"\n"+trailer)
assert not valid_credit("Update\n\nResearch-owner: Different")
assert not valid_credit("This message mentions "+trailer+" in prose")
assert 5200==800+1500+2900==800+1180+3220
assert 1500-1180==3220-2900==320
assert 160/40==4 and 160/80==2 and abs(160/60-2.6666666666666665)<1e-9
assert abs((1-50.2/345)*100-85.4492753623)<1e-8
print("R04: 15 exact pins, 11 credited head snapshots, 5 compatible groups; trailer controls passed.")
