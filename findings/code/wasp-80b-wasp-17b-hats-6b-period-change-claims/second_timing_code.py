"""Second, independent timing code: raw SAP flux (not PDCSAP), smoothed trapezoid instead of batman, quadratic local trend, bootstrap over transits.
usage: timing2.py PLANET [claimed_rate_ms_per_yr]   with a rate: stretch the time stamps as that rate would, then try to recover it"""
import sys,glob,json,numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from scipy.optimize import least_squares
from scipy.special import expit
import csv,os
import tess_transit_times as T1
def rate(D,floor=5.):
    """Quadratic fit to (epoch, time, error, ...) rows: rate and scaled error in ms/yr."""
    E,t,e=(np.array(v,float) for v in list(zip(*D))[:3]); e=np.hypot(e,floor/86400); s=np.ptp(E); x=(E-E.mean())/s; A=np.vander(x,3,increasing=True)/e[:,None]
    C=np.linalg.inv(A.T@A); y=(t-t[0])/e; p=C@(A.T@y); f=max(1,np.sum((y-A@p)**2)/(len(E)-3)); k=2*YR/s/p[1]; return k*p[2],k*np.sqrt(C[2,2]*f)
def published_table(n):
    """First-code times of this planet from space_times.csv."""
    q=n[:-2].replace('_',' ')+' b'
    return [(int(r['epoch']),float(r['bjd_tdb']),float(r['err_d']),r['source'],r['sector_or_quarter']) for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'space_times.csv'))) if r['planet']==q]
W=__import__('os').environ.get('TIMING_DIR','.').rstrip('/')+'/';YR=3.15576e10
n=sys.argv[1]; inj=float(sys.argv[2]) if len(sys.argv)>2 else 0.
r=json.load(open(W+f'out/{n}.json')); T0,P=r['T0'],r['P']
T14=T1.par(n)['T14']
S={}
for f in sorted(glob.glob(W+f'lc/{n}/*lc.fits')):
    with fits.open(f) as h:
        d=h[1].data; ok=(d['QUALITY']==0)&np.isfinite(d['SAP_FLUX'])&np.isfinite(d['TIME']); t=d['TIME'][ok].astype(float)+2457000; y=d['SAP_FLUX'][ok].astype(float); S[int(h[0].header['SECTOR'])]=(t,y/np.median(y))
Emid=np.mean([o['E'] for o in r['sectors']])
if inj:   # delay(E)=1/2 P Pdot (E-Emid)^2
    for s,(t,y) in S.items(): S[s]=(t+.5*P*inj/YR*((t-T0)/P-Emid)**2,y)
def tr(x,dep,w,tau): # smooth-edged box: half width w, edge tau
    return 1-dep*(expit((x+w)/tau)-expit((x-w)/tau))
ws=[];hw=min(T14*.5+.08,.45*P)
off0={o['sector']:o['T']-T0-P*o['E'] for o in r['sectors']}
for s,(t,y) in S.items():
    for E in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
        c=T0+P*E+off0.get(s,0)+.5*P*inj/YR*(E-Emid)**2*bool(inj); m=np.abs(t-c)<hw; x=t[m]-c
        if m.sum()<.8*2*hw*720 or np.max(np.diff(np.r_[-hw,x,hw]))>.03: continue
        z=y[m]/np.median(y[m]); q=np.abs(x)>.5*T14; 
        co=np.polyfit(x[q],z[q],1); g=np.std(np.diff(z))/1.414
        ws.append(dict(s=s,E=E,c=c,x=x,y=z,sg=g))
def model(x,y,d,sh):
    m=tr(x-d,*sh); A=np.vander(x,3,increasing=True)*m[:,None]; c=np.linalg.lstsq(A,y,rcond=None)[0]; return A@c
dep=np.median([1-np.median(w['y'][np.abs(w['x'])<.25*T14])/np.median(w['y'][np.abs(w['x'])>.55*T14]) for w in ws])
sh=np.array([max(dep,1e-4),.45*T14,.04*T14]); off={w['s']:0. for w in ws}
def one(W_,sh,d0):
    f=lambda d:np.concatenate([(w['y']-model(w['x'],w['y'],d[0]/1440,sh))/w['sg'] for w in W_]); q=least_squares(f,[d0*1440],diff_step=.05,x_scale=1.); return q.x[0]/1440
for it in range(3):
    f=lambda v:np.concatenate([(w['y']-model(w['x'],w['y'],off[w['s']],[v[0]*sh[0],v[1]*sh[1],abs(v[2])*sh[2]]))/w['sg'] for w in ws])
    sub=ws; q=least_squares(f,[1,1,1],loss='soft_l1'); sh=sh*np.abs(q.x)
    for w in ws:
        rr=w['y']-model(w['x'],w['y'],off[w['s']],sh); k=np.abs(rr)<4.5*1.4826*np.median(np.abs(rr)); w['x'],w['y']=w['x'][k],w['y'][k]
    for s in off: off[s]=one([w for w in ws if w['s']==s],sh,off[s])
D=[];rng=np.random.default_rng(1)
for s in off:
    G=[w for w in ws if w['s']==s]; a=[]
    for w in G:   # single-transit time and formal error
        d=one([w],sh,off[s]); h=20/86400; j=(model(w['x'],w['y'],off[s]+h,sh)-model(w['x'],w['y'],off[s]-h,sh))/(2*h); rr=w['y']-model(w['x'],w['y'],off[s],sh); a.append((d,np.std(rr)/np.sqrt(np.sum(j*j))))
    a=np.array(a); e=np.sum(a[:,1]**-2)**-.5; x2=np.sum(((a[:,0]-off[s])/a[:,1])**2)/max(1,len(a)-1); e*=max(1,x2**.5)
    E=int(round(np.mean([w['E'] for w in G]))); D.append((E,T0+P*E+off0.get(s,0)+.5*P*inj/YR*(E-Emid)**2*bool(inj)+off[s],e,'TESS',s))
X=[d for d in published_table(n) if d[3] not in('TESS',)]
if inj: X=[(E,t+.5*P*inj/YR*(E-Emid)**2,e,a,b) for E,t,e,a,b in X]
A=sorted(D+X,key=lambda d:d[1]); k,dk=rate(A); k1,dk1=rate(published_table(n))
o={d[4]:d for d in published_table(n)}; z=[(d[1]-o[str(d[4])][1])*86400-(.5*P*inj/YR*(d[0]-Emid)**2*86400 if inj else 0) for d in D if str(d[4]) in o and o[str(d[4])][0]==d[0]]
print('%-11s inj %8.1f  second code %9.2f +- %7.2f   first code (no inj) %9.2f +- %7.2f   sector-time difference median %.1f max %.1f s'%(n,inj,k,dk,k1,dk1,np.median(z),np.max(np.abs(z))))
json.dump([list(map(float,d[:3]))+[d[4]] for d in D],open(W+f'out2_{n}_{inj:g}.json','w'))
