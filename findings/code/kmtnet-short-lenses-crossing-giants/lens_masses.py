"""How heavy and how far is each lens? Milky Way model weighted by lens size, crossing time and the star's Gaia DR4 motion.
Reads five_lenses.csv. Writes mass_estimates.csv. slope: number of objects per log mass goes as M**-slope (1 = planets, 0 to -0.3 = brown dwarfs)."""
import numpy as np, pandas as pd
from scipy.stats import norm
rng=np.random.default_rng(5)
R0=8.2; sun=(12.0, 250.0, 7.3)   # kpc; Sun's speed (in, along rotation, up), km/s
G4={'KMT-2025-BLG-3184': (268.296125, -31.805639, -3.7238, -0.7241), 'KMT-2021-BLG-2019': (265.195042, -26.90795, -6.5956, -2.9596), 'KMT-2025-BLG-1134': (267.939667, -28.111189, -3.2858, -7.8886), 'KMT-2024-BLG-0792': (268.399208, -29.865311, -0.476, -6.39)}   # RA, Dec, Gaia DR4 motion
def lb(ra,dec):
    a,d=np.radians(ra),np.radians(dec); ag,dg,l0=np.radians([192.85948,27.12825,122.93192]); sb=np.sin(d)*np.sin(dg)+np.cos(d)*np.cos(dg)*np.cos(a-ag); b=np.arcsin(sb)
    l=l0-np.arctan2(np.cos(d)*np.sin(a-ag),np.sin(d)*np.cos(dg)-np.cos(d)*np.sin(dg)*np.cos(a-ag)); return l,b

def pmgal(ra,dec,pr,pd_):
    e=1e-6; l0,b0=lb(ra,dec); l1,b1=lb(ra+e*pr/np.cos(np.radians(dec)),dec+e*pd_); k=np.pi/180*e; return ((l1-l0+np.pi)%(2*np.pi)-np.pi)*np.cos(b0)/k,(b1-b0)/k

def dens(D,l,b):
    x=R0-D*np.cos(b)*np.cos(l); y=D*np.cos(b)*np.sin(l); z=D*np.sin(b); R=np.hypot(x,y); t=np.radians(27); xp=x*np.cos(t)+y*np.sin(t); yp=-x*np.sin(t)+y*np.cos(t)
    rs=(((xp/1.58)**2+(yp/.62)**2)**2+(z/.43)**4)**.25; bul=1.23*np.exp(-.5*rs**2)*np.where(R<3.5,1,np.exp(-.5*((R-3.5)/.5)**2))   # Msun/pc^3, Dwek G2
    dis=.06*np.exp(-(R-R0)/2.6)*(.8*np.exp(-abs(z)/.3)+.2*np.exp(-abs(z)/.9))*np.where(R<1.,0,1); return bul,dis

def post(n,p=1.,src='gaia',N=60000):
    ra,dec,pr,pd_=G4[n]; l,b=lb(ra,dec); Ds=np.linspace(4.5,12,200); w=dens(Ds,l,b)[0]*Ds**2; Ds=rng.choice(Ds,N,p=w/w.sum())
    r=RT.loc[n]; th=np.exp(rng.normal(np.log(r.theta_E_uas/1e3),r.e_theta_E/r.theta_E_uas,N)); mu=th/r.tE_d*365.25; ph=rng.uniform(0,2*np.pi,N)
    ml,mb=pmgal(ra,dec,pr,pd_); Dl=rng.uniform(.3,1,N)*Ds*.999
    if src!='gaia': ml=(0-sun[1])/4.74/Ds+rng.normal(0,100,N)/4.74/Ds; mb=-sun[2]/4.74/Ds+rng.normal(0,100,N)/4.74/Ds
    vl=(ml+mu*np.cos(ph))*4.74*Dl; vb=(mb+mu*np.sin(ph))*4.74*Dl                                # lens speed on the sky relative to the Sun, km/s
    bul,dis=dens(Dl,l,b); x=R0-Dl*np.cos(l); y=Dl*np.sin(l); R=np.hypot(x,y); rot=225*(R0*np.cos(l)-Dl)/R
    fb=norm.pdf(vl,-sun[1]*np.cos(l)+0,105)*norm.pdf(vb,-sun[2],95); fd=norm.pdf(vl,rot-sun[1]*np.cos(l),35)*norm.pdf(vb,-sun[2],22)
    pir=1/Dl-1/Ds; M=th**2/(8.144*pir)*1047.6
    q=(bul*fb+dis*fd)*Dl**4*Ds*mu*M**(-p); q=np.where(np.isfinite(q)&(M<2e5),q,0); q/=q.sum()   # Dl^2 volume, Dl^2 velocity Jacobian
    i=np.argsort(M); c=np.cumsum(q[i]); g=lambda z:M[i][np.searchsorted(c,z)]; j=np.argsort(Dl); cd=np.cumsum(q[j]); d=lambda z:Dl[j][np.searchsorted(cd,z)]
    return dict(M16=g(.16),M50=g(.5),M84=g(.84),below13=q[M<13].sum(),D16=d(.16),D50=d(.5),D84=d(.84),disc=(q*dis*fd/(bul*fb+dis*fd+1e-99)).sum(),neff=1/(q**2).sum())

if __name__=="__main__":
    RT=pd.concat([pd.read_csv("five_lenses.csv").set_index("event")[["tE_d","theta_E_uas","e_theta_E"]],pd.DataFrame({'tE_d': [0.912607132189682], 'theta_E_uas': [22.62575015865649], 'e_theta_E': [3.7579456034733054]},index=["KMT-2024-BLG-0792"])])
    P=pd.DataFrame([dict(event=n,slope=p,**{k:round(float(v),2) for k,v in post(n,p).items()}) for n in G4 for p in (1.,0.,-.3)])
    P.to_csv("mass_estimates.csv",index=False); print(P.to_string())
