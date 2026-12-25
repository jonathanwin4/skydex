"""Final vet: one set of rules for all 226 lights. Reference copy: needs our intermediate files, so it does not run on its own. Measurements come from vet.py (lc_*.csv); Gaia and other telescopes are added as extra nights."""
import os,math,pickle,numpy as np,pandas as pd,snfit
C=os.environ['CS_WORKDIR']+'/.cache/'; M=pd.read_csv(C+'master.csv',dtype={'id':str,'brick':str}); MI=M.set_index('id')
DROP={('9-16',459211),('9-16',459212),('9-8',260860),('9-3',675280)}   # processed copies in which the light was erased
_l=pd.read_csv(C+'lc_7-4.csv'); DROP|={('7-4',int(e)) for e in _l[(abs(_l.mjd-57041.18)<.01)&(_l.f=='g')].exp}
nmg=lambda m,e:(10**(-.4*(m-22.5)),10**(-.4*(m-22.5))*np.hypot(e,.03)/1.0857)
l8=pd.read_csv('light_measurements.csv')
ADD={'8-H':l8[l8.light=='H'][['mjd','filter','mag_auto','magerr_auto']].values.tolist(),'8-J':l8[l8.light=='J'][['mjd','filter','mag_auto','magerr_auto']].values.tolist(),'11-12':[[58390.075,'i',22.755,.237],[58390.076,'g',22.940,.134]],'7-4':[[57041.179,'g',22.812,.120]]}
XT=pd.read_csv(C+'xt_all.csv',dtype={'id':str}) if os.path.exists(C+'xt_all.csv') else pd.DataFrame(columns='id f mjd flux err tel'.split())
nb=pd.read_csv(C+'neigh.csv',dtype={'id':str}); EBV=nb.groupby('id').ebv.first().to_dict()
def lc(i):
    """brightness table with the extra scatter seen in other years (leftovers of a bright galaxy) added to each error"""
    L=pd.read_csv(C+f'lc_{i}.csv'); L=L[[(i,int(e)) not in DROP for e in L.exp]]; L=L[(L.chi<4)&(L.fwhm<3)].copy(); L['e']=np.sqrt(L.err**2*np.maximum(L.chi,1)); o=L[L.kind=='off']; x={}
    for f,g in o.groupby('f'):
        if len(g)>=6:   # only where the scatter is clearly more than the errors explain
            a,b=(1.4826*np.median(abs(g.flux)))**2,np.median(g.e)**2; x[f]=math.sqrt(a-b) if a>1.7*b else 0.
    m=max(x.values()) if x else 0.; L['e']=np.hypot(L.e,[x.get(f,m) for f in L.f]); return L
def data(i,back=120,fwd=400):
    z=MI.loc[i]; T=lc(i); T=T[(T.mjd>z.lo-back)&(T.mjd<z.hi+fwd)&(T.kind!='raw')]
    if i in ADD: T=pd.concat([T,pd.DataFrame([(m,f,*nmg(a,s)) for m,f,a,s in ADD[i]],columns=['mjd','f','flux','e'])])
    x=XT[(XT.id==i)&XT.f.isin(list('griz'))]; T=pd.concat([T,pd.DataFrame(dict(mjd=x.mjd,f=x.f,flux=x.flux,e=np.hypot(x.err,.03*x.flux)))]) if len(x) else T
    T['n']=T.mjd.round(0); r=[]
    for (n,f),g in T.groupby(['n','f']): w=1/g.e**2; m=np.average(g.flux,weights=w); r.append((np.average(g.mjd,weights=w),f,m,np.hypot(1/np.sqrt(w.sum()),.03*abs(m))))
    return pd.DataFrame(r,columns='mjd f flux e'.split())
def fits(i):
    D=data(i)
    if len(D)<2: return i,None
    a=[D.mjd.values.astype(float),list(D.f),D.flux.values.astype(float),D.e.values.astype(float),EBV.get(i,.02),MI.loc[i].lo,MI.loc[i].hi]; return i,snfit.fit(*a,te=.15)
def feat(i):
    z=MI.loc[i]; L=lc(i); d=[(r.mjd,r.f,r.flux,r.flux/r.e,'DECam') for r in L[L.kind.isin(['on','raw'])].itertuples() if r.flux>5*r.e and (r.kind=='on' or z.lo-1<r.mjd<z.hi+1)]
    if i in ADD: d+=[(m,f,nmg(a,s)[0],1.0857/s,'DECam') for m,f,a,s in ADD[i]]
    x=XT[(XT.id==i)&(XT.flux>4*XT.err)&(XT.mjd>z.lo-130)&(XT.mjd<z.hi+250)]; d+=[(q.mjd,q.f,q.flux,q.flux/q.err,q.tel) for q in x.itertuples()]
    d=pd.DataFrame(d,columns='mjd f flux sn tel'.split()); r=dict(id=i,nights=0,nights_decam=0,span=0.,bands='',nphot=0)
    def nn(a):
        a=np.sort(a); return 1+int((np.diff(a)>.5).sum()) if len(a) else 0
    if len(d):
        k=d[d.f.isin(list('griz'))]; b=k[k.sn>8] if (k.sn>8).any() else k
        r.update(nights=nn(d.mjd.values),nights_decam=nn(d[d.tel=='DECam'].mjd.values),span=float(d.mjd.max()-d.mjd.min()),bands=''.join(c for c in 'griz' if c in set(d.f)),nphot=len(d),first=d.mjd.min(),last=d.mjd.max())
        if len(b): q=b.flux.idxmax(); r['peak_mag']=22.5-2.5*np.log10(b.flux[q]); r['peak_band']=b.f[q]
    ch=fade=0; on=L[(L.kind=='on')&(L.mjd>z.lo-40)][['mjd','f','flux','e']]
    ga=XT[(XT.id==i)&(XT.mjd>z.lo-130)&(XT.mjd<z.hi+250)]; on=pd.concat([on,pd.DataFrame(dict(mjd=ga.mjd,f=[a if t!='Gaia' else 'G' for a,t in zip(ga.f,ga.tel)],flux=ga.flux,e=ga.err))]) if len(ga) else on
    for f,g in on.reset_index(drop=True).groupby('f'):
        if len(g)<2: continue
        k=g.flux.idxmax()
        for q in g.itertuples():
            s=(g.flux[k]-q.flux)/np.hypot(np.hypot(g.e[k],.03*g.flux[k]),q.e)
            if abs(q.mjd-g.mjd[k])>.7: ch=max(ch,s); fade=max(fade,s) if q.mjd>g.mjd[k] else fade
    o=L[(L.kind=='off')&(L.nref>0)]; pk=d[d.f!='G'].flux.max() if len(d) else 9; N=lambda q:q.mjd.round(0).nunique()
    r.update(change=ch,fade=fade,off_nights=N(o),off_before=N(o[o.mjd<z.lo]),off_after=N(o[o.mjd>z.hi]),off_hits=N(o[(abs(o.flux)>5*o.e)&(abs(o.flux)>.12*pk)]),off_pos=N(o[(o.flux>5*o.e)&(o.flux>.12*pk)]),before40=int((on.mjd<z.lo-1).sum()))
    if len(o): u=o[o.f.isin(list('gri'))]; r['off_lim']=22.5-2.5*np.log10(3*np.median(u.e if len(u) else o.e))
    if os.path.exists(C+f'sr_{i}.pkl'): s=pickle.load(open(C+f'sr_{i}.pkl','rb')); r['peak_sep']=s.get('peak_sep'); r['peak_sn']=s.get('peak_sn'); v=s.get('static_r'); r['static_r']=22.5-2.5*np.log10(max(v,1e-3)) if v is not None and v==v else np.nan
    return r
def grade(w):
    why=[]
    if w.off_pos>=2 or w.off_hits>=2: return 'unlikely','seen in other years'
    if w.rc_free>3 and w.nights>=2 and w.nights<8: return 'unlikely','no supernova shape fits'
    before=w.off_before+w.before40>=1 or (w.fade>=8 and w.span>=30 and w.off_after>=5); after=(w.off_after>=1) or w.fade>=8; mult=(w.nights>=3 and w.span>=10) or (w.nights>=2 and w.change>=5)
    if len(w.bands)<2: why.append('one colour only')
    if not mult: why.append('too few nights')
    if not before: why.append('no earlier photo')
    if not after: why.append('no later photo')
    if w.off_before+w.off_after<5: why.append('few photos from other years')
    if not why and w.span<=3: why.append('three days or less')
    return ('strong','') if not why else ('possible','; '.join(why))
