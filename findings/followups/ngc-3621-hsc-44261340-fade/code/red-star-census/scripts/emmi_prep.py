import subprocess,io,sys,glob,numpy as np,warnings,itertools
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs.utils import fit_wcs_from_points
from astropy.coordinates import SkyCoord
from astropy.stats import sigma_clipped_stats
from photutils.detection import DAOStarFinder
from scipy.ndimage import map_coordinates,median_filter,zoom
from scipy.spatial import cKDTree
R,D=169.553735,-32.828286
c=np.load('hst/cat.npz');i=np.argsort(-c['f'])
def rd(f): 
    h=fits.open(io.BytesIO(subprocess.run(['gzip','-dc',f],capture_output=True).stdout));return h[0].header,[e.data.astype('f4') for e in h[1:]]
fl=[rd(f)[1] for f in sorted(glob.glob('emmi/EMMI.2004-01-28*'))];print('flat lev',[[float(np.median(q)) for q in f] for f in fl][:1])
print('edge cols',[np.round(np.median(fl[0][k],0)[[0,3,6,8,12,-12,-8,-6,-3,-1]]) for k in range(4)])
for f in sorted(glob.glob('emmi/sci*')):
    H,A=rd(f);print(f,'edge',[np.round(np.median(a,0)[[0,3,6,8,12,-12,-8,-6,-3,-1]]) for a in A][:4]);S=.332/3600;best=None
    for k,a in enumerate(A):
        # overscan-free bias estimate from the 7-px prescan side
        e=np.median(a,0);pre=np.median(a[:,:6]) if e[3]<e[60]-20 else np.median(a[:,-6:])
        F=[];
        for q in fl:
            z=q[k];e2=np.median(z,0);b=np.median(z[:,:6]) if e2[3]<e2[60]*.5 else np.median(z[:,-6:]);z=z-b;F.append(z/np.median(z[300:1700,100:400]))
        F=np.median(F,0);d=(a-pre)/np.where((F>.5)&(F<1.6),F,1);ok=np.zeros(d.shape,bool);ok[10:-10,14:-14]=True;ok&=(F>.5)&(F<1.6)
        bg=zoom(median_filter(d[::4,::4],21),4,order=1);q=np.zeros_like(d);yy=min(bg.shape[0],d.shape[0]);xx=min(bg.shape[1],d.shape[1]);q[:yy,:xx]=d[:yy,:xx]-bg[:yy,:xx]
        sd=sigma_clipped_stats(q[ok][::3])[2];t=DAOStarFinder(fwhm=3,threshold=6*sd)(q,mask=~ok);t.sort('flux',reverse=True);t=t[:300];kx='x_centroid' if 'x_centroid' in t.colnames else 'xcentroid';P=np.c_[t[kx],t[kx.replace('x','y',1)]]
        g0=np.c_[(c['ra'][i[:700]]-R)*np.cos(np.radians(D)),c['dec'][i[:700]]-D]/S
        for par in (1,-1):
            for th in np.arange(0,360,10):
              for dth in (-1,0,1):
                an=np.radians(th+dth*1.);u=np.c_[par*(g0[:,0]*np.cos(an)-g0[:,1]*np.sin(an)),g0[:,0]*np.sin(an)+g0[:,1]*np.cos(an)]
                if th%10 or th not in(0,80,90,100,170,180,190,260,270,280,350,10): continue
                o=(P[:,None]-u[None]).reshape(-1,2);B=np.arange(-600,2700,3.);hh,xe,ye=np.histogram2d(o[:,0],o[:,1],bins=[B,B]);v=hh.max()
                if best is None or v>best[0]: a1,b1=np.unravel_index(hh.argmax(),hh.shape);best=(v,k,par,an,np.array([xe[a1]+1.5,ye[b1]+1.5]),P,d,ok,sd,np.median(d[ok]))
    v,k,par,an,o,P,d,ok,sd,sky=best;sc=SkyCoord(c['ra'][i[:4000]],c['dec'][i[:4000]],unit='deg')
    g0=np.c_[(sc.ra.deg-R)*np.cos(np.radians(D)),sc.dec.deg-D]/S;g=np.c_[par*(g0[:,0]*np.cos(an)-g0[:,1]*np.sin(an)),g0[:,0]*np.sin(an)+g0[:,1]*np.cos(an)]+o
    for tol in (6,4,2.5,1.5,1):
        dd,j=cKDTree(g).query(P);m=dd<tol
        if m.sum()<6: break
        w=fit_wcs_from_points(P[m].T,sc[j[m]],projection='TAN');g=np.array(w.all_world2pix(sc.ra.deg,sc.dec.deg,0)).T
    tx,ty=w.all_world2pix(R,D,0);print(f[-22:],'peak',v,'ext',k,'par',par,'rot',np.degrees(an),'n',m.sum(),'rms"',.332*np.sqrt((dd[m]**2).mean()),'tgt',float(tx),float(ty),'shape',d.shape,'sky',sky,'sd',sd)
    N=400;s=.332/3600;wo=WCS(naxis=2);wo.wcs.ctype=['RA---TAN','DEC--TAN'];wo.wcs.crval=[R,D];wo.wcs.crpix=[N/2+1,N/2+1];wo.wcs.cd=[[-s,0],[0,s]]
    y,x=np.mgrid[:N,:N];ra,de=wo.all_pix2world(x,y,0);X,Y=w.all_world2pix(ra,de,0);im=map_coordinates(np.nan_to_num(d),[Y,X],order=3).astype('f4');gd=map_coordinates(ok.astype('f4'),[Y,X],order=1);im[gd<.99]=np.nan
    fits.writeto('emmi/r_'+f[-18:-7]+'.fits',im,wo.to_header(),overwrite=True)
