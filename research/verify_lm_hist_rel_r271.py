import json,pathlib
p=json.loads((pathlib.Path(__file__).parent/'datasets/LM-HIST-REL-R271.json').read_text()); t=p['table']; x=t['derived']; d,l,n,T,c,tc=[t[k] for k in ('bank_deposits','bank_loans','bank_net_stock','treasury_stock','bank_month_change','treasury_month_change')]
assert [a-(b-e) for a,b,e in zip(n,d,l)]==x['stock_net_residual']==[0,0,0,0,0,0,0,0,-1,0]
assert [c[i]-(n[i]-n[i-1]) for i in range(1,10)]==x['bank_flow_residual_excluding_sep']==[0,1,0,0,0,-1,0,0,0]
assert [tc[i]-(T[i]-T[i-1]) for i in range(1,10)]==x['treasury_flow_residual_excluding_sep']==[0,0,1,-1,0,0,0,0,0]
assert sum(c[1:])==n[-1]-n[0]==60202-(-1455)==61657 and sum(tc[1:])==T[-1]-T[0]==4960
assert t['combined_stock']==[a+b for a,b in zip(n,T)] and t['combined_stock'][-1]-t['combined_stock'][0]==66617
assert all(v is None for v in t['limits'].values()) and len(p['lane_status'])==8
print('R271 historical banking and treasury stocks, net claim proxy and printed residuals verified')
