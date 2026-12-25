# honest chance rate: how often does an unrelated Hubble star of similar brightness show such a drop?
import sys,io,contextlib;sys.path.insert(0,'code')
src=open('code/r3.py').read().split("for ref in ('2008','2000'):")[0];exec(src)
cat_src=open('code/r3.py').read().split('def cat():')[1].split('C=cat()')[0];exec('def cat():'+cat_src)
C=cat();amp,rr,H,K,res=go('2008',30,4);X,Y=we.all_world2pix(C[:,0],C[:,1],0);X-=150-H;Y-=150-H;d=np.hypot(X-H,Y-H)*.332
I8,w8=G('2008');T=regrid(I8,w8,we,n)[150-H:150+H+1,150-H:150+H+1];E_=E[150-H:150+H+1,150-H:150+H+1]
v=map_coordinates(amp,[Y,X],order=1);t=amp[H,H]
for lo,hi in ((.5,1.2),(1.2,3),(3,8),(8,1e4)):
    m=(C[:,3]>lo)&(C[:,3]<hi)&(d>1.5)&(d<26);print(f'stars F814W {lo}-{hi} uJy: n {m.sum()} drop>={t:.2f}: {(v[m]>=t).sum()}  sd {1.48*np.median(abs(v[m]-np.median(v[m]))):.2f}')
# independent peaks this large, and whether they sit on bright stars
from scipy.ndimage import maximum_filter
pk=(amp==maximum_filter(amp,7))&(amp>=t)&(rr<27)&(rr>1.5);j,i=np.where(pk);print('independent peaks >= target:',len(i),'in area/PSF cells ~',int(np.pi*27**2/(np.pi*.5**2)))
br=C[C[:,3]>5];Xb,Yb=we.all_world2pix(br[:,0],br[:,1],0);Xb-=150-H;Yb-=150-H
near=[np.min(np.hypot(Xb-a,Yb-b))*.332 for a,b in zip(i,j)];print('of these within 1.0" of a >5 uJy star:',sum(q<1.0 for q in near),'| amplitudes',np.round(sorted(amp[pk])[::-1][:14],2));xt,yt=H,H;print('nearest >5uJy star to target "',np.min(np.hypot(Xb-H,Yb-H))*.332)
# the two EMMI frames separately
for f in ('emmi/r_1-28T071513.fits','emmi/r_1-28T072141.fits'):
    h=fits.open(f)[0];q=__import__('stack_look').psf(h.data,WCS(h.header),hw=7);c0=h.data.shape[0]//2;E=((h.data-np.nanmedian(h.data))/q[3]).astype(float)[c0-150:c0+150,c0-150:c0+150];a2,r2,H2,*_=go('2008',30,4);c=a2[(r2>2)&(r2<27)];print(f,'diff %.2f +- %.2f'%(a2[H2,H2],1.48*np.median(abs(c-np.median(c)))))
