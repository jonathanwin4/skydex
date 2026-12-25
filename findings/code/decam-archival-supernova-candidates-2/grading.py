"""How the lights were graded, with the DGB01 rules. Reference copy: needs our intermediate tables, so it does not run on its own.
kind: "on" = the light's own season, "off" = other seasons. chi = misfit of the photo model, fwhm = seeing in arcsec.
Seven lights that passed were set aside by hand (see the reasons in catalog.csv)."""
import math, numpy as np, pandas as pd

def nn(m):
    m=np.sort(np.asarray(m,float)); return int(1+(np.diff(m)>.5).sum()) if len(m) else 0
def prep(b):
    """DGB01 rules: drop misfit>=4 and seeing>=3, widen errors by misfit and by leftover-galaxy scatter in other years"""
    b=b[(b.chi<4)&(b.fwhm<3)].copy(); b['e']=np.sqrt(b.err**2*np.maximum(b.chi,1)); o=b[b.kind=='off']; x={}
    for f,g in o.groupby('f'):
        if len(g)>=6: a,c=(1.4826*np.median(abs(g.flux)))**2,np.median(g.e)**2; x[f]=math.sqrt(a-c) if a>1.7*c else 0.
    m=max(x.values()) if x else 0.; b['e']=np.hypot(b.e,[x.get(f,m) for f in b.f]); return b
def feat(i,Lc,lo=None,hi=None,xt=None):
    L=prep(Lc)
    if lo is None:
        c=L[(L.kind!='off')&(L.flux>5*L.e)]; lo,hi=(c.mjd.min(),c.mjd.max()) if len(c) else (np.nan,np.nan)
    d=L[(L.kind!='off')&(L.flux>5*L.e)][['mjd','f','flux','e']].assign(tel='DECam',s=lambda q:q.flux/q.e)
    if xt is not None and len(xt): x=xt[(xt.flux>4*xt.err)&(xt.mjd>lo-130)&(xt.mjd<hi+250)]; d=pd.concat([d,pd.DataFrame(dict(mjd=x.mjd,f=x.f,flux=x.flux,e=x.err,tel=x.tel,s=x.flux/x.err))])
    r=dict(id=i,lo=lo,hi=hi,nights=nn(d.mjd.values),nights_decam=nn(d[d.tel=='DECam'].mjd.values),span=float(d.mjd.max()-d.mjd.min()) if len(d) else 0,bands=''.join(c for c in 'griz' if c in set(d.f)),nphot=len(d),first=d.mjd.min(),last=d.mjd.max())
    k=d[d.f.isin(list('griz'))]; b=k[k.s>8] if (k.s>8).any() else k
    if len(b): q=b.sort_values('flux').iloc[-1]; r.update(peak_mag=22.5-2.5*math.log10(q.flux),peak_band=q.f,smax=k.s.max())
    ch=fade=0; on=L[(L.kind=='on')&(L.mjd>lo-40)][['mjd','f','flux','e']]
    if xt is not None and len(xt): x=xt[(xt.mjd>lo-130)&(xt.mjd<hi+250)]; on=pd.concat([on,pd.DataFrame(dict(mjd=x.mjd,f=['G' if t=='Gaia' else a for a,t in zip(x.f,x.tel)],flux=x.flux,e=x.err))])
    for f,g in on.reset_index(drop=True).groupby('f'):
        if len(g)<2: continue
        k=g.flux.idxmax()
        for q in g.itertuples():
            s=(g.flux[k]-q.flux)/np.hypot(np.hypot(g.e[k],.03*g.flux[k]),q.e)
            if abs(q.mjd-g.mjd[k])>.7:
                ch=max(ch,s); fade=max(fade,s) if q.mjd>g.mjd[k] else fade
    o=L[L.kind=='off']; pk=d[d.f!='G'].flux.max() if len(d) else 9; N=lambda q:q.mjd.round(0).nunique(); big=o[(abs(o.flux)>5*o.e)&(abs(o.flux)>.12*pk)]
    r.update(change=ch,fade=fade,off_nights=N(o),off_before=N(o[o.mjd<lo]),off_after=N(o[o.mjd>hi]),off_hits=N(big),off_pos=N(big[big.flux>0]),before40=int((on.mjd<lo-1).sum()))
    if len(o): u=o[o.f.isin(list('gri'))]; r['off_lim']=22.5-2.5*np.log10(3*np.median(u.e if len(u) else o.e))
    return r
def grade(w):
    why=[]
    if w.off_pos>=2 or w.off_hits>=2: return 'unlikely','seen in other years'
    if getattr(w,'rc_free',0)>3 and 2<=w.nights<8: return 'unlikely','no supernova shape fits'
    before=w.off_before+w.before40>=1 or (w.fade>=8 and w.span>=30 and w.off_after>=5); after=(w.off_after>=1) or w.fade>=8; mult=(w.nights>=3 and w.span>=10) or (w.nights>=2 and w.change>=5)
    if len(w.bands)<2: why.append('one colour only')
    if not mult: why.append('too few nights')
    if not before: why.append('no earlier photo')
    if not after: why.append('no later photo')
    if w.off_before+w.off_after<5: why.append('few photos from other years')
    if not why and w.span<=3: why.append('three days or less')
    return ('strong','') if not why else ('possible','; '.join(why))
