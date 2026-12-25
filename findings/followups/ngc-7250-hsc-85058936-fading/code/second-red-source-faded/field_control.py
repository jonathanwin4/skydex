"""How many red HSC sources of late 2013 are missing in both long October 2023 ACS visits? Forced PSF fits at HSC v3 positions."""
from phot import *
import pandas as pd
d=pd.read_csv('hsc.csv');s=d[(d.W3_F814W_N>=2)&d.W3_F814W.between(22.5,24.9)&(d.CI<1.6)].copy();s['c']=s.W3_F350LP-s.W3_F814W;s=s[s.c.notna()].reset_index(drop=True)
r={}
for n in ('A24','A26'):
    I=Im(n);p0=np.array(I.W.all_world2pix(s.MatchRA,s.MatchDec,0)).T
    from scipy.spatial import cKDTree as KT
    D,j=KT(I.s[:,:2]).query(p0,distance_upper_bound=4);k=np.isfinite(D);v=I.s[j[k],:2]-p0[k]
    H,xe,ye=np.histogram2d(v[:,0],v[:,1],bins=32,range=[[-4,4]]*2);H=ni.gaussian_filter(H,1);a,b=np.unravel_index(H.argmax(),H.shape);m=np.array([xe[a]+.125,ye[b]+.125])
    for _ in range(6): q=np.hypot(*(v-m).T)<1;m=np.median(v[q],0)
    p=p0+m;I.psf();h=I.d.shape;w=np.median(I.w[I.w>0]);f=np.full(len(p),np.nan);sm=np.full(len(p),np.nan);near=np.full(len(p),np.nan)
    for i,c in enumerate(p):
        if 20<c[0]<h[1]-20 and 20<c[1]<h[0]-20 and (I.w[int(c[1])-4:int(c[1])+5,int(c[0])-4:int(c[0])+5]>.3*w).all(): f[i]=I.fit([c],c)[0][0]
    exp=10**(-.4*(s.W3_F814W.values-I.zp));g=np.isfinite(f)&(f>0);sc=np.median((f/exp)[g]);r[n]=f/exp/sc;D2,_=KT(I.s[:,:2]).query(p);s['near_'+n]=D2;print(n,'shift px',m.round(2),'matched',q.sum(),'measured',np.isfinite(f).sum(),'scale',round(sc,3))
s['r24'],s['r26']=r['A24'],r['A26'];s['r']=(s.r24+s.r26)/2;s=s[s.r.notna()];s.to_csv('field_control_raw.csv',index=False)
for lo,hi,t in [(-9,.9,'bluer (F350LP-F814W < 0.9)'),(.9,9,'red (>= 0.9)'),(1.4,9,'very red (>= 1.4)')]:
    z=s[(s.c>=lo)&(s.c<hi)];print(t,'n',len(z),'median ratio %.2f'%z.r.median(),' <0.5:',(z.r<.5).sum(),' <0.16 (2 mag):',(z.r<.16).sum())
print(s[s.r<.25].sort_values('r')[['MatchID','MatchRA','MatchDec','W3_F814W','c','W3_F160W','W3_F814W_N','NumVisits','r24','r26','near_A24','near_A26','CI']].round(4).to_string())
