
"""Forced measurement of a light in another telescope's photo, using the DECam off-season photos as the picture of the galaxy underneath."""
from smp import *
import pandas as pd
from scipy.ndimage import map_coordinates
C=os.environ['CS_WORKDIR']+'/.cache/'; M=pd.read_csv(C+'master.csv',dtype={'id':str,'brick':str}).set_index('id')
def xstamp(D,W,id,f,mjd,tag,pix,h=17,gain=4.):
    z=M.loc[id]; ra,dec=z.ra,z.dec; D=D.astype('f4')
    T=fits.open(C+f'trac/{z.brick}.fits',memmap=True)[1].data; fl=np.array(T['flux_'+f]); ty=np.array(T['type']); q=np.char.strip(ty.astype(str))=='PSF'; tr,td=np.array(T['ra']),np.array(T['dec'])
    cd=math.cos(math.radians(dec)); near=np.hypot((tr-ra)*cd,td-dec)<.13
    m=q&(fl>6)&(fl<900)&near&np.array(T['brick_primary'])&(np.array(T['fracflux_'+f])<.05); X,Y=W.all_world2pix(tr[m],td[m],0); F=fl[m]
    o=(X>40)&(X<D.shape[1]-40)&(Y>40)&(Y<D.shape[0]-40); X,Y,F=X[o],Y[o],F[o]; N=25; g=np.arange(-N,N+1); gx,gy=np.meshgrid(g,g); rr=np.hypot(gx,gy); st=[];R=[];off=[]
    rs=max(1.,2.2*.262/pix*.8); ap=2.36/pix; ap=min(ap,14)
    for a,b,f_ in zip(X,Y,F):
        x0,y0=int(round(a)),int(round(b)); c=D[y0-N-4:y0+N+5,x0-N-4:x0+N+5].astype(float)
        if not np.isfinite(c).all() or c.shape!=(2*N+9,2*N+9): continue
        c=c-np.median(c[[0,1,2,-1,-2,-3],:]); s=c[4+N-7:4+N+8,4+N-7:4+N+8]; yy,xx=np.mgrid[-7:8,-7:8]; dx,dy=a-x0,b-y0
        for _ in range(6):
            w=np.exp(-((xx-dx)**2+(yy-dy)**2)/2/rs**2)*s
            if w.sum()<=0: break
            dx+=2*((w*xx).sum()/w.sum()-dx)*.8; dy+=2*((w*yy).sum()/w.sum()-dy)*.8
        if not(abs(dx-(a-x0))<3 and abs(dy-(b-y0))<3): continue
        zz=map_coordinates(c,[gy+N+4+dy,gx+N+4+dx],order=3); t=zz[rr<ap].sum()
        if t<=0: continue
        st.append(zz/t); R.append(t/f_); off.append((dx-(a-x0),dy-(b-y0)))
    if len(st)<4: return None
    st,R,off=np.array(st),np.array(R),np.array(off); med=np.median(R); k=abs(R/med-1)<.2
    if k.sum()<4: return None
    P=np.median(st[k],0); P[rr>20]=0; P=np.where(rr>ap,np.clip(P,0,None),P); zp=med; P/=P[rr<ap].sum(); dx,dy=np.median(off[k],0)
    x_,y_=[float(v) for v in W.all_world2pix(ra,dec,0)]; x_+=dx; y_+=dy; x0,y0=int(round(x_)),int(round(y_)); a=np.array(W.all_world2pix([ra,ra+1/3600/cd,ra],[dec,dec,dec+1/3600],0)); J=np.c_[a[:,1]-a[:,0],a[:,2]-a[:,0]]
    b=D[max(0,y0-60):y0+61,max(0,x0-60):x0+61]; b=b[np.isfinite(b)]; sky=np.median(b); sg=1.4826*np.median(abs(b-sky)); im=D[y0-h:y0+h+1,x0-h:x0+h+1].astype(float)-sky
    if im.shape!=(2*h+1,2*h+1): return None
    bad=~np.isfinite(im); im[bad]=0; iv=1/(sg**2+(.02*np.clip(im,0,None))**2); iv[bad]=0; iv[im<-6*sg]=0
    if (iv[h-4:h+5,h-4:h+5]>0).mean()<.6: return None
    return dict(exp=tag,ccd=tag,f=f,mjd=mjd,et=0.,fwhm=2*np.sqrt((P>P.max()/2).sum()/math.pi)*pix,prop='',im=im/zp,iw=iv*zp**2,nf=1.,P=P,x=x_-x0+h,y=y_-y0+h,J=J,cut=0,zps=zp,nstar=int(k.sum()),zsc=float(1.48*np.median(abs(R[k]/med-1))),off=(float(dx*pix),float(dy*pix)))
def loadS(id):
    p=C+f'tgz/{id}.tgz'; z=M.loc[id]
    if os.path.exists(p): return load(p,z.ra,z.dec)
    return pickle.load(open(C+f'ccd/S_{id}.pkl','rb'))
def measure(id,ext,S,pre=40,post=250):
    """ext: list of stamps in one band. The galaxy underneath comes from DECam photos of other seasons."""
    z=M.loc[id]; f=ext[0]['f']; inf=pickle.load(open(C+f'inf_{id}.pkl','rb')); ref=[s for s in S if s['f']==f and not z.lo-pre<s['mjd']<z.hi+post]; R=[]
    if not ref: return None
    for s in ext:
        L=ref+[s]; B=blocks(L,inf['e'],inf['n']); pk=max(np.nanmax(q['im']) for q in L); g,fl,V=solve(B,[len(ref)],None,max(3*pk,1e-2)); g0,_,_=solve(B,[],range(len(ref)),max(3*pk,1e-2)); b=B[-1]
        # how much of the galaxy sits under the light in this photo (5 per cent of it is taken as a systematic error)
        under=abs(g0@b['Af'])/b['ff']; c2=chi2(b,g,fl[0])/b['n']; c0=chi2(b,g0,0.)/b['n']
        e=math.sqrt(V[0,0]*max(1,c2)+(.05*under)**2); R.append((id,f,s['mjd'],s['exp'],fl[0],e,c2,c0,under,s['fwhm'],s['nstar'],s['zsc'],len(ref),s['off']))
    return pd.DataFrame(R,columns='id f mjd tag flux err chi chi0 under fwhm nstar zsc nref off'.split())
