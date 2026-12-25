import numpy as np,sys
N=26;ps=2.75;Y,X=np.mgrid[-N:N+1,-N:N+1];s=6.1/2.355/ps
def ph(I,cx=0,cy=0,free=False):
    m=np.hypot(X-cx,Y-cy)<4;A=np.array([np.exp(-((X-cx)**2+(Y-cy)**2)/2/s**2)[m]/(2*np.pi*s*s),np.ones(m.sum())]).T;return np.linalg.lstsq(A,I[m],rcond=None)[0][0]
if __name__=='__main__':
  for d in ('wcut','wcut2'):
      o=np.load(d+'_out.npy');D=np.load(d+'_D.npy');t=o[:,0];res={}
      def con(sel):
          a=(t<2016.3)&sel;b=(t>=2018)&(t<2021.6)&sel;c=(t>=2023)&sel;return D[a].mean(0)-D[b].mean(0),D[c].mean(0)-D[b].mean(0),(a.sum(),b.sum(),c.sum())
      for nm,sel in (('all',t>0),('spring',t%1==0),('autumn',t%1==.5)):
          f,r,n=con(sel);g=[(x,y) for x in range(-20,21,2) for y in range(-20,21,2) if np.hypot(x,y)>5]
          for lab,I in (('bright(2014-16) minus dip(2018-21)',f),('late(2023-24) minus dip',r)):
              c=np.array([ph(I,*q) for q in g]);v=ph(I);sd=1.4826*np.median(abs(c-np.median(c)));
              # peak position near target
              sm=[(ph(I,x/2,y/2),x/2*ps,y/2*ps) for x in range(-6,7) for y in range(-6,7)];pk=max(sm)
              print(d,nm,n,lab,'%.0f'%v,'control med %.0f sd %.0f'%(np.median(c),sd),'S/N %.1f'%((v-np.median(c))/sd),'controls above: %d/%d'%((c>v).sum(),len(c)),'peak at %.1f,%.1f arcsec (%.0f)'%(pk[1],pk[2],pk[0]))
