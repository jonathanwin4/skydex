#!/usr/bin/env python3
"""Two round, limb-darkened stars on an oval orbit whose long axis turns steadily; the tilt stays fixed.
Prints depth and place of both eclipses of V542 Lyrae for a few years. Needs numpy.
The numbers in FIT come from the TESS eclipses of 2019 to 2024 alone (tess_profiles.csv); Hipparcos was not used."""
import numpy as np
GX,GW=np.polynomial.legendre.leggauss(48)
def lost(d,r1,r2,u):
    "share of the light of a limb-darkened disc (radius r1, law 1-u(1-mu)) hidden by a disc of radius r2 at distance d"
    d=np.atleast_1d(np.asarray(d,float)); out=np.zeros(len(d)); k=d<r1+r2
    if not k.any(): return out
    D=d[k][:,None]; lo=np.clip(D-r2,0,r1); lo=np.where(r2>D,0,lo); hi=np.minimum(r1,D+r2)
    # substitution makes the edge smooth
    th=(GX+1)/2*np.pi/2; w=GW*np.pi/4; x=lo+(hi-lo)*np.sin(th)**2; jac=(hi-lo)*2*np.sin(th)*np.cos(th)
    c=np.clip((D**2+x**2-r2**2)/(2*D*np.maximum(x,1e-12)),-1,1); ang=np.arccos(c); I=1-u*(1-np.sqrt(np.clip(1-(x/r1)**2,0,1)))
    out[k]=(2*x*ang*I*jac*w).sum(1)/(np.pi*r1**2*(1-u/3)); return out
def kepler(M,e):
    M=np.mod(M+np.pi,2*np.pi)-np.pi; E=M+e*np.sin(M)
    for _ in range(8): E-= (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def M_at(nu,e): 
    E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2)); return E-e*np.sin(E)
def sep(t,p):
    """t in days; p: Ps (time between main eclipses, long-term mean), T0 (mean-longitude zero so that lambda=90 deg at T0), e, w0 (deg at tref), wd (deg/yr), tref, ci
    returns projected distance (in units of the axis) and z (>0: star 1 behind, main eclipse)"""
    w=np.radians(p['w0']+p['wd']*(t-p['tref'])/365.25); L=2*np.pi*(t-p['T0'])/p['P']+np.pi/2; E=kepler(L-w,p['e']); nu=2*np.arctan2(np.sqrt(1+p['e'])*np.sin(E/2),np.sqrt(1-p['e'])*np.cos(E/2)); r=1-p['e']*np.cos(E); th=nu+w; si2=1-p['ci']**2
    return r*np.sqrt(np.clip(1-si2*np.sin(th)**2,0,1)), np.sin(th)
def mag(t,p):
    d,z=sep(np.asarray(t,float),p); l2=p['l2']; f=np.ones(len(d)); a=z>0
    f[a]-=(1-l2)*lost(d[a],p['r1'],p['r2'],p['u1']); f[~a]-=l2*lost(d[~a],p['r2'],p['r1'],p['u2']); return -2.5*np.log10(f)
def l2_of(J,r1,r2,u1,u2): q=J*(r2/r1)**2*(1-u2/3)/(1-u1/3); return q/(1+q)
def centres(p,t0,win=.12):
    "time of the main eclipse next to t0 and of the second one after it, and the depths"
    o=[]
    x=np.linspace(-win,win,2401)*p['P']; d,z=sep(t0+x,p); i=np.where(z>0,d,9).argmin(); tm=t0+x[i]
    x=np.linspace(.2,.8,6001)*p['P']; d,z=sep(tm+x,p); j=np.where(z<0,d,9).argmin(); ts=tm+x[j]
    return tm,ts,mag([tm],p)[0],mag([ts],p)[0]

# P: days between main eclipses (long-term mean); T0: BJD - 2457000; e: eccentricity; w0: angle of the long axis (degrees, brighter star) at tref;
# wd: its turn in degrees a year; ci: cosine of the tilt; r1, r2: sizes in units of the orbit; J: surface brightness ratio; u1, u2: limb darkening (assumed)
FIT = dict(P=2.9115439, T0=1698.60923, e=0.16202, w0=177.495, wd=1.671, tref=2600.0, ci=0.27565, r1=0.23206, r2=0.10285, J=0.49486, u1=0.25, u2=0.35)
FIT['l2'] = l2_of(FIT['J'], FIT['r1'], FIT['r2'], FIT['u1'], FIT['u2'])

if __name__ == '__main__':
    print('light of the fainter star: %.1f%%; tilt %.1f deg' % (100 * FIT['l2'], np.degrees(np.arccos(FIT['ci']))))
    print('year    main   second  place of the second eclipse (share of an orbit after the main one)')
    for year in (1970, 1991.2, 2019.58, 2024.5, 2036, 2060):
        t0 = (year - 2000) * 365.25 + 2451545 - 2457000
        t0 = 1698.76 + np.round((t0 - 1698.76) / FIT['P']) * FIT['P']
        tm, ts, d1, d2 = centres(FIT, t0)
        print('%.1f  %.4f  %.4f  %.3f' % (year, d1, d2, (ts - tm) / FIT['P']))
