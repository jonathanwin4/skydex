import sys,glob,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS;from scipy.optimize import least_squares
B=sys.argv[1];K=int(sys.argv[2]);RA,DE,TAG=(float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]) if len(sys.argv)>3 else (281.224703,-8.538084,'t');i=90858;M={'zg':'gPSFMag','zr':'rPSFMag','zi':'iPSFMag'}[B]
p=pd.read_csv(f'dl/st_{i}.csv').replace(-999,np.nan);p=p[(p.primaryDetection==1)&(p.rPSFMag<21.5)&p[M].notna()];p['m0']=p.rPSFMag;p['rPSFMag']=p[M];p=p.reset_index(drop=True)
g=lambda dx,dy,s,b:(b-1)/(np.pi*s*s)*(1+(dx*dx+dy*dy)/s/s)**-b
R=[]
for f in sorted(glob.glob(f'cut/{B}_*'))[K::3]:
    try:h=fits.open(f)[0]
    except Exception:continue
    m=h.data.astype(float);w=WCS(h.header)
    if m.shape[0]<60 or m.shape[1]<60: continue
    m=np.nan_to_num(m,nan=np.nanmedian(m));x,y=w.all_world2pix(p.raStack,p.decStack,0);X,Y=map(float,w.all_world2pix(RA,DE,0))
    def fit(px,py,q,rad,sh=(0,0)):
        x0,y0=int(round(px)),int(round(py));k=rad
        if x0-k<0 or y0-k<0 or x0+k>=m.shape[1] or y0+k>=m.shape[0]: return None
        yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1];d=np.hypot(x-px,y-py);n=np.where((d>1.)&(d<k+3))[0]
        A=np.array([g(xx-px-sh[0],yy-py-sh[1],*q).ravel()]+[g(xx-x[j]-sh[0],yy-y[j]-sh[1],*q).ravel() for j in n]+[np.ones(xx.size)]).T;v=m[yy,xx].ravel();s,*_=np.linalg.lstsq(A,v,rcond=None);return s[0],(v-A@s)
    c=[j for j in range(len(p)) if 14.5<p.rPSFMag[j]<17.8 and np.hypot(x[j]-X,y[j]-Y)>8 and 12<x[j]<m.shape[1]-12 and 12<y[j]<m.shape[0]-12 and not ((np.hypot(x-x[j],y-y[j])<5)&(np.hypot(x-x[j],y-y[j])>.5)&(p.rPSFMag<p.rPSFMag[j]+2.5)).any()]
    c=sorted(c,key=lambda j:p.rPSFMag[j])[:12]
    if len(c)<4: continue
    def res(t):
        o=[]
        for j in c:
            a=fit(x[j],y[j],(abs(t[0])+.3,abs(t[1])+1.5),4,t[2:]);o.append(a[1]/max(abs(a[0]),1) if a else np.zeros(81))
        return np.concatenate(o)
    t=least_squares(res,[1.3,1.5,0,0],loss='soft_l1',f_scale=.003,max_nfev=25).x;q=(abs(t[0])+.3,abs(t[1])+1.5)
    z=np.array([p.rPSFMag[j]+2.5*np.log10(max(fit(x[j],y[j],q,4,t[2:])[0],1e-3)) for j in c]);zp=np.median(z);s=1.4826*np.median(abs(z-zp))
    a,_=fit(X,Y,q,5,t[2:]);mad=1.4826*np.median(abs(m-np.median(m)));e=mad*np.sqrt(4*np.pi*(q[0]*np.sqrt(2**(1/q[1])-1)*2/2.355)**2)*1.2
    yr=2000+(h.header['OBSJD']-2451545)/365.25;R.append((yr,zp-2.5*np.log10(a) if a>0 else np.nan,1.0857*e/max(a,1),s,len(c)))
pd.DataFrame(R,columns='yr mag err zps n'.split()).to_csv(f'out_{TAG}_{B}_{K}.csv',index=False)
