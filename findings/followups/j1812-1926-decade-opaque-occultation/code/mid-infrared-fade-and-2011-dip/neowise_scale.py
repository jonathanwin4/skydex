"""Flux scale of the difference images: fitted flux / AllWISE flux for field stars, under several isolation and brightness cuts."""
import numpy as np
from sig import ph
RA,DE,ps=273.225194,-19.436696,2.75
P=[]
for l in open('dl/aw.tsv'):
    a=l.rstrip('\n').split('\t');P.append((-(float(a[0])-RA)*3600*np.cos(np.radians(DE))/ps,(float(a[1])-DE)*3600/ps,float(a[2].strip() or 99),float(a[3].strip() or 99)))
for d,i,sp in(('wcut',2,7211),('wcut2',3,10775)):
    o=np.load(d+'_out.npy');D=np.load(d+'_D.npy');R=np.load(d+'_R.npy');t=o[:,0];T=ph(D[t<2016.3].mean(0)-D[(t>=2018)&(t<2021.6)].mean(0))
    print(d,'raw drop',round(T),'target blend raw',round(ph(R)))
    for lo,hi in((7,9.5),(8.5,11),(9.5,12.5),(7,12.5)):
        for iso in(3,5,7):
            c=[]
            for q in P:
                x,y,k=q[0],q[1],q[i]
                if max(abs(x),abs(y))>21 or np.hypot(x,y)<2 or not lo<k<hi: continue
                if min([np.hypot(x-p[0],y-p[1]) for p in P if p is not q and p[i]<k+2.5] or [99])>iso: c.append(ph(R,x,y)/10**(-.4*(k-22.5)))
            if len(c)>2:
                c=np.array(c);m=np.median(c);b=np.random.default_rng(1).choice(c,(2000,len(c)));e=np.median(b,axis=1).std();print(f'  mag {lo}-{hi} iso>{iso}px n={len(c)} median {m:.2f}+-{e:.2f} range {c.min():.2f}-{c.max():.2f} -> drop/Spitzer {T/m/sp:.2f}')
