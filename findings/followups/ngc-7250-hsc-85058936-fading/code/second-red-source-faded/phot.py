"""Independent photometry around HSC 85058936 on drizzled HST products: empirical PSF, forced fits, field-star calibration, artificial stars."""
import numpy as np,json
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as ni
from scipy.spatial import cKDTree as T
RA,DE=334.5835550,40.5467206;rs=np.random.default_rng(7)
class Im:
    def __init__(s,n):
        f=fits.open(f'dl/{n}.fits');s.n=n;s.d=np.nan_to_num(f[1].data.astype(float));s.w=np.nan_to_num(f[2].data.astype(float));s.W=WCS(f[1].header);h=f[1].header;g=f[0].header
        fl=h.get('PHOTFLAM') or g.get('PHOTFLAM');pl=h.get('PHOTPLAM') or g.get('PHOTPLAM');s.zp=-2.5*np.log10(fl)-21.10-5*np.log10(pl)+18.692;s.good=s.w>0.3*np.median(s.w[s.w>0])
        s.t=np.array([float(v) for v in s.W.all_world2pix(RA,DE,0)]);s.det()
    def det(s):
        sm=ni.gaussian_filter(s.d,0.9)-ni.gaussian_filter(s.d,3.5);s.sm=sm;m=sm[s.good];sg=1.4826*np.median(abs(m-np.median(m)));s.sg=sg
        pk=(sm==ni.maximum_filter(sm,5))&(sm>5*sg)&s.good;y,x=np.nonzero(pk);k=(x>30)&(x<s.d.shape[1]-30)&(y>30)&(y<s.d.shape[0]-30);y,x=y[k],x[k]
        P=[]
        for a,b in zip(x,y):
            c=sm[b-1:b+2,a-1:a+2];dx=.5*(c[1,2]-c[1,0])/max(2*c[1,1]-c[1,2]-c[1,0],1e-9);dy=.5*(c[2,1]-c[0,1])/max(2*c[1,1]-c[2,1]-c[0,1],1e-9);P.append((a+np.clip(dx,-.7,.7),b+np.clip(dy,-.7,.7),c[1,1]))
        s.s=np.array(P)
    def psf(s,R=9,ov=4):
        import pickle,os
        c=f'dl/{s.n}.psf'
        if os.path.exists(c): s.R,s.ov,s.M,s.npsf=pickle.load(open(c,'rb'));return s
        s._psf(R,ov);pickle.dump((s.R,s.ov,s.M,s.npsf),open(c,'wb'));return s
    def keep(s,L):
        """keep only detections that coincide with the common star list (RA, Dec): removes cosmic rays"""
        p=np.array(s.W.all_world2pix(L[:,0],L[:,1],0)).T;D,j=T(p).query(s.s[:,:2]);k=D<3;m=np.median((s.s[k,:2]-p[j[k]]),0);s.s=s.s[np.hypot(*(s.s[:,:2]-p[j]-m).T)<1.0];return s
    def _psf(s,R,ov):
        """oversampled empirical PSF from isolated bright stars"""
        t=T(s.s[:,:2]);o=[]
        for i in np.argsort(-s.s[:,2])[:900]:
            x,y,f=s.s[i];nb=[j for j in t.query_ball_point((x,y),9) if j!=i]
            if any(s.s[j,2]>.12*f for j in nb) or s.d[int(round(y)),int(round(x))]>200: continue
            # reject extended sources: compare core to a wider sum
            o.append((x,y))
            if len(o)>=130: break
        g=np.arange(-R*ov,R*ov+1)/ov;GX,GY=np.meshgrid(g,g);S=[]
        for x,y in o:
            c=ni.map_coordinates(s.d,[GY+y,GX+x],order=3);r=np.hypot(GX,GY);b=np.median(c[(r>7)&(r<9)]);c=c-b;S.append(c/c[r<3].sum())
        S=np.array(S);co=S[:,R*ov,R*ov];k=abs(co-np.median(co))<2.5*1.4826*np.median(abs(co-np.median(co)));M=np.median(S[k],0);r=np.hypot(GX,GY);M-=np.median(M[r>8]);M[r>8.5]=0;s.R=R;s.ov=ov;s.M=M/(M[r<3].sum()/ov**2);s.npsf=int(k.sum());return s
    def P(s,x,y,X,Y): return ni.map_coordinates(s.M,[(Y-y+s.R)*s.ov,(X-x+s.R)*s.ov],order=1,cval=0)
    def fit(s,pos,c,h=6,rad=6,img=None):
        """linear fit of sources at fixed positions + tilted plane in a circle about c"""
        d=s.d if img is None else img;x0,y0=int(round(c[0])),int(round(c[1]));Y,X=np.mgrid[y0-h:y0+h+1,x0-h:x0+h+1];m=np.hypot(X-c[0],Y-c[1])<=rad;X,Y=X[m].astype(float),Y[m].astype(float)
        A=np.array([s.P(p[0],p[1],X,Y) for p in pos]+[np.ones(X.size),X-c[0],Y-c[1]]).T;v=d[Y.astype(int),X.astype(int)];q,*_=np.linalg.lstsq(A,v,rcond=None);return q,v-A@q
def shift(a,b):
    """median residual offset (pixels) of b relative to a after the Gaia WCS, and rms"""
    r,de=a.W.all_pix2world(a.s[:,0],a.s[:,1],0);p=np.array(b.W.all_world2pix(r,de,0)).T;D,j=T(b.s[:,:2]).query(p,distance_upper_bound=1.5);k=np.isfinite(D)&(a.s[:,2]>15*a.sg)
    v=b.s[j[k],:2]-p[k];m=np.median(v,0)
    for _ in range(5): q=np.hypot(*(v-m).T)<.6;m=np.median(v[q],0)
    return m,1.4826*np.median(abs(v[q]-m),0),int(q.sum())
def to(a,b,p,m): r,de=a.W.all_pix2world(*np.atleast_2d(p).T,0);return np.array(b.W.all_world2pix(r,de,0)).T+m

def common(a,b):
    m=shift(a,b)[0];p=to(a,b,a.s[:,:2],m);D,_=T(b.s[:,:2]).query(p);k=D<.7;return np.array(a.W.all_pix2world(a.s[k,0],a.s[k,1],0)).T
