import sys;sys.path.insert(0,'code')
from scene import *
z=np.load('f2/res.npz');I,T13,T4,P,H=z['I'],z['T13'],z['T4'],z['P'],int(z['H']);s=.2;rng=np.random.default_rng(3)
def f(J): K,r,m,h=fit(J,T13,1,None,s,20,4,1.2);return measure(r,P,s,h,0,0)
a0,rr=f(I)
for F in (2.5,3.9,6.):
    g=[]
    for t in range(5):
        J=I.copy();p=[]
        while len(p)<7:
            u,v=rng.integers(-82,83,2)
            if 8<np.hypot(u,v)<84 and all(np.hypot(u-a,v-b)>14 for a,b in p): p.append((u,v));J[120+v-12:120+v+13,120+u-12:120+u+13]+=F*P
        a,_=f(J);g+=[a[H+v,H+u] for u,v in p]
    g=np.array(g);print(f'fake {F} uJy: median {np.median(g):.2f} sd {g.std():.2f}; brighter than target {(g>a0[H,H]).sum()}/{len(g)}; brighter than 1.7: {(g>1.7).sum()}')
# direct: everything at the star's position in the Gemini image (includes the neighbour 0.285" away) above local background
for n,J in (('Gemini 2024-26',I),('VLT 2004 (scaled)',None)):
    if J is None: K,r,m,h=fit(I,T4,1,None,s,20,4,1.2);J=fftconvolve(T4,K,mode='same')
    yy,xx=np.mgrid[-12:13,-12:13];r_=np.hypot(xx,yy)*s;st=J[108:133,108:133];b=np.median(st[(r_>1)&(r_<2)]);bs=[]
    m=r_<.5;v=(st[m]-b).sum()/P[m].sum();yy2,xx2=np.mgrid[:241,:241]
    for _ in range(1500):
        i,j=rng.integers(20,221,2);q=J[j-12:j+13,i-12:i+13];bs.append((q[m]-np.median(q[(r_>1)&(r_<2)])).sum()/P[m].sum())
    bs=np.array(bs);print(n,'light within 0.5": %.2f uJy; scatter over disk %.2f; percentile %.0f'%(v,1.48*np.median(abs(bs-np.median(bs))),100*(bs<v).mean()))
