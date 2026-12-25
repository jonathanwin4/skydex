# one later visit: register to each 2003 catalogue, forced photometry at 2003 stars, and new detections forced back in 2003
import sys,urllib.request,os,json,numpy as np,warnings
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
from photutils.detection import DAOStarFinder
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
from scipy.ndimage import median_filter,zoom,map_coordinates
v=sys.argv[1];m=[x for x in json.load(open('hst/svm.json')) if x['filters']=='F814W' and f'_{v}_acs' in x['obs_id']][0]
p=f'hst/late/_{v}.fits';urllib.request.urlretrieve('https://mast.stsci.edu/api/v0.1/Download/file?uri='+m['dataURL'],p)
h=fits.open(p,memmap=False);H0,H=h[0].header,h[1].header;d=h['SCI'].data.astype('f4');wt=h['WHT'].data.astype('f4');w=WCS(H);os.remove(p)
k=H.get('PHOTFLAM',H0.get('PHOTFLAM'))*H.get('PHOTPLAM',H0.get('PHOTPLAM'))**2/2.99792458e18*1e29;d=np.where(wt>0,d*k,np.nan);x=np.nan_to_num(d);g=wt>.3*np.median(wt[wt>0])
bg=zoom(median_filter(x[::4,::4],13),4,order=1);b=np.zeros_like(x);yy,xx=min(b.shape[0],bg.shape[0]),min(b.shape[1],bg.shape[1]);b[:yy,:xx]=bg[:yy,:xx];s=x-b
sd=1.48*np.median(abs(s[g][::17]-np.median(s[g][::17])));t=DAOStarFinder(fwhm=2.3,threshold=6*sd)(s,mask=~g);kx='x_centroid' if 'x_centroid' in t.colnames else 'xcentroid';Q=np.c_[t[kx],t[kx.replace('x','y',1)]];qf=np.array(t['flux'])
def ph(D,P):
    a=CircularAperture(P,2.5);D=np.nan_to_num(D);f=aperture_photometry(D,a)['aperture_sum'];bb=ApertureStats(D,CircularAnnulus(P,6,10)).median;return np.array(f-bb*a.area)
def poly(P,o,C=None):
    u,q=(P-2500)/2500.,None;A=np.c_[np.ones(len(u)),u,u[:,0]**2,u[:,0]*u[:,1],u[:,1]**2];return A
for bn in ('08','07'):
    B=np.load(f'hst/base_{bn}.npz');X,Y=w.all_world2pix(B['ra'],B['dec'],0);P=np.c_[X,Y];i=np.round(P).astype(int);ins=(i[:,0]>12)&(i[:,1]>12)&(i[:,0]<d.shape[1]-12)&(i[:,1]<d.shape[0]-12);ins[ins]=g[i[ins,1],i[ins,0]]
    if ins.sum()<800: print(v,bn,'overlap too small',ins.sum());continue
    br=ins&(B['fi']>1.);T=cKDTree(Q);O=(Q[np.argsort(-qf)[:4000]][:,None]-P[br][np.argsort(-B['fi'][br])[:4000]][None]).reshape(-1,2);O=O[(abs(O)<25).all(1)];e=np.arange(-25,25.1,.5);hh,xe,ye=np.histogram2d(O[:,0],O[:,1],bins=[e,e]);a,c=np.unravel_index(hh.argmax(),hh.shape);sh=np.array([xe[a]+.25,ye[c]+.25])
    PP=P+sh
    for tol in (1.5,1.,.7,.5):
        dd,j=T.query(PP[br]);ok=dd<tol;C=np.linalg.lstsq(poly(P[br][ok],2),Q[j[ok]]-P[br][ok],rcond=None)[0];PP=P+poly(P,2)@C
    f=np.full(len(P),np.nan);f[ins]=ph(d,PP[ins]);r=f/B['fi'];z=np.median(r[br&(B['fi']>3)&(B['fi']<30)])
    # reverse: new detections, forced in 2003
    I=fits.open(f'hst/base_{bn}_i.fits')[0];wb=WCS(I.header);inv=np.linalg.lstsq(poly(Q,2)*0+poly(Q,2),Q*0,rcond=None)[0]
    Q0=Q-poly(Q,2)@C;Q0=Q-poly(Q0,2)@C;ra,de=w.all_pix2world(Q0[:,0],Q0[:,1],0);qx,qy=wb.all_world2pix(ra,de,0);qi=np.round(np.c_[qx,qy]).astype(int);n=(qi>12).all(1)&(qi[:,0]<I.data.shape[1]-12)&(qi[:,1]<I.data.shape[0]-12);n[n]=np.isfinite(I.data[qi[n,1],qi[n,0]])
    q03=np.full(len(Q),np.nan);q03[n]=ph(I.data,np.c_[qx,qy][n]);q23=np.full(len(Q),np.nan);q23[n]=ph(d,Q[n])
    np.savez(f'hst/late/f_{v}_{bn}.npz',f=f/z,ins=ins,px=PP[:,0],py=PP[:,1],mjd=m['t_min'],sd=sd/z,zp=z,nra=ra[n],nde=de[n],n03=q03[n],n23=q23[n]/z,nsh=np.array(t['sharpness'])[n],npx=Q[n])
    print(v,bn,'MJD %.0f'%m['t_min'],'overlap',ins.sum(),'shift px',sh,'match rms" %.4f'%(.04*np.sqrt((dd[ok]**2).mean())),'scale %.3f'%z,'scatter %.3f'%(1.48*np.median(abs(r[br&(B['fi']>3)]/z-1))),'pix sd %.4f'%(sd/z))
fits.writeto(f'hst/late/{v}.fits',d.astype('f4'),w.to_header(),overwrite=True)
