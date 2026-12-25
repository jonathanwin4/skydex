"""Scene model: Gaia DR3 stars x a PSF fitted to each sector's median image. Gives dilution per aperture, and a PSF light curve."""
import sys,numpy as np,pandas as pd; sys.path.insert(0,__file__.rsplit('/',1)[0] if '/' in __file__ else '.'); from photometry import load,STAR
from astropy.wcs import WCS
from scipy.optimize import least_squares
t,s=sys.argv[1],int(sys.argv[2]); L=load(t,s); F,T,q=L['F'],L['T'],L['q']; ny,nx=F.shape[1:]
nb=pd.read_csv({'447960604':'gaia/nb447.csv','282901810':'gaia/nb282.csv'}[t]); ra,de=STAR[t]
c=(nb.phot_bp_mean_mag-nb.phot_rp_mean_mag).fillna(1.6).clip(-.2,3.5); G=nb.phot_g_mean_mag
nb['T']=G-0.00522555*c**3+0.0891337*c**2-0.633923*c+0.0324473
nb['sep']=3600*np.hypot((nb.ra-ra)*np.cos(np.radians(de)),nb.dec-de); nb=nb[nb['T']<20].sort_values('sep').reset_index(drop=True)
X,Y=WCS(L['w']).all_world2pix(nb.ra.values,nb.dec.values,0); f=10**(-.4*(nb['T'].values-nb['T'][0]))
k=(X>-4)&(X<nx+3)&(Y>-4)&(Y<ny+3); X,Y,f,sep,Tm=X[k],Y[k],f[k],nb.sep.values[k],nb['T'].values[k]
O=5; g=(np.arange(nx*O)+.5)/O-.5; gx,gy=np.meshgrid(g,g)
def psf1(x0,y0,p):
    # two concentric elliptical Gaussians + a Moffat-like wing; unit total
    a,b,r,wr,wf=p; u=gx-x0; v=gy-y0
    z=(u*u*a+v*v*b+2*r*np.sqrt(a*b)*u*v); G1=np.exp(-.5*z)*np.sqrt(a*b*(1-r*r))/(2*np.pi)
    h=wr*wr; be=2.5; M=(be-1)/(np.pi*h)*(1+(u*u+v*v)/h)**(-be)
    I=(1-wf)*G1+wf*M; return I.reshape(ny,O,nx,O).mean((1,3))
ok=(q==0)&np.isfinite(T)&np.isfinite(F).all((1,2)); med=np.median(F[ok],0)
yy,xx=np.mgrid[:ny,:nx]
near=np.argsort(-f)[:]
def parts(p):
    dx,dy=p[0],p[1]; sh=p[2:7]
    big=np.where((f>.004)|(sep<45))[0]; tar=psf1(X[0]+dx,Y[0]+dy,sh); oth=np.zeros((ny,nx))
    for i in big:
        if i: oth+=f[i]*psf1(X[i]+dx,Y[i]+dy,sh)
    return tar,oth
def lin(p):
    tar,oth=parts(p); A=np.column_stack([(tar+oth).ravel(),np.ones(nx*ny),xx.ravel()-nx/2,yy.ravel()-ny/2]); return A
sig=np.sqrt(np.maximum(med,1))*.0+np.sqrt(med*.02**2*med+ (0.01*np.median(med))**2)
def res(p):
    A=lin(p); w=1/sig.ravel(); c=np.linalg.lstsq(A*w[:,None],med.ravel()*w,rcond=None)[0]; return np.clip((A@c-med.ravel())*w,-20,20)
r=least_squares(res,[0,0,1/.7**2,1/.7**2,0,1.5,.2],bounds=([-.6,-.6,.4,.4,-.8,.4,0],[.6,.6,12,12,.8,5,.8]),diff_step=1e-3,loss='soft_l1')
tar,oth=parts(r.x); A=lin(r.x); w=1/sig.ravel(); c=np.linalg.lstsq(A*w[:,None],med.ravel()*w,rcond=None)[0]; mod=(A@c).reshape(ny,nx)
dist=np.hypot(xx-L['x'],yy-L['y']); far=dist>3.5; sel=far&(med<np.nanpercentile(med[far],50))
print(t,'S%d'%s,'shift %.2f %.2f'%tuple(r.x[:2]),'shape',np.round(r.x[2:],2),'target flux %.0f'%c[0],'T-mag expected ratio; rms frac resid within 3px %.3f'%(np.std((med-mod)[dist<3])/tar.max()/c[0]))
D={}
for rr in(1.0,1.5,2.0):
    ap=np.clip(rr+.5-dist,0,1); ta=(tar*ap).sum()-np.median(tar[sel])*ap.sum(); tot=((tar+oth)*ap).sum()-np.median((tar+oth)[sel])*ap.sum()
    # direct empirical total: observed median image, same background estimate
    obs=(med*ap).sum()-np.median(med[sel])*ap.sum(); D[rr]=ta/tot; print('   r=%.1f target share (model) %.3f; model/observed aperture flux %.3f'%(rr,ta/tot,c[0]*tot/obs))
# PSF photometry: target, neighbours <2.5px grouped fixed ratio, plane; box 9x9 px
box=dist<4.2; M=np.column_stack([tar[box],oth[box],np.ones(box.sum()),(xx-L['x'])[box],(yy-L['y'])[box]]); W=1/np.sqrt(np.maximum(med[box],1)+20)
# hold neighbour flux fixed at the Gaia ratio (varying it per frame adds noise)
Fr=F[:,box]-c[0]*oth[box]; M2=M[:,[0,2,3,4]]*W[:,None]; P=np.linalg.pinv(M2); fl=(np.nan_to_num(Fr)*W)@P.T
bg_ok=np.isfinite(F[:,box]).all(1); fl[~bg_ok]=np.nan
np.savez(f'psf_{t}_{s}.npz',T=T,q=q,f=fl[:,0],share=np.array([D[1.0],D[1.5],D[2.0]]))
