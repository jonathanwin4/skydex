"""Reference code: likely kind of a light at a fixed galaxy redshift (needs template tables built by the second half; not run by analyze.py).

Redshifts: for each neighbour galaxy, about 450 public SPHEREx images were measured with their own PSF to build a 0.75-5 micron
spectrum, fitted together with DECam griz using 129 Brown et al. (2014) galaxy templates. A redshift is "clear" if reduced chi2 <= 1.9,
median S/N per bin >= 3, the fits with and without DECam agree within 0.06(1+z), the 95% half-range is < 0.08(1+z), and two halves of the data agree.
On 28 galaxies with known redshift that were not used to set the rule, 21 passed; worst error 0.055(1+z), scatter 0.019.

Kinds: 98 template curves, any start date, each kind weighted by a local rate and its usual luminosity. "leans" = 90% or more of the odds,
acceptable fit, and still 90% when template error, rates and redshift are varied; "maybe" = first settings only.
Test on Pan-STARRS supernovae of known type (Zenodo 3974950, types from J/ApJ/905/94) thinned to these lights' sampling:
type Ia calls 33 of 36 right, type II calls 15 of 17; IIn and Ib/c calls are not reliable.
"""
import numpy as np
from scipy.stats import chi2 as X2
# F: template fluxes [template, redshift, band, phase]; TY: kind of each template; Z, PH, BANDS: grids; snfit.MB: mean and spread of peak M_B
RATE={'Ia':.20,'Ia-91bg':.03,'II':.50,'IIb':.08,'Ib':.06,'Ic':.06,'Ic-BL':.015,'IIn':.055}
GRP={'Ia':'Ia','Ia-91bg':'Ia','II':'II','IIb':'Ibc','Ib':'Ibc','Ic':'Ibc','Ic-BL':'Ibc','IIn':'IIn'}
def kinds(t,b,f,e,ebv,lo,hi,z,sz,te=.12):
    ib=np.array([BANDS.index(x) for x in b]); ext=np.array([10**(-.4*KMW[x]*ebv) for x in b]); T0=np.arange(lo-120,hi+25,2.)
    zp=((Z-z)/sz)**2; keep=np.where(zp<max(6.3,zp.min()+.1))[0]; dz=np.gradient(Z); L={k:[] for k in fam}; best={}
    for q in keep:
        ph=(t[None]-T0[:,None])/(1+Z[q]); x=(ph-PH[0])/2.; k=np.clip(np.floor(x).astype(int),0,len(PH)-2); w=np.clip(x-k,0,1); G=F[:,q]
        m=(G[:,ib[None],k]*(1-w)+G[:,ib[None],k+1]*w)*ext; m[:,ph<PH[0]]=0
        for ty in fam:
            i=np.where(TY==ty)[0]; mu,sg=snfit.MB[ty]; u=np.linspace(-3,3,19)
            for v_ in u:
                mm=m[i]*10**(-.4*(mu+v_*sg+19)); var=e**2+(te*mm)**2; c=((f-mm)**2/var).sum(2); ll=-.5*c-.5*np.log(var/e**2).sum(2)-.5*v_*v_-.5*zp[q]
                L[ty].append((ll.max(),np.log(np.exp(ll-ll.max()).mean())+ll.max()+np.log(dz[q])))
                a=np.unravel_index(ll.argmax(),ll.shape)
                if ty not in best or ll[a]>best[ty]['ll']: best[ty]=dict(ll=ll[a],chi2=c[a],z=Z[q],t0=T0[a[1]],MB=mu+v_*sg,ji=int(i[a[0]]),iz=int(q),tmpl=snfit.J[i[a[0]]][1])
    lev={ty:np.logaddexp.reduce([v[1] for v in L[ty]])+np.log(RATE[ty]) for ty in fam}; mx=max(lev.values()); p={ty:np.exp(v-mx) for ty,v in lev.items()}; s=sum(p.values()); g={}
    for ty in fam: g[GRP[ty]]=g.get(GRP[ty],0)+p[ty]/s
    c=min(b['chi2'] for b in best.values()); return dict(P=g,best=best,chi2=c,n=len(t),gof=float(X2.sf(c,max(1,len(t)-3))),fine={k:v/s for k,v in p.items()})


# ---- template tables ----

import sncosmo,numpy as np,os,pickle,warnings,math,sys
warnings.filterwarnings('ignore')
C=os.environ['CS_WORKDIR']+'/.cache/'; sncosmo.conf.data_dir=C+'sncosmo'
from astropy.cosmology import FlatLambdaCDM
cos=FlatLambdaCDM(70,.3); Z=np.round(np.geomspace(.02,1.2,34),4); PH=np.arange(-30,260,2.); BANDS='griz'
CC={'II':['1999em','2004et','2007od','2009bw','2012aw','2013ej','2013by','2013fs','2009kr'],'IIb':['1993j','2008ax','2011dh','2006t'],'Ib':['2009jf','2004gq','2007y','2005hg'],'Ic':['1994i','2004aw','2007gr','2013ge'],'Ic-BL':['1998bw','2002ap','2009bb'],'IIn':['2006aa','2011ht','2010al','2009ip']}
def jobs():
    J=[('Ia','salt3',dict(x1=x,c=c)) for x in(-2.,-.5,1.) for c in(-.1,.05,.25)]
    J+=[('Ia-91bg','nugent-sn91bg',dict(ebv=0.))]
    for t,L in CC.items():
        for n in L:
            for e in(0.,.15,.4): J.append((t,f'v19-{n}-corr',dict(ebv=e)))
    J+=[('IIn','nugent-sn2n',dict(ebv=e)) for e in(0.,.2)]+[('II','nugent-sn2p',dict(ebv=0.)),('II','nugent-sn2l',dict(ebv=0.))]
    return J
def table(j):
    t,s,p=j
    try: src=sncosmo.get_source(s)
    except Exception as e: return (j,None,repr(e)[:100])
    ia=s=='salt3'; m=sncosmo.Model(src) if ia else sncosmo.Model(src,effects=[sncosmo.F99Dust()],effect_names=['host'],effect_frames=['rest'])
    m.set(**(p if ia else dict(hostebv=p['ebv']))); m.set(z=.05,t0=0.); 
    if ia: m.set(x0=1.)
    else: m.set(amplitude=1.)
    # brightness scale: table is in nanomaggies for an intrinsic (dust-free, for SALT with its own stretch/colour) peak M_B = -19
    q=m.source; am=q.peakmag('bessellb','ab'); base=10**(-.4*(-19-am)); F=np.zeros((len(Z),4,len(PH)),'f4')
    for iz,z in enumerate(Z):
        a=base*10**(-.4*cos.distmod(z).value)
        # source flux at 10 pc scaled to distance; (1+z) spectral stretch handled by the model
        m.set(z=z); m.set(**{'x0' if ia else 'amplitude':a})
        for ib,b in enumerate(BANDS):
            try: f=m.bandflux('des'+b,PH*(1+z),zp=22.5,zpsys='ab')
            except Exception: f=np.full(len(PH),np.nan)
            F[iz,ib]=f
    return (j,F,src.minphase())
if __name__=='__main__':
    from multiprocessing import Pool
    J=jobs()
    for j in J:
        for k in range(3):
            try: sncosmo.get_source(j[1]); break
            except Exception as e: err=e
        else: print('no',j[1],repr(err)[:100])
    with Pool(2) as p: R=p.map(table,J,chunksize=1)
    pickle.dump([r for r in R if r[1] is not None],open(C+'templates.pkl','wb')); print(len(R),sum(r[1] is not None for r in R)); print([ (r[0][:2],r[2]) for r in R if r[1] is None])
