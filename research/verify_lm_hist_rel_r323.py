import json
from fractions import Fraction as F
from pathlib import Path
p=Path(__file__).parent/'datasets';r=json.loads((p/'LM-HIST-REL-R307.json').read_text())['rows'];o=json.loads((p/'LM-HIST-REL-R319.json').read_text());v=json.loads((p/'LM-HIST-REL-R322.json').read_text());x=json.loads((p/'LM-HIST-REL-R323.json').read_text())
def H(z):return F(sum(t*t for t in z),sum(z)**2)
def D(z):return F(6,5)*H(z)-F(5,4)*H(z[1:])+F(1,20)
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
        u=term(o['hhi_bounds'][1]['components'][i]['signs'][j],T,6,F(12,5));w=term(o['hhi_bounds'][0]['components'][i]['signs'][j-1],S,5,F(5,2)) if j else (0,0)
        lo,hi=u[0]-w[1],u[1]-w[0];s=1 if lo>0 else -1 if hi<0 else 0;sg.append(s);d=q['ranges'][j]
        assert d['id']==r[j]['id'] and list(map(F,d['interval']))==[lo,hi] and d['sign']==s
    ans=[]
    for mode in [-1,1]:
        z=[a0+mode*s for a0,s in zip(a,sg)]
        if 0 in sg:
            assert i==0 and sg.count(0)==1;j=sg.index(0);assert r[j]['id']==111
            z0=z[:j]+z[j+1:];S6=sum(z0);Q6=sum(t*t for t in z0);S5=S6-z[0];Q5=Q6-z[0]**2;ylo=a[j]-1;yhi=a[j]+1
            A=conv([ylo*S6-Q6,S6],cube([ylo+S5,1]));B=conv([ylo*S5-Q5,S5],cube([ylo+S6,1]));cs=[24*a0-25*b0 for a0,b0 in zip(A,B)]
            low=cs[0]+sum(min(0,t)*(yhi-ylo)**j0 for j0,t in enumerate(cs[1:],1));high=cs[0]+sum(max(0,t)*(yhi-ylo)**j0 for j0,t in enumerate(cs[1:],1));p0=x['own_residual'][0 if mode==-1 else 1]
            assert list(map(int,p0['poly_shifted']))==cs and list(map(int,p0['bound']))==[low,high] and high<0
            ev=[]
            for y in (ylo,yhi):z[j]=y;ev.append(D(z))
            assert ev==list(map(F,p0['endpoint_values']));ans.append(ev[1] if mode==-1 else ev[0])
        else:ans.append(D(z))
    assert ans==list(map(F,x['exact_box_extrema'][i]));lo,hi=map(F,v['bounds'][i]['intersection']);assert lo<=ans[0]<=ans[1]<=hi
assert all(t is None for t in x['limits'].values())
print('R323 exact signed-box extrema four components; own residual quartic strictly negative')
