import sys;sys.path.insert(0,'code')
from scene import *
from stack_look import psf
import glob,csv,json
bad=('2024-05-18','2024-12-17','2024-12-18','2025-06-06','2025-06-07','2025-06-28','2026-01-17_15')
F=[f for f in sorted(glob.glob('f2/s_*')) if not any(b in f for b in bad)]
# VHS calibrators
V=[r for r in csv.DictReader(open('vhs.csv'))];V=[(float(r['RA2000']),float(r['DEC2000']),float(r['KSAPERMAG3']),float(r['KSAPERMAG3ERR'])) for r in V if r['KSAPERMAG3'] not in('','-999999500.0') and 12.5<float(r['KSAPERMAG3'])<17.3 and 0<float(r['KSAPERMAG3ERR'])<.1 and r['MERGEDCLASS']=='-1'];V=np.array(V);print('VHS stars',len(V))
A=[];W=[];Z=[];T=0;info=[]
for f in F:
    h=fits.open(f)[0];w=WCS(h.header).celestial;t=h.header['EXPTIME'];X,Y=w.all_world2pix(V[:,0],V[:,1],0);yy,xx=np.mgrid[-14:15,-14:15];rr=np.hypot(xx,yy)*.18
    for a in h.data:
        z=[]
        for x,y,m,e in zip(X,Y,V[:,2],V[:,3]):
            i,j=int(round(x)),int(round(y))
            if not(16<i<724 and 16<j<724): continue
            s=a[j-14:j+15,i-14:i+15]
            if not np.isfinite(s).all(): continue
            fl=(s[rr<1.4]-np.median(s[(rr>1.8)&(rr<2.5)])).sum();z.append(fl/(666.8e6*10**(-.4*m)))
        z=np.array(z);q=psf(a,w,hw=8)
        if len(z)<3 or not np.isfinite(q[0]): continue
        zp=np.median(z);n=a.shape[0]//2;sd=1.48*np.nanmedian(abs(a[n-150:n+150,n-150:n+150]-np.nanmedian(a[n-150:n+150,n-150:n+150])))/zp;info.append((f[5:18],q[0],zp,sd,len(z)));A.append(a/zp);W.append(1/(sd*q[0])**2);Z.append(zp);T+=t
for i in info[::5]: print('%s fwhm %.2f zp %.2f sd %.2f n%d'%i)
I=np.array(info,dtype=object);fw=np.array([i[1] for i in info]);zp=np.array(Z);ok=(fw<.75)&(zp>.6*np.median(zp));A=np.array(A)[ok];W=np.array(W)[ok];ex=sum(float(i[0].split('_')[-1].split('.')[0]) for i,o in zip(info,ok) if o)
print('frames used',ok.sum(),'of',len(ok),'on-star exposure s',ex,'median fwhm',np.median(fw[ok]))
def comb(A,W):
    m=np.nanmedian(A,0);s=1.48*np.nanmedian(abs(A-m),0);g=np.isfinite(A)&(abs(A-m)<4*s+1e-6);w=W[:,None,None]*g;return np.where(g,A,0).__mul__(w).sum(0)/np.maximum(w.sum(0),1e-30)
rng=np.random.default_rng(1);p=rng.permutation(len(A));hd=w.to_header()
for nme,idx in (('all',p),('h1',p[::2]),('h2',p[1::2]),('best',np.where(fw[ok]<.5)[0])):
    if len(idx)<3: continue
    I=comb(A[idx],W[idx]).astype('f4');fits.writeto(f'f2/stack_{nme}.fits',I,hd,overwrite=True);print(nme,len(idx),'psf',psf(I,w,hw=8)[:3],'pix sd uJy',1.48*np.median(abs(I[220:520,220:520]-np.median(I[220:520,220:520]))))
