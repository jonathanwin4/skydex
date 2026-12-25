import warnings; warnings.filterwarnings("ignore")
"""Sector mid-times from TESS SPOC 2-min light curves. usage: timing.py PLANET... (names with _)"""
import sys,glob,json,csv,numpy as np,batman,time
from astropy.io import fits
from scipy.optimize import least_squares
W=__import__('os').environ.get('TIMING_DIR','.').rstrip('/')+'/'
NEA={r['pl_name'].replace(' ','_'):r for r in csv.DictReader(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'planet_parameters.csv')))}
F=lambda r,k,d: float(r[k]) if r[k] not in('',None) else d
IW={}
for r in csv.DictReader(open(W+'iw22/3_database/table3.csv')):
    try: IW[r['System']]=(float(r['Period (days)']),float(r['T0 (BJD TDB)'])-2457000)
    except ValueError: pass
import re
def iwname(n):
    a=n.replace('_N_b','N').replace('_b','').replace('HD_','HD_')
    m=re.match(r'(WASP)-(\d+)$',a)
    if m: a='WASP-%03d'%int(m[2])
    m=re.match(r'(HAT-P|HATS|KELT|CoRoT)-(\d+)$',a)
    if m: a='%s-%02d'%(m[1],int(m[2]))
    return {'TrES-2':'TrES-2A','WASP-047':'WASP-047b'}.get(a,a)
def par(n):
    d=par0(n); k=iwname(n)
    if n=='KELT-1_b': d['P']=1.21749448; d['T0']=2455914.1628-2457000
    if k in IW: d['P'],d['T0']=IW[k]
    return d
def par0(n):
    r=NEA[n]; rp=F(r,'pl_ratror',.05); 
    if n=='TOI-2337_b': return dict(P=2.99432,T0=1793.828,rp=.03,a=3.0,b=.52,T14=6.92/24,tef=4780)
    return dict(P=F(r,'pl_orbper',0),T0=F(r,'pl_tranmid',0)-2457000,rp=rp,a=F(r,'pl_ratdor',8),b=F(r,'pl_imppar',.3),T14=F(r,'pl_trandur',3)/24,tef=F(r,'st_teff',5800))
def bm(t,rp,a,b,q1,q2,P,exp=120/86400.):
    p=batman.TransitParams();p.t0=0;p.per=P;p.rp=rp;p.a=a;p.inc=np.degrees(np.arccos(np.clip(b/a,0,1)));p.ecc=0;p.w=90
    p.limb_dark='quadratic';p.u=[2*np.sqrt(q1)*q2,np.sqrt(q1)*(1-2*q2)]
    return batman.TransitModel(p,t,supersample_factor=5,exp_time=exp).light_curve(p)
def clean37(t,y,p):
    # HAT-P-37: remove the periodic signal of a blended neighbour (fit outside transit, harmonics of its best period)
    from astropy.timeseries import LombScargle
    ph=((t-p['T0']+.5*p['P'])%p['P'])-.5*p['P']; o=np.abs(ph)>.6*p['T14']
    k=np.abs(y-np.median(y))<6*1.4826*np.median(np.abs(y-np.median(y)))
    y=y.copy()
    fr=np.linspace(3.9,4.7,8001); g=o&k; f=fr[np.argmax(LombScargle(t[g],y[g]).power(fr))]/2
    fr=np.linspace(f-.01,f+.01,801)
    def D(t,f):
        x=(t-t[0])/(t[-1]-t[0])-.5; c=[np.ones_like(t),x,x*x]
        for h in range(1,7):
            for q in (np.sin,np.cos): c+= [q(2*np.pi*h*f*t),x*q(2*np.pi*h*f*t),x*x*q(2*np.pi*h*f*t)]
        return np.array(c).T
    b=min(((np.sum((y[g]-(A:=D(t,f)[g])@np.linalg.lstsq(A,y[g],rcond=None)[0])**2),f) for f in fr[::40]))[1]
    b=min(((np.sum((y[g]-(A:=D(t,f)[g])@np.linalg.lstsq(A,y[g],rcond=None)[0])**2),f) for f in np.linspace(b-.0005,b+.0005,11)))[1]
    A=D(t,b); c=np.linalg.lstsq(A[g],y[g],rcond=None)[0]; m=A@c; clean37.f.append((float(b),float(np.std(m[g]))))
    return y-m+1
clean37.f=[]
def loadx(n):
    """extra photometry: TESS-SPOC full-frame light curves, Kepler/K2 short cadence. key -> (t,y,exposure in s)"""
    S={}
    for f in sorted(glob.glob(W+f'ffi/{n}/*.fits')+glob.glob(W+f'kep/{n}/*slc.fits')):
        with fits.open(f) as h:
            d=h[1].data; K='kep/' in f; q=d['SAP_QUALITY' if K else 'QUALITY']; ok=(q==0)&np.isfinite(d['PDCSAP_FLUX'])&np.isfinite(d['TIME'])
            t=d['TIME'][ok].astype(float); y=d['PDCSAP_FLUX'][ok].astype(float); y/=np.median(y)
            if K: t=t+2454833-2457000; assert h[1].header['TIMESYS']=='TDB'
            if len(t)<20: continue
            c=np.median(np.diff(t))*86400
            if K:  # bin 1-min to 2-min
                g=np.floor(t*720); _,i=np.unique(g,return_inverse=True); nn=np.bincount(i); t=np.bincount(i,t)/nn; y=np.bincount(i,y)/nn; y=y[nn==2]; t=t[nn==2]; c=120
                if len(t)<200: continue
            key=('K%02d'%len(S)) if K else 1000+int(f[-12:-8]); S[key]=(t,y,c)
    return S
def load(n):
    S={}
    for f in sorted(glob.glob(W+f'lc/{n}/*lc.fits')):
        with fits.open(f) as h:
            d=h[1].data; ok=(d['QUALITY']==0)&np.isfinite(d['PDCSAP_FLUX'])&np.isfinite(d['TIME'])
            t=d['TIME'][ok].astype(float); y=d['PDCSAP_FLUX'][ok].astype(float); y=y/np.median(y); y=clean37(t,y,par(n)) if n=='HAT-P-37_b' else y; S[int(h[0].header['SECTOR'])]=(t,y)
    return S
def detrend(X,y,m,deg):
    A=np.vander(X,deg+1,increasing=True)*m[:,None]; c,*_=np.linalg.lstsq(A,y,rcond=None); return A@c
class T:   # template on a fine grid
    def __init__(s,sh,P,hw):
        s.g=np.arange(-hw-.05,hw+.05,10/86400.); s.m=bm(s.g,*sh,P)
    def __call__(s,x): return np.interp(x,s.g,s.m)
def TE(sh,P,hw,exp):
    o=T.__new__(T); o.g=np.arange(-hw-.05,hw+.05,10/86400.); o.m=bm(o.g,*sh,P,exp/86400.); return o
def windows(S,p,ref,P):
    hw=min(p['T14']*.5+max(1.5/24,.5*p['T14']),.47*P); o=[]
    for s,(t,y) in S.items():
        for E in range(int(np.floor((t[0]-ref(0))/P))-1,int(np.ceil((t[-1]-ref(0))/P))+2):
            c=ref(E); m=np.abs(t-c)<hw
            if m.sum()<30: continue
            x=t[m]-c; h=.5*p['T14']
            if (np.abs(x)<h).sum()<.75*2*h*720 or (x<-h).sum()<12 or (x>h).sum()<12: continue
            if ((x<0)&(x>-h-.01)).sum()<.75*(h+.01)*720 or ((x>0)&(x<h+.01)).sum()<.75*(h+.01)*720: continue
            o.append([s,E,c,t[m],y[m]])
    return o,hw
def chi(ws,tm,ref,d,deg):   # normalised residual vector for offset d
    r=[]
    for s,E,c,t,y,sg in ws:
        x=t-ref(E); m=tm(x-d); r.append((y-detrend(t-c,y,m,deg))/sg)
    return np.concatenate(r)
def fitoff(ws,tm,ref,deg,lim):
    def f(d): return np.sum(chi(ws,tm,ref,d,deg)**2)
    g=np.linspace(-lim,lim,int(2*lim*1440/2)+1); v=[f(d) for d in g]; d=g[int(np.argmin(v))]; st=1/1440.
    for _ in range(5):
        a,b0,c=f(d-st),f(d),f(d+st); cur=a-2*b0+c
        if cur<=0: st*=2; continue
        d+=np.clip(.5*(a-c)/cur,-2,2)*st; st=max(st/3,8/86400.)
    h=15/86400.; r=chi(ws,tm,ref,d,deg); j=(chi(ws,tm,ref,d+h,deg)-chi(ws,tm,ref,d-h,deg))/(2*h)
    jj=np.sum(j*j); e=np.std(r)/np.sqrt(jj); n=len(r)
    pb=np.std(np.fft.irfft(np.conj(np.fft.rfft(j))*np.fft.rfft(r),n)/jj)
    return d,e,max(e,pb)
def lin(E,T_,e):
    A=np.c_[np.ones(len(E)),E];w=1/np.asarray(e);C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));return C@((A*w[:,None]).T@(np.asarray(T_)*w))
def run(n,deg=1,tag='',S=None,inj=None):
    p=par(n); S=S or load(n); P=p['P']; T0=p['T0']
    u1=.35 if p['tef']<6500 else .25; u2=.22; sh=np.array([p['rp'],p['a'],p['b'],(u1+u2)**2,.5*u1/(u1+u2)]); q0=sh[3:].copy()
    ref=lambda E:T0+P*E
    lim=60/1440. if n in('TOI-2337_b','HD_97658_b','WASP-161_b','XO-3_b','HAT-P-51_b','HAT-P-53_b') else 25/1440.
    for it in range(4):
        ws,hw=windows(S,p,ref,P); tm=T(sh,P,hw+lim)
        ws=[w+[1.0] for w in ws]; k=[]
        for w in ws: w[5]=max(np.std(np.diff(w[4]))/1.414,1e-6)
        secs=sorted({w[0] for w in ws}); off={}
        for s in secs: off[s]=fitoff([w for w in ws if w[0]==s],tm,ref,deg,lim if it==0 else 10/1440.)
        # clip
        for w in ws:
            x=w[3]-ref(w[1]); m=tm(x-off[w[0]][0]); r=w[4]-detrend(w[3]-w[2],w[4],m,deg); sg=1.4826*np.median(np.abs(r)); g=np.abs(r)<4.5*sg
            w[3],w[4]=w[3][g],w[4][g]
        Em={s:int(round(np.mean([w[1] for w in ws if w[0]==s]))) for s in secs}
        if len(secs)>1:
            E=np.array([Em[s] for s in secs]);Tc=np.array([ref(Em[s])+off[s][0] for s in secs]);e=np.array([off[s][2] for s in secs])
            c=lin(E-E[0],Tc,np.hypot(e,20/86400.)); P2=c[1]; T2=c[0]-E[0]*c[1]
        else: P2,T2=P,T0+off[secs[0]][0]
        # shape
        X=np.concatenate([w[3]-ref(w[1])-off[w[0]][0] for w in ws]); Y=[];Z=[]
        for w in ws:
            x=w[3]-ref(w[1])-off[w[0]][0]; m=tm(x); Y.append(w[4]/(detrend(w[3]-w[2],w[4],m,deg)/m)); Z.append(np.full(len(x),w[5]**-2))
        Y=np.concatenate(Y);Z=np.concatenate(Z); g=np.round(X*720).astype(int);_,i=np.unique(g,return_inverse=True)
        B=np.bincount(i,Z);bx=np.bincount(i,Z*X)/B;by=np.bincount(i,Z*Y)/B
        def res(v): return np.r_[(by-bm(bx-v[7],*v[:5],P)*(v[5]+v[6]*bx))*np.sqrt(B),(v[3]-q0[0])/.12,(v[4]-q0[1])/.12,(v[1]-p['a'])/(.1*p['a'])]
        lo=[.005,1.3,0,.001,.001,.9,-1,-.02];hi=[.3,40,1.1,.999,.999,1.1,1,.02]
        q=least_squares(res,np.clip(np.r_[sh,1,0,0],np.array(lo)+1e-6,np.array(hi)-1e-6),bounds=(lo,hi),x_scale=[.01,1,.1,.1,.1,1e-4,1e-3,1e-3]); sh=q.x[:5]; cr=np.sum(res(q.x)[:-3]**2)/max(1,len(bx)-8)
        if it<3: P,T0=P2,T2; ref=(lambda T0,P:lambda E:T0+P*E)(T0,P)
    ws,hw=windows(S,p,ref,P)
    out=[];ind=[];tm=T(sh,P,hw+.03)
    for s in sorted({w[0] for w in ws}):
        g=[]
        for w in ws:
            if w[0]!=s: continue
            w=w+[np.std(np.diff(w[4]))/1.414]; x=w[3]-ref(w[1]); m=tm(x-off.get(s,(0,))[0]); r=w[4]-detrend(w[3]-w[2],w[4],m,deg); sg=1.4826*np.median(np.abs(r)); k=np.abs(r)<4.5*sg
            w[3],w[4]=w[3][k],w[4][k]; g.append(w)
        d,e0,e=fitoff(g,tm,ref,deg,10/1440.); q=[(w[1],*fitoff([w],tm,ref,deg,20/1440.)) for w in g]
        x2=np.sum([((a[1]-d)/a[3])**2 for a in q])/max(1,len(q)-1)
        E=int(round(np.average([a[0] for a in q],weights=[a[3]**-2 for a in q])))
        out.append(dict(sector=s,E=E,T=2457000+ref(E)+d,e_white=e0,e=e,n=len(g),x2=x2)); ind+=[dict(sector=s,E=a[0],T=2457000+ref(a[0])+a[1],e=a[3]) for a in q]
    for key,(t,y,cad) in loadx(n).items():
        g=[];per=cad/86400.; T.exp=cad if cad>150 else 120
        hx=max(hw,min(.5*p['T14']+.12,.47*P)); tx=TE(sh,P,hx+.03,cad if cad>150 else 120); h=.5*p['T14']
        for E in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
            c=ref(E); m=np.abs(t-c)<hx; x=t[m]-c
            if len(x)<8 or (np.abs(x)<h).sum()<.7*2*h/per or (x<-h).sum()<3 or (x>h).sum()<3: continue
            r=y[m]-detrend(x,y[m],tx(x),deg); sg=1.4826*np.median(np.abs(r)); k=np.abs(r)<5*max(sg,3e-5)
            if k.sum()<8: continue
            g.append([key,E,c,t[m][k],y[m][k],max(np.std(r[k]),1e-6)])
        if not g: continue
        d,e0,e=fitoff(g,tx,ref,deg,15/1440.); q=[(w[1],*fitoff([w],tx,ref,deg,15/1440.)) for w in g]
        x2=np.sum([((a[1]-d)/a[3])**2 for a in q])/max(1,len(q)-1); E=int(round(np.mean([a[0] for a in q])))
        out.append(dict(sector=key,E=E,T=2457000+ref(E)+d,e_white=e0,e=e,n=len(g),x2=x2,cad=float(cad)))
    r=dict(planet=n,P=P,T0=2457000+T0,shape=list(map(float,sh)),shape_chi2=float(cr),sectors=out,transits=ind)
    json.dump(r,open(W+f'out/{n}{tag}.json','w'),indent=1,default=float); return r
if __name__=='__main__':
    for n in sys.argv[1:]:
        t=time.time()
        try:
            r=run(n); print(n,'%.0fs'%(time.time()-t),'shape',np.round(r['shape'],3),'chi %.2f'%r['shape_chi2'],[(o['sector'],round(o['e']*86400,1)) for o in r['sectors']],flush=True)
        except Exception as ex: print(n,'FAIL',repr(ex)[:200],flush=True)
