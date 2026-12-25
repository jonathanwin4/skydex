import zipfile,io,numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
D='cuts/'
def one(t,s,ra,de,tc,t14):
    z=zipfile.ZipFile(D+f'{t}_s{s}.zip'); n=[x for x in z.namelist() if x.endswith('.fits')][0]; h=fits.open(io.BytesIO(z.read(n)))
    d=h[1].data; w=WCS(h[2].header); T=d['TIME'].astype(float); F=d['FLUX'].astype(float); ok=(d['QUALITY']==0)&np.isfinite(T); T=T[ok];F=F[ok]
    F=F-np.nanmedian(F.reshape(len(F),-1),axis=1)[:,None,None]
    m=np.abs(T-tc)<2.2*t14; T=T[m];F=F[m]; i=np.abs(T-tc)<.38*t14; o=np.abs(T-tc)>.62*t14
    X=np.column_stack([np.ones(len(T)),T-tc,(T-tc)**2]); B=np.zeros(F.shape[1:]);S=B.copy()
    for a in range(B.shape[0]):
        for b in range(B.shape[1]):
            c=np.linalg.lstsq(X[o],F[o,a,b],rcond=None)[0]; r=F[:,a,b]-X@c; B[a,b]=-r[i].mean(); S[a,b]=r[o].std()*np.sqrt(1/i.sum()+1/o.sum())
    x,y=[float(v) for v in w.all_world2pix(ra,de,0)]; yy,xx=np.mgrid[:B.shape[0],:B.shape[1]]; q=(np.abs(xx-x)<2.6)&(np.abs(yy-y)<2.6)
    f=lambda p:((B-p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/(2*p[3]**2))-p[4])/S)[q]
    r=least_squares(f,[B[q].max(),x,y,.8,0],bounds=([0,x-2,y-2,.45,-np.inf],[np.inf,x+2,y+2,1.4,np.inf])); C=np.linalg.pinv(r.jac.T@r.jac)*max(1,2*r.cost/(q.sum()-5))
    dx,dy=r.x[1]-x,r.x[2]-y; ra2,de2=w.all_pix2world(r.x[1],r.x[2],0); e=(float(ra2)-ra)*3600*np.cos(np.radians(de)); nn=(float(de2)-de)*3600
    print(f'{t} S{s} {tc}: offset ({dx:+.2f},{dy:+.2f}) px = E {e:+.1f}" N {nn:+.1f}", error {np.sqrt(C[1,1]):.2f},{np.sqrt(C[2,2]):.2f} px, peak S/N {B[q].max()/np.median(S[q]):.0f}'); return e,nn,21*np.sqrt((C[1,1]+C[2,2])/2)
for t,ra,de,t14,L in(('282901810',103.746539,-4.147602,.205,((6,1487.324),(33,2207.894),(87,3672.268))),('447960604',136.071663,-42.974138,.31,((8,1522.863),(36,2286.058),(110,4357.770)))):
    o=np.array([one(t,s,ra,de,tc,t14) for s,tc in L]); w=1/(o[:,2]**2+2.1**2); print('   mean offset E %.1f N %.1f arcsec, error %.1f'%((o[:,0]*w).sum()/w.sum(),(o[:,1]*w).sum()/w.sum(),w.sum()**-.5))
