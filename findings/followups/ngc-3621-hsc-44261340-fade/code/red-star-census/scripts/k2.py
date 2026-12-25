import sys;sys.path.insert(0,'code')
from scene import *
from stack_look import psf
import glob,csv
bad=('2024-05-18','2024-12-17','2024-12-18','2025-06-06','2025-06-07','2025-06-28')
F=[f for f in sorted(glob.glob('f2/s_*')) if not any(b in f for b in bad)]
ref=fits.getdata('f2/stack_all.fits').astype(float);rs=gaussian_filter(ref,3);n=ref.shape[0]//2;b=slice(n-300,n+300);A=[];Q=[];E=[];nm=[]
for f in F:
    h=fits.open(f)[0];w=WCS(h.header).celestial
    for a in h.data:
        g=np.isfinite(a);x=np.where(g,a,0).astype(float);x=gaussian_filter(x,3)
        m=np.zeros(ref.shape,bool);m[b,b]=1;m&=(gaussian_filter(g.astype(float),3)>.999)&(rs>8*1.48*np.median(abs(rs[b,b]-np.median(rs[b,b]))))
        if m.sum()<200: print('skip',f,m.sum());continue
        p=np.polyfit(rs[m],x[m],1);zp=p[0];r=np.corrcoef(rs[m],x[m])[0,1];q=psf(a,w,hw=8)[0];c=a[n-150:n+150,n-150:n+150];sd=1.48*np.nanmedian(abs(c-np.nanmedian(c)))/zp
        A.append(a/zp);Q.append((q,sd,zp,r));E.append(h.header['EXPTIME']);nm.append(f[5:15])
Q=np.array(Q);E=np.array(E);ok=(Q[:,3]>.9)&(Q[:,2]>4)&np.isfinite(Q[:,0])&(Q[:,0]<.75);print('used',ok.sum(),'of',len(ok),'on-star exposure s',E[ok].sum(),'nights',len(set(np.array(nm)[ok])),'fwhm range',Q[ok,0].min(),Q[ok,0].max(),'zp range',Q[ok,2].min(),Q[ok,2].max())
A=np.array(A,dtype='f4')[ok];Q=Q[ok];W=1/(Q[:,0]*Q[:,1])**2
def comb(A,W):
    m=np.nanmedian(A,0);s=1.48*np.nanmedian(abs(A-m),0);g=np.isfinite(A)&(abs(A-m)<4*s+1e-6);w=W[:,None,None]*g;return (np.where(g,A,0)*w).sum(0)/np.maximum(w.sum(0),1e-30)
p=np.random.default_rng(1).permutation(len(A));hd=w.to_header();out={}
for k,i in (('all',p),('h1',p[::2]),('h2',p[1::2])): out[k]=comb(A[i],W[i]);fits.writeto(f'f2/final_{k}.fits',out[k].astype('f4'),hd,overwrite=True)
# absolute check against VHS
V=[(float(r['RA2000']),float(r['DEC2000']),float(r['KSAPERMAG3']),r['MERGEDCLASS']) for r in csv.DictReader(open('vhs.csv')) if r['KSAPERMAG3'] and 12<float(r['KSAPERMAG3'])<18];yy,xx=np.mgrid[-14:15,-14:15];rr=np.hypot(xx,yy)*.18
for ra,de,m,cl in V:
    x,y=w.all_world2pix(ra,de,0);i,j=int(round(float(x))),int(round(float(y)))
    if 16<i<724 and 16<j<724: s=out['all'][j-14:j+15,i-14:i+15];print('VHS',m,cl,'ratio %.2f'%((s[rr<1.4]-np.median(s[(rr>1.8)&(rr<2.5)])).sum()/(666.8e6*10**(-.4*m))),end=' | ')
print()
# compare with VLT/ISAAC Jan 2004 (star present) and Jan 2013
def rg(I):
    N=241;o=WCS(naxis=2);o.wcs.ctype=['RA---TAN','DEC--TAN'];o.wcs.crval=[R,D];o.wcs.crpix=[121,121];o.wcs.cd=[[.2/3600,0],[0,.2/3600]];y,x=np.mgrid[:N,:N];ra,de=o.all_pix2world(x,y,0);X,Y=w.all_world2pix(ra,de,0);return map_coordinates(I,[Y,X],order=3)*(.2/.18)**2
T4,T13=[np.nan_to_num(np.genfromtxt(f'vlt/ks20{k}.csv',delimiter=',')) for k in ('04','13')];s=.2;yy,xx=np.mgrid[-12:13,-12:13]
for lab in ('all','h1','h2'):
    I=rg(out[lab])
    for rad,k in ((20,4),(14,3)):
        K,r13,m,H=fit(I,T13,1,None,s,rad,k,1.2);K4,r04,m4,H=fit(I,T4,1,None,s,rad,k,1.2)
        lost=fftconvolve(T4-T13,K,mode='same')[120-12:120+13,120-12:120+13];al=fftconvolve(T4-T13,K4,mode='same')[120-12:120+13,120-12:120+13]
        fw=.47;be=2.9;a_=fw/s/2/np.sqrt(2**(1/be)-1);P=(1+(xx**2+yy**2)/a_**2)**-be*(be-1)/np.pi/a_**2
        amp,rr2=measure(r13,P,s,H,0,0);am4,_=measure(r04,P,s,H,0,0);c=amp[(rr2>1.5)&(rr2<rad-2.5)];nr=amp[(rr2>1.)&(rr2<4)];c4=am4[(rr2>1.5)&(rr2<rad-2.5)];rm=np.hypot(xx,yy)*s
        L=(lost[rm<.6]-np.median(lost[(rm>1)&(rm<2)])).sum()/P[rm<.6].sum()
        print(f'{lab} r{rad}: 2024-26 minus 2013 {amp[H,H]:+.2f} +- {1.4826*np.median(abs(c-np.median(c))):.2f} uJy (near sd {nr.std():.2f}) | minus 2004 {am4[H,H]:+.2f} +- {1.4826*np.median(abs(c4-np.median(c4))):.2f} | light lost 2004->2013 {L:.2f} uJy')
        if lab=='all' and rad==20: np.savez('f2/res.npz',I=I,r13=r13,r04=r04,T4=T4,T13=T13,amp=amp,am4=am4,P=P,H=H)
