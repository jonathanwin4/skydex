"""Upper mass limit from Gaia DR4 epoch astrometry + epoch velocities: circular, edge-on orbit at the transit period and phase. Usage: gaia_mass.py TIC datadir"""
import sys,numpy as np,pyarrow.parquet as pq
S={'447960604':(2458522.862,109.03504,.834,3.285),'282901810':(2459579.7971,23.244021,.836,3.270)}
t,dd=sys.argv[1:3]; Tc,P,M,plx=S[t]; MJ=1/1047.57
W=[]
for r in pq.read_table(f'{dd}/gaia_dr4_astro_TIC{t}.parquet').to_pylist():
    T,w,e,u,a=[np.array(r[k],float) for k in('obs_time_tcb','centroid_pos_al','centroid_pos_error_al','used_by_agis_al','scan_pos_angle')]
    g=(u>0)&np.isfinite(w)&np.isfinite(e)
    if g.sum()<3: continue
    m0=np.median(w[g]); g&=np.abs(w-m0)<5*np.hypot(e,1.4826*np.median(np.abs(w[g]-m0))); wt=1/e[g]**2
    # obs_time_tcb in ns since 2010.0 (JD 2455197.5), obs_time_bary_corr in ns; TCB-TDB (about 20 s) is ignored
    W.append((2455197.5+(T[g].mean()+r['obs_time_bary_corr'])/8.64e13,(w[g]*wt).sum()/wt.sum(),max(wt.sum()**-.5,w[g].std(ddof=1)/g.sum()**.5),np.radians(a[g].mean()),r['parallax_factor_al']))
j,w,e,psi,pf=np.array(W).T; y=(j-2457388.5)/365.25; s=np.sin(2*np.pi*(j-Tc)/P)
B=np.column_stack([np.sin(psi),np.cos(psi),y*np.sin(psi),y*np.cos(psi),pf]); O=np.column_stack([s*np.sin(psi),s*np.cos(psi)])
def chi(X,yy,sg): c,*_=np.linalg.lstsq(X/sg[:,None],yy/sg,rcond=None); return (((yy-X@c)/sg)**2).sum(),c
keep=np.ones(len(w),bool)
for _ in range(6):
    lo,hi=0,3.
    for _ in range(50):
        z=(lo+hi)/2; c2,c=chi(np.hstack([B,O])[keep],w[keep],np.hypot(e,z)[keep]); lo,hi=(z,hi) if c2>keep.sum()-7 else (lo,z)
    res=w-np.hstack([B,O])@c; k2=np.abs(res)<4*np.hypot(e,z)
    if (k2==keep).all(): break
    keep=k2
sg=np.hypot(e,z); amp=np.hypot(*c[5:]); al=lambda m:plx*(M*(P/365.25)**2)**(1/3)*(m*MJ/M)/(1+m*MJ/M)**(2/3)
print(f'{t}: {keep.sum()} of {len(w)} field-of-view transits, extra noise {z:.3f} mas, parallax {c[4]:.3f} mas; free orbit amplitude {amp*1e3:.0f} uas; 10 MJ gives {al(10)*1e3:.1f} uas')
r=[x for x in pq.read_table(f'{dd}/gaia_dr4_rv_TIC{t}.parquet').to_pylist() if x['rv_validity_flag'] and x['radial_velocity'] is not None and np.isfinite(x['radial_velocity'])]
tt=np.array([x['obs_time_rv'] for x in r])+2455197.5; v=np.array([x['radial_velocity'] for x in r]); ev=np.array([x['radial_velocity_error'] for x in r]); sv=np.sin(2*np.pi*(tt-Tc)/P); g=np.abs(v-np.median(v))<4*1.4826*np.median(np.abs(v-np.median(v)))
sc=max(1,(((v[g]-np.average(v[g],weights=ev[g]**-2))/ev[g])**2).sum()/(g.sum()-1))**.5
K=lambda m:28.4329e-3*m*(P/365.25)**(-1/3)*(M+m*MJ)**(-2/3)
ms=np.arange(0,90,.2); th=np.radians(np.arange(0,360,3)); As=[]; Rv=[]
k=keep; Q,_=np.linalg.qr(B[k]/sg[k][:,None]); pr=lambda x:x-Q@(Q.T@x); y0=pr(w[k]/sg[k]); o1,o2=pr(O[k,0]/sg[k]),pr(O[k,1]/sg[k])
for m in ms:
    As.append(min((((y0-al(m)*(np.sin(h)*o1+np.cos(h)*o2))**2).sum() for h in th))); X=np.ones((g.sum(),1)); Rv.append(chi(X,(v+K(m)*sv)[g],ev[g]*sc)[0])
As,Rv=np.array(As),np.array(Rv)
for n,c2 in(('astrometry',As),('velocities',Rv),('both',As+Rv)):
    i=c2.argmin(); up=ms[i:][c2[i:]-c2[i]>9]; print(f'   {n:11s} best {ms[i]:.1f} MJ, improvement over no companion {c2[0]-c2[i]:.1f} in chi2, 3-sigma limit {up[0] if len(up) else ">90"} MJ')
