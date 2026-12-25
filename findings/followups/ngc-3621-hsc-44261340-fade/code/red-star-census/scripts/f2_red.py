# night/exptime group: sky from the other dithers (offset frames preferred), register to Hubble, resample onto N-up grid 0.18"
import bz2,io,json,sys,numpy as np,warnings
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs.utils import fit_wcs_from_points
from astropy.coordinates import SkyCoord
from astropy.stats import sigma_clipped_stats
from photutils.detection import DAOStarFinder
from scipy.ndimage import map_coordinates,median_filter,zoom
from scipy.spatial import cKDTree
R,D=169.553735,-32.828286;S=0.18/3600;night,t=sys.argv[1],float(sys.argv[2])
c=np.load('hst/cat.npz');i=np.argsort(-c['f'])
r=[x for x in sorted(json.load(open('f2/ks.json')),key=lambda x:x['name']) if x['ut_datetime'][:10]==night and x['exposure_time']==t and x['observation_class']=='science']
A=[];W=[]
for x in r:
    h=fits.open(io.BytesIO(bz2.open('f2/raw/'+x['filename']).read()));A.append(h[1].data[0].astype('f4'));W.append(WCS(h[1].header).celestial)
A=np.array(A);lev=np.median(A[:,900:1150,900:1150].reshape(len(A),-1),1)
off=np.array([np.hypot((x['ra']-R)*.84,x['dec']-D)*3600>250 for x in r])
yg,xg=np.mgrid[:2048,:2048];rr=np.hypot(xg-1024,yg-1024);inf=rr<1010
flat=np.median((A/lev[:,None,None]),0);flat/=np.median(flat[inf]);good=inf&(flat>.6)&(flat<1.4)
N=740;o=WCS(naxis=2);o.wcs.ctype=['RA---TAN','DEC--TAN'];o.wcs.crval=[R,D];o.wcs.crpix=[N/2+1,N/2+1];o.wcs.cd=[[-S,0],[0,S]]
yy,xx=np.mgrid[:N,:N];ra,de=o.all_pix2world(xx,yy,0);out=[]
for k,x in enumerate(r):
    if off[k]: continue
    sel=[j for j in range(len(r)) if j!=k and (off[j] or off.sum()<2)]
    sel=sorted(sel,key=lambda j:abs(j-k))[:8]
    if len(sel)<1: print(x['name'],'nosky');continue
    sky=np.median(A[sel]/lev[sel][:,None,None],0) if len(sel)>1 else A[sel[0]]/lev[sel[0]]
    q=(A[k]-sky*lev[k])/np.where(good,flat,1);q[~good]=0
    bg=zoom(median_filter(q[::8,::8],25),8,order=1);q=np.where(good,q-bg,0)
    x1,y1=W[k].all_world2pix(R,D,0);sd=sigma_clipped_stats(q[good][::7])[2]
    tt=DAOStarFinder(fwhm=4.5,threshold=5*sd)(q,mask=~good)
    if tt is None or len(tt)<8: print(x['name'],'few',0 if tt is None else len(tt));continue
    kx='x_centroid' if 'x_centroid' in tt.colnames else 'xcentroid';tt.sort('flux',reverse=True);tt=tt[:400];P=np.c_[tt[kx],tt[kx.replace('x','y',1)]]
    sc=SkyCoord(c['ra'][i[:5000]],c['dec'][i[:5000]],unit='deg');g=np.array(W[k].all_world2pix(sc.ra.deg,sc.dec.deg,0)).T
    O=(P[:,None]-g[None,:1200]).reshape(-1,2);O=O[(abs(O)<80).all(1)];B=np.arange(-80,81,2.);hh,xe,ye=np.histogram2d(O[:,0],O[:,1],bins=[B,B]);a,b=np.unravel_index(hh.argmax(),hh.shape)
    g=g+[xe[a]+1,ye[b]+1]
    for tol in (5,3,2,1.5,1.5):
        dd,j=cKDTree(g).query(P);m=dd<tol
        if m.sum()<6: break
        w=fit_wcs_from_points(P[m].T,sc[j[m]],projection='TAN');g=np.array(w.all_world2pix(sc.ra.deg,sc.dec.deg,0)).T
    if m.sum()<6: print(x['name'],'nomatch',m.sum(),hh.max());continue
    X,Y=w.all_world2pix(ra,de,0);im=map_coordinates(q,[Y,X],order=3).astype('f4');gd=map_coordinates(good.astype('f4'),[Y,X],order=1);im[gd<.99]=np.nan;im/=t
    out.append(im);tx,ty=w.all_world2pix(R,D,0)
    print(x['name'],'pk %d'%hh.max(),'n',m.sum(),'rms" %.3f'%(.18*np.sqrt((dd[m]**2).mean())),'scale %.4f'%(np.sqrt(abs(np.linalg.det(w.wcs.cd if w.wcs.has_cd() else w.pixel_scale_matrix)))*3600),'tgt %.0f %.0f'%(tx,ty),'sd/s %.2f'%(sd/t),'sky/s %.0f'%(lev[k]/t),'nsky',len(sel))
if out: hd=o.to_header();hd['EXPTIME']=t;fits.writeto(f'f2/s_{night}_{t:.0f}.fits',np.array(out),hd,overwrite=True)
