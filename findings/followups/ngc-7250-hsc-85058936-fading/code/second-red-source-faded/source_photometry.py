"""Forced photometry of HSC 66221429. Usage: python3 source_photometry.py NAME... (names in products.txt)"""
from phot import *
r,d=334.57896354880796,40.54208880575493;L=common(Im('i2'),Im('a24'))
def m(n,pos=None,out=None):
    I=Im(n);q=Im(n).keep(L).psf();h=fits.getheader(f'dl/{n}.fits').get('DATE-OBS');p=np.array([float(v) for v in I.W.all_world2pix(r,d,0)]);D,j=T(I.s[:,:2]).query(p);ref=Im('i2') if n[0] in 'ia' else Im('w97')
    det=D<2.5;c=I.s[j,:2] if det else p+np.array(shift(Im('i2'),I)[0] if n!='i2' else [0,0]);q.d=I.d;f=q.fit([c],c)[0][0]
    rs=np.random.default_rng(1);e=[]
    while len(e)<150:
        k=p+rs.uniform(-120,120,2)
        if 15<k[0]<1185 and 15<k[1]<1185 and T(I.s[:,:2]).query(k)[0]>7: e.append(q.fit([k],k)[0][0])
    s=(np.percentile(e,84)-np.percentile(e,16))/2;nJ=3631e9*10**(-.4*I.zp)/(.78 if n[0]!='a' else .82);ra,de=(float(v) for v in I.W.all_pix2world(*c,0)) if det else (np.nan,np.nan)
    print(n,h,'nJy %.0f +- %.0f'%((f-np.median(e))*nJ,s*nJ),'detected' if det else 'NOT detected','offset px %.2f'%D if det else '','pos %.6f %.6f'%(ra,de))
import sys
for n in sys.argv[1:]: m(n)
