"""Old-catalogue proper motions minus Gaia DR3, for the star and similar field stars (VizieR).
Usage: python3 old_motion_field.py 5098635773927579904 50.64659673502663 -22.13372907021285 16.1 40"""
import sys,json,urllib.parse,numpy as np; import urllib.request; get = lambda u, t=600: urllib.request.urlopen(u, timeout=t).read().decode(errors='replace')
i,ra,de,G=sys.argv[1],*map(float,sys.argv[2:5]); rad=float(sys.argv[5]) if len(sys.argv)>5 else 25
g=[]
for l in get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':'I/355/gaiadr3','-c':f'{ra} {de:+f}','-c.rm':rad,'-out':'Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,RUWE','Gmag':f'{G-1:.2f}..{G+1:.2f}','-out.max':99999}),t=600).splitlines():
    v=l.split('\t')
    if len(v)==7 and v[0].strip().isdigit(): g.append(dict(zip(('source_id','ra','dec','pmra','pmdec','phot_g_mean_mag','ruwe'),[z.strip() for z in v])))
g=[x for x in g if x['pmra']]; print('Gaia DR3 field',len(g))
f=lambda x:float(x) if x not in('',None) else np.nan
A=np.array([[f(x[k]) for k in('ra','dec','pmra','pmdec','phot_g_mean_mag','ruwe')] for x in g]); ids=np.array([x['source_id'] for x in g]); cd=np.cos(np.radians(de)); out={}
P=np.c_[A[:,0]-A[:,2]*16/3.6e6/cd,A[:,1]-A[:,3]*16/3.6e6]
for cat,cols in(('I/339','RAJ2000,DEJ2000,pmRA,pmDE'),('I/317','RAJ2000,DEJ2000,pmRA,pmDE'),('I/331','RAICRS,DEICRS,pmRA,pmDE'),('I/320','RAJ2000,DEJ2000,pmRA,pmDE'),('I/329','RAICRS,DEICRS,pmRA,pmDE')):
    try: t=get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':cat,'-c':f'{ra} {de:+f}','-c.rm':rad,'-out':cols,'-out.max':99999}),t=600)
    except Exception as e: print(cat,'ERR',repr(e)[:80]); continue
    B=[]
    for l in t.splitlines():
        try: v=[float(z) for z in l.split('\t')]
        except ValueError: continue
        if len(v)==4: B.append(v)
    if len(B)<10: print(cat,'rows',len(B)); continue
    B=np.array(B); D=[]; tgt=None
    for n,(x,y) in enumerate(P):
        s=np.hypot((B[:,0]-x)*cd,B[:,1]-y)*3600; j=s.argmin()
        if s[j]>1.0: continue
        if ids[n]==i: tgt=B[j,2:]; continue
        if A[n,5]<1.2 and (s<4).sum()==1: D.append(B[j,2:]-A[n,2:4])
    D=np.array(D)
    if len(D)<20: print(cat,'few field stars',len(D)); continue
    m=np.median(D,0); sg=1.4826*np.median(abs(D-m),0); p95=np.percentile(np.abs(D-m),95,axis=0)
    print(cat,'field n',len(D),'offset',m.round(2),'scatter',sg.round(2),'95%|dev|',p95.round(1),'target',tgt,'corrected',None if tgt is None else (tgt-m).round(2))
    q=np.hypot(*((D-m)/sg).T); me=A[list(ids).index(i),2:4] if i in ids else np.full(2,np.nan); z=np.hypot(*((tgt-m-me)/sg)) if tgt is not None else np.nan; frac=float((q>=z).mean()); print('   target minus Gaia straight line',None if tgt is None else (tgt-m-me).round(2),'normalised',round(float(z),2),'field stars as far off:',int((q>=z).sum()),'of',len(q))
    out[cat]=dict(z=float(z),frac=frac,gaia=me.tolist(),n=len(D),offset=m.tolist(),sigma=sg.tolist(),p95=p95.tolist(),target=None if tgt is None else tgt.tolist())
json.dump(out,open('old_motion_field.json','w'),indent=1)
