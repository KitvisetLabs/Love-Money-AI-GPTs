import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'];o=json.loads((p/'LM-HIST-REL-R319.json').read_text());old=json.loads((p/'LM-HIST-REL-R329.json').read_text());x=json.loads((p/'LM-HIST-REL-R330.json').read_text())
def hhi(z):return sum(t*t for t in z)/sum(z)**2 if isinstance(z[0],F) else F(sum(t*t for t in z),sum(z)**2)
def D(z):return hhi(z)/5-hhi(z[1:])/4+F(1,20)
def term(s,t,n,k):
    a=[k*F(z,d**3) for z in [s['lo'],s['hi']] for d in [t-n,t+n]];return min(a),max(a)
def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):c[i+j]+=v*w
    return c
def cube(a):return conv(conv(a,a),a)
for i,q in enumerate(x['derivatives']):
    a=[2*t['displayed'][i] for t in r];T=sum(a);S=T-a[0];sg=[]
    for j,z in enumerate(a):
        u=term(o['hhi_bounds'][1]['components'][i]['signs'][j],T,6,F(2,5));w=term(o['hhi_bounds'][0]['components'][i]['signs'][j-1],S,5,F(1,2)) if j else (0,0);lo,hi=u[0]-w[1],u[1]-w[0];s=1 if lo>0 else -1 if hi<0 else 0;sg.append(s);v=q['ranges'][j];assert v['id']==r[j]['id'] and list(map(F,v['interval']))==[lo,hi] and v['sign']==s
    if 0 not in sg:
        ans=[D([z+mode*s for z,s in zip(a,sg)]) for mode in [-1,1]];assert ans==list(map(F,q['extrema']));assert F(old['shift_outer'][i]['min'])<=ans[0]<=ans[1]<=F(old['shift_outer'][i]['max']);continue
    assert i==0 and sg.count(0)==1;j=sg.index(0);assert r[j]['id']==113
    for mode in [-1,1]:
        z=[a0+mode*s for a0,s in zip(a,sg)];zz=z[:j]+z[j+1:];S6=sum(zz);Q6=sum(t*t for t in zz);S5=S6-z[0];Q5=Q6-z[0]**2;yl=a[j]-1
        A=conv([yl*S6-Q6,S6],cube([yl+S5,1]));B=conv([yl*S5-Q5,S5],cube([yl+S6,1]));cs=[4*a0-5*b0 for a0,b0 in zip(A,B)];t=q['residual'][0 if mode==-1 else 1];assert cs==list(map(int,t['poly']))
        deriv=[j0*v for j0,v in enumerate(cs) if j0];upper=deriv[0]+sum(max(0,v)*2**j0 for j0,v in enumerate(deriv[1:],1));assert upper<0
        P=lambda y:sum(v*y**j0 for j0,v in enumerate(cs));assert P(F(0))>0>P(F(2));iso=x['own_root_isolation'][0 if mode==-1 else 1];lo,hi=F(iso['lo']),F(iso['hi']);assert 0<lo<hi<2 and P(lo)>0>P(hi)
        ev=[]
        for y in (yl,yl+2):z[j]=y;ev.append(D(z))
        assert ev==list(map(F,t['endpoint_values']))
        out=x['own_extrema']
        if mode==-1:assert min(ev)==F(out['minimum'])
        else:
            L,H=yl+lo,yl+hi;assert [L,H]==list(map(F,out['root_interval']));fun=lambda y:F(1,5)*(Q6+y*y)/(S6+y)**2-F(1,4)*(Q5+y*y)/(S5+y)**2+F(1,20)
            low=max(fun(L),fun(H));up=F(1,5)*(Q6+H*H)/(S6+L)**2-F(1,4)*(Q5+L*L)/(S5+H)**2+F(1,20);assert [low,up]==list(map(F,out['maximum_bracket'])) and up-low==F(out['width'])>0 and F(old['shift_outer'][0]['min'])<=F(out['minimum'])<=low<=up<=F(old['shift_outer'][0]['max'])
assert all(t is None for t in x['limits'].values())
print('R330 three exact joint extrema, one isolated own interior maximum bracket')
