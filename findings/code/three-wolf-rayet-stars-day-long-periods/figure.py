"""Draws the figure from light_curves.csv (needs numpy, matplotlib, pillow; run in this folder)."""
import csv,numpy as np,sys; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from collections import defaultdict
D=defaultdict(list)
for r in csv.DictReader(open('light_curves.csv')): D[r['star'],r['data']].append((float(r['mjd_tdb']),float(r['flux']),float(r['flux_error']),int(r['set'])))
P={'WR 124-2':1.200239,'WR 123-3':4.096257,'WR 48-8':1.644394}; T0=58500.
plt.rcParams.update({'font.size':15,'axes.edgecolor':'#bbbbbb','text.color':'#191919','axes.labelcolor':'#333','xtick.color':'#555','ytick.color':'#555','axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'})
C1,C2,C3='#1f6fd6','#e4632a','#12a37f'
def fold(ax,k,P2,n,c,lab,sh,sc=1,mk='o'):
    a=np.array(D[k]); t,y,e=a[:,0],a[:,1].copy(),np.hypot(a[:,2],.02)
    for s in np.unique(a[:,3]): y[a[:,3]==s]-=np.average(y[a[:,3]==s],weights=1/e[a[:,3]==s]**2)
    ph=((t-T0)/P2-sh)%1; b=(ph*n).astype(int); X,Y,E=[],[],[]
    for i in range(n):
        q=b==i
        if q.sum()<3: continue
        w=1/e[q]**2; m=np.average(y[q],weights=w); X.append(np.average(ph[q],weights=w)); Y.append(m); E.append(y[q].std(ddof=1)/q.sum()**.5)
    X,Y,E=np.array(X),100*sc*np.array(Y),100*sc*np.array(E); ax.errorbar(np.r_[X,X+1],np.r_[Y,Y],np.r_[E,E],fmt=mk,ms=8,color=c,mec='w',mew=.8,lw=1.6,label=lab,zorder=3)
def curve(ax,k,P2,sh,c):
    a=np.array(D[k]); t,y,e=a[:,0],a[:,1],np.hypot(a[:,2],.02); M=lambda u: np.array([np.ones_like(u)]+[g(2*np.pi*h*u) for h in(1,2,3,4) for g in(np.cos,np.sin)]).T; x=(t-T0)/P2-sh; w=1/e
    c_,*_=np.linalg.lstsq(M(x)*w[:,None],y*w,rcond=None); u=np.linspace(0,2,500); v=100*(M(u)@c_); m=100*np.average(y,weights=w**2); ax.plot(u,v-m,color=c,lw=2.4,alpha=.45,zorder=2); one=v[:250]; print(k,'peak to peak %.1f%% of mean'%(np.ptp(one)),'min at',[round(u[i],3) for i in range(1,249) if v[i]<v[i-1] and v[i]<v[i+1]],[round(v[i]-m,1) for i in range(1,249) if v[i]<v[i-1] and v[i]<v[i+1]],'max',[round(v[i]-m,1) for i in range(1,249) if v[i]>v[i-1] and v[i]>v[i+1]])
fig,ax=plt.subplots(3,1,figsize=(9,12.6)); S=[('WR 48-8',.0,[('Gaia G',C1,'Gaia',16,1,'o'),('TESS',C2,'TESS, ×10',24,10,'s'),('ASAS-SN g',C3,'ASAS-SN, ×4',14,4,'^')]),('WR 123-3',.0,[('Gaia G',C1,'Gaia',14,1,'o'),('ZTF r',C2,'ZTF',16,1,'s')]),('WR 124-2',.0,[('Gaia G',C1,'Gaia',14,1,'o'),('ZTF i',C2,'ZTF',14,1,'s')])]
for a,(n,sh,L) in zip(ax,S):
    P2=2*P[n]
    # put the deeper Gaia minimum at 0.25
    g=np.array(D[n,'Gaia G']); w=1/np.hypot(g[:,2],.02); M=lambda u: np.array([np.ones_like(u)]+[f(2*np.pi*h*u) for h in(1,2,3,4) for f in(np.cos,np.sin)]).T; c_,*_=np.linalg.lstsq(M((g[:,0]-T0)/P2)*w[:,None],g[:,1]*w,rcond=None); u=np.linspace(0,1,1000); sh=u[(M(u)@c_).argmin()]-.25; curve(a,(n,'Gaia G'),P2,sh,C1)
    for k,c,l,nb,sc,mk in L: fold(a,(n,k),P2,nb,c,l,sh,sc,mk)
    a.set_xlim(0,2); a.axhline(0,color='#ddd',lw=1,zorder=0); a.set_title(f'{n}: two unequal dips every {P2:.2f} days'+(' (less certain)' if n=='WR 124-2' else ''),loc='left',fontsize=17,fontweight='bold',pad=34); a.set_ylabel('Brightness change (%)'); a.legend(frameon=False,ncol=3,loc='lower left',bbox_to_anchor=(-.01,.985),fontsize=14,handletextpad=.2,columnspacing=1.2); a.set_xticks([0,.5,1,1.5,2])
ax[2].set_xlabel('Cycles (one cycle = two dips; shown twice)'); plt.tight_layout(h_pad=1.6); plt.savefig('figure.png',dpi=110)
from PIL import Image; Image.open('figure.png').convert('RGB').save('figure.webp',quality=88); import os; print(os.path.getsize('figure.webp'))
