import json,pathlib
p=json.loads((pathlib.Path(__file__).parent/'datasets/LM-HIST-REL-R276.json').read_text());t=p['table'];a=t['nine_month'];b=t['third_quarter'];c=t['conditional_first_six_month']
assert all(r[0]==sum(r[1:4]) and r[0]-r[4]==r[5] for r in a+b+c)
assert [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]==c and c==[[326424,30662,138670,157092,293961,32463],[339175,33870,147436,157869,282569,56606]]
for k,rows in [('delta9',a),('delta3',b),('delta6',c)]: assert [x-y for x,y in zip(rows[1],rows[0])]==t[k]
N,T=t['bank_net_stock'],t['treasury_stock'];assert N[-1]-N[0]+T[-1]-T[0]==66617 and N[-1]-N[1]+T[-1]-T[1]==10011
assert 67564+4394-15492==t['conditional_narrative_offset_nine_month'] and 19541+1445-4100==t['conditional_narrative_offset_q3']
assert all(x is None for x in t['limits'].values()) and len(p['lane_status'])==8
print('R276 historical bank plus Treasury proxy and matched quarter subtraction verified')
