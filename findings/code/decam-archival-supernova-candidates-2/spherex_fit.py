"""SPHEREx spectrum and redshift of a galaxy, with the rule for a clear result.
Reference copy: needs the working files named inside (a folder ./work) and is not run by analyze.py."""
import os,sys,re,time,pickle,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
C='work/'; C2=C+'spx/'; BD=C+'brown/'
def sepas(a,d,ra,de): return np.hypot((np.asarray(ra)-a)*np.cos(np.radians(d)),np.asarray(de)-d)*3600

# measuring + fitting code (vectorised version of the earlier pipeline), checked on 9-4 and 9-27
import pickle
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.interpolate import RegularGridInterpolator
DT=pickle.load(open(C2+'detector_tables.pkl','rb'))
SRC1=r'''
def load_cat(tag,a,d):
    c=pd.read_csv(C2+f'ls_{tag}.csv',dtype=str); g=lambda k:pd.to_numeric(c[k],errors='coerce')
    o=pd.DataFrame(dict(ra=g('ra'),dec=g('dec'),type=c.type,**{b:g('flux_'+b) for b in('g','r','i','z','w1','w2')},**{'iv_'+b:g('flux_ivar_'+b) for b in('g','r','i','z','w1','w2')},ebv=g('ebv'))); o['sep']=sepas(a,d,o.ra,o.dec); return o.drop_duplicates(['ra','dec']).sort_values('sep').reset_index(drop=True)
BAD=sum(1<<b for b in(0,1,2,6,7,9,10,11,14,15,17,19,20,22,25,26,27,28,29))
def seds(row,lam):   # catalogue brightness interpolated to lam (um), nanomaggies
    x=np.log([.48,.64,.78,.92,3.35,4.6]); y=np.array([row[b] for b in('g','r','i','z','w1','w2')],float); y=np.where(np.isfinite(y),y,0); return np.interp(np.log(lam),x,np.maximum(y,0))
def extract(R,cat,tag,free_sep=8,bri=.08,hw=6):
    host=cat.iloc[0]; nb=cat[(cat.index>0)&(cat.sep<48)&(cat.sep>=3)&(cat.z>.02*host.z)]
    fr=nb[(nb.sep>free_sep)&(nb.z>bri*host.z)]; fx=nb[~nb.index.isin(fr.index)]; out=[]
    for r in R:
        if 'err' in r: continue
        w=WCS(fits.Header.fromstring(r['hdr'])); im=r['img']-r['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]
        P=lambda a,d:[float(q) for q in w.all_world2pix(a,d,0)]
        hx,hy=P(host.ra,host.dec)
        ox,oy=r['oxy']; I=II[r['det']] if 'det' in r else RegularGridInterpolator((r['WY'],r['WX']),r['WV'],bounds_error=False,fill_value=None); lam,bw=I([(oy+1,ox+1)])[0]
        e=.5/3600; s=P(host.ra+e/np.cos(np.radians(host.dec)),host.dec); n=P(host.ra,host.dec+e); J=abs((s[0]-hx)*(n[1]-hy)-(s[1]-hy)*(n[0]-hx)); om=e*e*3600**2/J*2.350443e-11   # sr per pixel
        psf=r['psf'] if 'psf' in r else DT[r['det']]['psf'][r['j']]; psf=psf/psf.sum()*25
        def T(a,d):
            x,y=P(a,d); return map_coordinates(psf,[(yy-y)*5+16,(xx-x)*5+16],order=1,cval=0)
        k=3.631/(om*1e12)   # nanomaggie to MJy/sr summed over pixels
        m=(abs(xx-hx)<=hw)&(abs(yy-hy)<=hw); b=(r['fl']&BAD)!=0; g=m&~b&np.isfinite(im)&(r['var']>0)
        H=T(host.ra,host.dec); core=H>.02
        if (H*(b&core)).sum()>.10*H.sum() or g.sum()<60: continue
        fixed=sum(seds(q,lam)*T(q.ra,q.dec) for _,q in fx.iterrows()) if len(fx) else 0.
        A=[H,np.ones_like(H),(xx-hx)/6,(yy-hy)/6]+[T(q.ra,q.dec) for _,q in fr.iterrows()]; Y=im/k-fixed; S=np.sqrt(r['var'])/k
        for it in range(4):
            M=np.array([a[g]/S[g] for a in A]).T; cov=np.linalg.pinv(M.T@M); p=cov@(M.T@(Y[g]/S[g])); res=(Y-sum(pp*a for pp,a in zip(p,A)))/S; sc=max(1,1.4826*np.median(abs(res[g]))); g2=g&(abs(res)<4.5*sc)
            if g2.sum()==g.sum(): break
            g=g2
        if (H*g).sum()<.85*H.sum(): continue
        out.append((lam,bw,p[0],np.sqrt(cov[0,0])*sc,sc,g.sum()))
    return pd.DataFrame(out,columns='lam bw f e chi n'.split()).sort_values('lam').reset_index(drop=True)
def bins(D,step=.03):
    o=[]; edges=[D.lam.min()-1e-4]
    while edges[-1]<D.lam.max(): edges.append(edges[-1]*(1+step*.6))
    for a,b in zip(edges,edges[1:]):
        q=D[(D.lam>=a)&(D.lam<b)]
        if len(q)<2: continue
        w=1/(q.e**2+(.02*q.f.median())**2); m=np.average(q.f,weights=w); z=(q.f-np.median(q.f))/np.sqrt(1/w); q=q[abs(z)<4]; w=w[q.index]; m=np.average(q.f,weights=w); ex=max(1,np.sqrt((((q.f-m)**2)*w).sum()/max(len(q)-1,1))); o.append((np.average(q.lam,weights=w),q.bw.mean(),m,ex/np.sqrt(w.sum()),len(q)))
    return pd.DataFrame(o,columns='lam bw f e n'.split())
'''
SRC2=r'''
TP={}
for n in sorted(os.listdir(BD)):
    t=fits.open(BD+n)[1].data; l=np.array(t['WAVELENGTH'],float)/1e4; f=np.array(t['FLUX'],float); k=(l>.12)&(l<6); TP[n[:-10]]=(l[k],f[k]*l[k]**2)   # f_nu shape
K=lambda l:2.659*np.where(l<.63,-2.156+1.509/l-.198/l**2+.011/l**3,-1.857+1.040/l)+4.05
CUM={}
def model(n,z,lam,bw,Av=0):
    l,f=TP[n]; g=f*10**(-.4*Av*np.maximum(K(np.clip(l,.12,2.2))/4.05,0)) if Av else f
    c=np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(l))]); a,b=(lam-bw/2)/(1+z),(lam+bw/2)/(1+z); return (np.interp(b,l,c)-np.interp(a,l,c))/(b-a)
def photoz(lam,bw,f,e,zs=np.arange(.01,1.2,.005),Avs=(0,.3,.7)):
    X=np.full((len(zs),len(TP),len(Avs)),np.inf); w=1/e**2
    for i,z in enumerate(zs):
        for j,n in enumerate(TP):
            for k,A in enumerate(Avs):
                m=model(n,z,lam,bw,A); s=(w*m*f).sum()/(w*m*m).sum(); X[i,j,k]=(w*(f-s*m)**2).sum()
    return zs,X
def summ(zs,X,nd):
    c=X.min(axis=(1,2)); i=c.argmin(); j=np.unravel_index(X[i].argmin(),X[i].shape); sc=max(1,c.min()/nd); p=np.exp(-(c-c.min())/2/sc); cd=np.cumsum(p)/p.sum(); return dict(z=zs[i],chi2=c.min(),n=nd,tmpl=list(TP)[j[0]],Av=j[1],lo=zs[np.searchsorted(cd,.16)],med=zs[np.searchsorted(cd,.5)],hi=zs[np.searchsorted(cd,.84)],lo95=zs[np.searchsorted(cd,.025)],hi95=zs[min(np.searchsorted(cd,.975),len(zs)-1)])
def opt(host):
    eb=host.ebv; o=[]
    for b,l,bw,R_ in (('g',.482,.13,3.214),('r',.642,.14,2.165),('i',.782,.15,1.592),('z',.917,.14,1.211)):
        if host[b]==host[b] and host[b]>0: o.append((l,bw,host[b]*10**(.4*R_*eb),host[b]*.05))
    return np.array(o)
'''
s1,s2=SRC1,SRC2
II={d:RegularGridInterpolator((t['Y'],t['X']),t['V'],bounds_error=False,fill_value=None) for d,t in DT.items()}
exec(s1); exec(s2)
ZS=np.arange(.01,1.2,.01); AV=(0,.3,.7); NT=list(TP); LG=np.exp(np.arange(np.log(.2),np.log(5.5),.004))
# model grid: cumulative flux of each template so any band average is quick
CU=[]
for n in NT:
    l,f=TP[n]
    for A in AV:
        g=f*10**(-.4*A*np.maximum(K(np.clip(l,.12,2.2))/4.05,0)) if A else f; CU.append((l,np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(l))])))
def grid(lam,bw):
    G=np.empty((len(ZS),len(CU),len(lam)),'f8')
    for i,z in enumerate(ZS):
        a,b=(lam-bw/2)/(1+z),(lam+bw/2)/(1+z)
        for j,(l,c) in enumerate(CU): G[i,j]=(np.interp(b,l,c)-np.interp(a,l,c))/(b-a)
    return G
def fit(lam,bw,f,e,G=None):
    G=grid(lam,bw) if G is None else G; w=1/e**2; mf=(G*(w*f)).sum(-1); mm=(G*G*w).sum(-1); return (w*f*f).sum()-np.maximum(mf,0)**2/mm, G
def pack(D,host,opt_=True,spx=True,step=.03):
    B=bins(D,step); q=B[B.lam>.75]; o=opt(host); P=[]
    if opt_: P.append((o[:,0],o[:,1],o[:,2],o[:,3]))
    if spx: P.append((q.lam.values,q.bw.values,q.f.values,np.hypot(q.e,.04*abs(q.f)).values))
    return [np.concatenate(p) for p in zip(*P)]
def summ2(X,n):
    c=X.min(1); i=c.argmin(); j=X[i].argmin(); sc=max(1,c.min()/max(n-3,1)); p=np.exp(-(c-c.min())/2/sc); cd=np.cumsum(p)/p.sum(); q=lambda v:ZS[min(np.searchsorted(cd,v),len(ZS)-1)]
    return dict(z=round(ZS[i],2),lo=round(q(.16),2),hi=round(q(.84),2),lo95=round(q(.025),2),hi95=round(q(.975),2),med=round(q(.5),2),rchi=round(c.min()/max(n-3,1),2),n=n,tmpl=NT[j//3],Av=AV[j%3])
def bins(D,step=.03):
    o=[]; edges=[D.lam.min()-1e-4]
    while edges[-1]<D.lam.max(): edges.append(edges[-1]*(1+step*.6))
    for a,b in zip(edges,edges[1:]):
        q=D[(D.lam>=a)&(D.lam<b)]
        if len(q)<2: continue
        w=1/(q.e**2+(.02*q.f.median())**2); z=(q.f-np.median(q.f))*np.sqrt(w); k=abs(z)<4
        if k.sum()<2: k=abs(z)<=np.sort(abs(z))[1]   # noisy pair: keep the two nearest the median
        q=q[k]; w=w[k]; m=np.average(q.f,weights=w); ex=max(1,np.sqrt((((q.f-m)**2)*w).sum()/max(len(q)-1,1))); o.append((np.average(q.lam,weights=w),q.bw.mean(),m,ex/np.sqrt(w.sum()),len(q)))
    return pd.DataFrame(o,columns='lam bw f e n'.split())
def dlv(z):
    u=np.linspace(0,z,600); return (1+z)*299792.458/70*np.trapezoid(1/np.sqrt(.3*(1+u)**3+.7),u)
DM=np.array([5*np.log10(dlv(z)*1e5) for z in ZS])
def var(o,oe=.05,lum=True):
    h=o['host']; q=bins(o['D']); q=q[q.lam>.75]; op=opt(h); S=[q.lam.values,q.bw.values,q.f.values,np.hypot(q.e,.04*abs(q.f)).values]; B=[np.concatenate([a,b]) for a,b in zip((op[:,0],op[:,1],op[:,2],op[:,2]*oe),S)]
    r={}; G=grid(B[0],B[1]); m=22.5-2.5*np.log10(op[1,2]); bad=(m-DM)<-23.8 if lum else np.zeros(len(ZS),bool)
    for nm,i in (('both',slice(None)),('spx',slice(len(op),None))):
        X,_=fit(B[0][i],B[1][i],B[2][i],B[3][i],G[:,:,i]); X=X.copy(); X[bad]=1e9; r[nm]=summ2(X,len(B[0][i])); r[nm+'c']=X.min(1)
    return r

# FROZEN rule, set on c0-c15 and 9-27 only
OE=.10; FIN={}
def clear(v,sn): 
    b,s=v['both'],v['spx']; why=[]
    if b['rchi']>1.9: why.append('poor fit')
    if sn<3: why.append('too faint')
    if abs(b['z']-s['z'])/(1+b['z'])>.06: why.append('two readings disagree')
    if (b['hi95']-b['lo95'])/2/(1+b['z'])>.08: why.append('range too wide')
    return why

def work(tag,a,d):
    c=load_cat(tag,a,d); D=extract(pickle.load(open(C2+f'cut2_{tag}.pkl','rb')),c,tag); D.to_csv(C2+f'D_{tag}.csv',index=False)
    o=dict(host=c.iloc[0],D=D); v=var(o,OE); q=bins(D); q=q[q.lam>.75]; sn=float(np.median(q.f/q.e)); why=clear(v,sn); h=[]
    for i in (0,1): h.append(var(dict(o,D=D.iloc[i::2].reset_index(drop=True)),OE)['both'])
    if not why and abs(h[0]['z']-h[1]['z'])/(1+v['both']['z'])>.12: why=['two halves of the data disagree']
    return dict(tag=tag,both=v['both'],spx=v['spx'],bothc=v['bothc'],spxc=v['spxc'],sn=sn,n=len(D),halves=h,why=why,host=c.iloc[0])
K_=int(sys.argv[1]); done=set(); idle=0
while idle<100:
    J=[(i,r) for i,r in enumerate(pd.read_csv(C2+'queue.csv').itertuples()) if i%3==K_ and r.tag not in done]; J=[(i,r) for i,r in J if os.path.exists(C2+f'cut2_{r.tag}.pkl')]
    if not J:
        if 'ALL DONE' in open(C2+'fetch.log').read(): break
        idle+=1; time.sleep(5); continue
    idle=0; r=J[0][1]; done.add(r.tag)
    if os.path.exists(C2+f'res_{r.tag}.pkl'): continue
    try:
        t=time.time(); o=work(r.tag,r.ra,r.dec); pickle.dump(o,open(C2+f'res_{r.tag}.tmp','wb')); os.replace(C2+f'res_{r.tag}.tmp',C2+f'res_{r.tag}.pkl'); b,s=o['both'],o['spx']
        print(r.tag,f"r {r.r:.1f} z {b['z']:.2f} ({b['lo95']:.2f}-{b['hi95']:.2f}) chi {b['rchi']} {b['tmpl']} spx {s['z']:.2f} sn {o['sn']:.1f} halves {o['halves'][0]['z']:.2f} {o['halves'][1]['z']:.2f}",o['why'] or 'CLEAR',round(time.time()-t),flush=True)
    except Exception as e: print(r.tag,'ERR',repr(e)[:300],flush=True)
print('END',flush=True)
