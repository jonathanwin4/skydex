import zipfile,glob,os,sys,numpy as np,io
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
D='cuts/'
def lc(t,s,ra,de,r=1.5):
    z=zipfile.ZipFile(D+f'{t}_s{s}.zip'); n=[x for x in z.namelist() if x.endswith('.fits')][0]
    h=fits.open(io.BytesIO(z.read(n))); d=h[1].data; hd=h[2].header
    T=d['TIME'].astype(float); q=d['QUALITY']; F=d['FLUX'].astype(float)
    w=WCS(hd); x,y=w.all_world2pix(ra,de,0); yy,xx=np.mgrid[:F.shape[1],:F.shape[2]]
    dist=np.hypot(xx-x,yy-y); ap=np.clip(r+0.5-dist,0,1)
    far=dist>3.5
    fl=np.full(len(T),np.nan)
    med=np.nanmedian(F[q==0],axis=0); sel=far&(med<np.nanpercentile(med[far],50))
    bg=np.nanmedian(F[:,sel],axis=1); fl=np.nansum(F*ap,axis=(1,2))-bg*ap.sum()
    ok=(q==0)&np.isfinite(T)&np.isfinite(fl)&(fl>0); return T[ok],fl[ok]/np.median(fl[ok]),bg[ok],(float(x),float(y))
def trap(t,tc,t14,ing,d):
    u=np.abs(t-tc); h=t14/2; i=ing*t14; return 1-d*np.clip((h-u)/i,0,1)
def fitone(T,f,tc0,t14,w=0.75):
    m=np.abs(T-tc0)<w; t=T[m]; y=f[m]
    def mod(p): return trap(t,p[0],p[1],p[2],p[3])*np.polyval(p[4:],t-tc0)
    s=1.4826*np.nanmedian(np.abs(np.diff(y)))/np.sqrt(2)
    g=np.ones(len(t),bool)
    for k in range(3):
        R=lambda p:((y-mod(p))/s)[g]
        r=least_squares(R,[tc0,t14,.15,.01,0,0,1],bounds=([tc0-.12,t14*.6,.02,0,-1,-1,.9],[tc0+.12,t14*1.5,.5,.1,1,1,1.1]),x_scale=[.01,.01,.05,.003,.01,.01,1])
        g=np.abs((y-mod(r.x))/s)<4.5
    C=np.linalg.pinv(r.jac.T@r.jac); chi=2*r.cost/(g.sum()-7); e=np.sqrt(np.diag(C)*max(chi,1))
    return r.x,e,chi,g.sum()
def depth_at(T,f,tc,t14,ing,w=0.75):
    m=np.abs(T-tc)<w; t=T[m]; y=f[m]; n_in=(np.abs(t-tc)<t14/2).sum()
    cad=np.median(np.diff(T)); 
    if n_in*cad<0.5*t14 or (m.sum()-n_in)*cad<0.3: return None
    X=np.column_stack([1-trap(t,tc,t14,ing,1.),np.ones(len(t)),t-tc,(t-tc)**2]); X[:,0]*=-1
    g=np.ones(len(t),bool)
    for k in range(3):
        c,*_=np.linalg.lstsq(X[g],y[g],rcond=None); r=y-X@c; s=1.4826*np.median(np.abs(r[g])); g=np.abs(r)<4.5*s
    # red noise: rms of 1-h bins
    b=max(1,int(round(.05/cad))); nb=len(r)//b; rb=r[:nb*b].reshape(nb,b).mean(1).std()/ (s/np.sqrt(b)); 
    C=np.linalg.inv(X[g].T@X[g]); return c[0],np.sqrt(C[0,0])*s*max(1,rb)
print('=== 282901810'); ts=[]
for s,tc in((6,1487.325),(33,2207.894),(87,3672.267)):
    T,f,bg,xy=lc('282901810',s,103.746539,-4.147602); p,e,c,n=fitone(T,f,tc,0.205)
    print(f'S{s}: tc {p[0]:.4f}+-{e[0]:.4f} depth {p[3]*1e3:.2f}+-{e[3]*1e3:.2f} ppt T14 {p[1]*24:.2f} h chi2 {c:.2f}'); ts.append((p[0],e[0]))
N=np.array([0,31,94]); t=np.array([a for a,b in ts]); e=np.array([b for a,b in ts]); A=np.column_stack([np.ones(3),N])/e[:,None]; C=np.linalg.inv(A.T@A); q=C@A.T@(t/e)
print('  P %.5f +- %.5f  T0 %.4f; O-C min'%(q[1],C[1,1]**.5,q[0]),np.round((t-q[0]-q[1]*N)*1440,1)); print('  S111 epoch 125 BTJD %.4f; E126 (Jan 10) BJD %.4f'%(q[0]+125*q[1],2457000+q[0]+126*q[1]))
for k in (2,3,4,5):
    o=[]
    for s in(6,33,87):
        T,f,bg,xy=lc('282901810',s,103.746539,-4.147602); 
        for n in range(-400,2000):
            if n%k==0: continue
            tc=q[0]+n*q[1]/k
            if T[0]<tc<T[-1]:
                r=depth_at(T,f,tc,.205,.1); 
                if r: o.append(r)
    o=np.array(o); 
    if len(o): w=1/o[:,1]**2; print(f'  P/{k}: {len(o)} other epochs, mean depth {1e3*(o[:,0]*w).sum()/w.sum():.2f} +- {1e3*w.sum()**-.5:.2f} ppt')
print('=== 447960604'); L={}
for s in(8,9,35,36,62,89,110): L[s]=lc('447960604',s,136.071663,-42.974138,1.0)
ts=[]
for s,tc in((8,1522.863),(36,2286.058),(110,4357.770)):
    T,f,bg,xy=L[s]; p,e,c,n=fitone(T,f,tc,0.31,1.0); print(f'S{s}: tc {p[0]:.4f}+-{e[0]:.4f} depth {p[3]*1e3:.2f}+-{e[3]*1e3:.2f} ppt T14 {p[1]*24:.2f} h chi2 {c:.2f}'); ts.append((p[0],e[0]))
P=(ts[2][0]-ts[0][0])/26; print('  P from S8-S110 /26 = %.5f; S36 O-C %.0f min'%(P,(ts[1][0]-ts[0][0]-7*P)*1440))
for s,tc in((9,1566.27),(89,3746.733),(110,4369.663)):
    T,f,bg,xy=L[s]; r=depth_at(T,f,tc,.30,.2,1.0); print(f'  set-B dip S{s} {tc}: depth',None if r is None else '%.1f +- %.1f ppt'%(r[0]*1e3,r[1]*1e3),'; last cadence',round(T[-1],2))
print('  aliases of the 109-d transits (which n divides both 763.19 and 2071.71 d):')
for k in range(2,14):
    o=[]
    for s,(T,f,bg,xy) in L.items():
        for n in range(-10*k,40*k):
            if n%k==0: continue
            tc=ts[0][0]+n*P/k
            if T[0]<tc<T[-1] and min(abs(tc-x) for x in(1566.27,3746.733,4369.663,1522.863,2286.058,4357.77))>.5:
                r=depth_at(T,f,tc,.30,.1,1.0)
                if r: o.append((s,round(tc,2),r[0]*1e3,r[1]*1e3))
    if o:
        a=np.array([x[2:] for x in o]); w=1/a[:,1]**2; best=max(o,key=lambda x:(12-x[2])/x[3]); print(f'  P/{k} = {P/k:.2f} d: {len(o)} epochs, mean {(a[:,0]*w).sum()/w.sum():.1f}+-{w.sum()**-.5:.1f} ppt; strongest veto S{best[0]} {best[1]}: {best[2]:.1f}+-{best[3]:.1f}')
    else: print(f'  P/{k} = {P/k:.2f} d: NO covered other epoch')
