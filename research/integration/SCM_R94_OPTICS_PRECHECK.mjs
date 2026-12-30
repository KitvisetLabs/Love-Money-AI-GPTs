// Original ideal synthetic optics calculation; no sensor or camera input.
import assert from 'node:assert/strict';
const sample=(f,fs,E,row=0)=>Array.from({length:2*fs},(_,n)=>Math.sin(2*Math.PI*f*(n/fs+row+E/2))*Math.sin(Math.PI*f*E)/(Math.PI*f*E));
function detect(x,fs){const m=x.reduce((a,b)=>a+b,0)/x.length,y=x.map(z=>z-m);let peak=0,best=null;for(let k=1;k<=Math.floor(x.length/2);k++){let re=0,im=0;for(let n=0;n<y.length;n++){let a=2*Math.PI*k*n/y.length;re+=y[n]*Math.cos(a);im-=y[n]*Math.sin(a)}let p=Math.hypot(re,im)/y.length;if(p>peak){peak=p;best=k*fs/y.length}}return {freq:peak>1e-10?best:null,peak,mean:m}}
const rows=[];for(let fs of [24,25,30])for(let f of [100,4])rows.push({fs,f,exposure:.001,...detect(sample(f,fs,.001),fs)});rows.push({fs:24,f:100,exposure:.01,...detect(sample(100,24,.01),24)});rows.push({fs:25,f:100,exposure:.001,row:.0025,...detect(sample(100,25,.001,.0025),25)});
assert.deepEqual(rows.map(r=>r.freq),[4,4,null,4,10,4,null,null]);assert.ok(Math.abs(rows[2].mean-rows[7].mean)>.6);console.log(JSON.stringify(rows,null,2));
