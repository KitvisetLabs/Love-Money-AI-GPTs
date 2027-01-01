import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'];o=json.loads((p/'LM-HIST-REL-R319.json').read_text());v=json.loads((p/'LM-HIST-REL-R326.json').read_text());x=json.loads((p/'LM-HIST-REL-R327.json').read_text())
def H(z):return F(sum(t*t for t in z),sum(z)**2)
def D(z):return H(z)-H(z[1:])
def term(s,t,n):
    a=[F(2*z,d**3) for z in [s['lo'],s['hi']] for d in [t-n,t+n]];return min(a),max(a)
def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):c[i+j]+=v*w
    return c
def cube(a):return conv(conv(a,a),a)
for i,q in enumerate(x['derivatives']):
    a=[2*t['displayed'][i] for t in r];T=sum(a);S=T-a[0];sg=[]
    for j,z in enumerate(a):
        u=term(o['hhi_bounds'][1]['components'][i]['signs'][j],T,6);w=term(o['hhi_bounds'][0]['components'][i]['signs'][j-1],S,5) if j else (0,0);lo,hi=u[0]-w[1],u[1]-w[0];s=1 if lo>0 else -1 if hi<0 else 0;sg.append(s);q0=q['ranges'][j];assert q0['id']==r[j]['id'] and list(map(F,q0['interval']))==[lo,hi] and q0['sign']==s
    ans=[]
    for mode in [-1,1]:
        z=[a0+mode*s for a0,s in zip(a,sg)]
        if 0 in sg:
            assert i==0 and sg.count(0)==1;j=sg.index(0);assert r[j]['id']==111
            zz=z[:j]+z[j+1:];S6=sum(zz);Q6=sum(t*t for t in zz);S5=S6-z[0];Q5=Q6-z[0]**2;yl=a[j]-1;yh=a[j]+1
            A=conv([yl*S6-Q6,S6],cube([yl+S5,1]));B=conv([yl*S5-Q5,S5],cube([yl+S6,1]));cs=[a0-b0 for a0,b0 in zip(A,B)];lo=cs[0]+sum(min(0,t)*2**i0 for i0,t in enumerate(cs[1:],1));hi=cs[0]+sum(max(0,t)*2**i0 for i0,t in enumerate(cs[1:],1));r0=q['residual'][0 if mode==-1 else 1];assert list(map(int,r0['poly']))==cs and list(map(int,r0['bounds']))==[lo,hi] and hi<0
            ev=[]
            for y in (yl,yh):z[j]=y;ev.append(D(z))
            assert ev==list(map(F,r0['endpoint_values']));ans.append(ev[1] if mode==-1 else ev[0])
        else:ans.append(D(z))
    assert ans==list(map(F,q['extrema']));w=v['unnormalized_outer'][i];assert F(w['min'])<=ans[0]<=ans[1]<=F(w['max'])
assert all(t is None for t in x['limits'].values())
print('R327 exact raw HHI component box extrema; one residual negative')
