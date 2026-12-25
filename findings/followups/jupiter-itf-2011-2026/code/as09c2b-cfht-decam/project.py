"""Project Mifflin's published K state at new times. No optimization.

Python >=3.10, scipy, numpy, astropy, jplephem. First reproduce the signed
residuals of the original 17 positions, then compare to the unrounded additions.
Use --kernel PATH to read NASA/JPL de440s.bsp locally. No network is used.
The Jupiter quadrupole and constants follow James Mifflin's published refit.py
at https://github.com/JM12344321/ObjectStorage/blob/52dbaded9e9de8badd140265c974fad95f74c30bba1229105b900c6edbbae836/refit.py
Observer positions here are calculated independently, including UT1 and polar motion.
"""
import argparse, csv, hashlib, json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicHermiteSpline
from astropy.time import Time
from astropy.coordinates import EarthLocation
from astropy.utils import iers
from astropy import units as u
from jplephem.spk import SPK

HERE=Path(__file__).resolve().parent
PARENT=HERE.parents[3]/'code'/'jupiter-itf-2011-2026'
AU=149597870.7
C=299792.458*86400/AU
DE440S='c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2'
# MPC ObsCodes, 2026-12-22. East longitude, rho cos(phi'), rho sin(phi').
OBS={'269':(289.30914,.875510,-.482349),'304':(289.30858,.875513,-.482346),
     '807':(289.1941,.86560,-.49980),'T09':(204.52396,.941711,.337239),
     'T14':(204.53109,.941717,.337240),'W84':(289.19358,.865572,-.499793)}
iers.conf.auto_download=False

def table(file):
    with file.open(newline='') as f:
        return list(csv.DictReader(f))

def inputs():
    state=json.loads((PARENT/'orbits.json').read_text())['solutions']['K']
    parent=[r for r in table(PARENT/'observations.csv') if r['case']=='K']
    if len(parent)!=17 or state['primary_tracklet']!='as09c2b':
        raise ValueError('Check parent catalogue version')
    rows=[(r['trkSub'],float(r['mjd_utc']),r['station'],float(r['ra_deg']),float(r['dec_deg'])) for r in parent]
    for r in table(HERE/'additions.csv'):
        rows.append((r['id'],Time(r['utc'],scale='utc').mjd,r['stn'],float(r['RA_deg']),float(r['Dec_deg'])))
    t,=table(HERE/'tentative.csv')
    if len(rows)!=50 or [x[2] for x in rows[17:]]!=['T14']*19+['W84']*14:
        raise ValueError('Unexpected membership or order')
    rows.append((t['id'],Time(t['utc'],scale='utc').mjd,t['station'],float(t['meas_ra']),float(t['meas_dec'])))
    return state,parent,rows

def observer(eph,utc,sites):
    """Barycentric position of the observing site at reception, AU."""
    arg=(utc.tdb.jd1,utc.tdb.jd2)
    earth=eph[0,3].compute(*arg)+eph[3,399].compute(*arg)
    east,c,s=np.array([OBS[x] for x in sites]).T
    lon=np.radians(east)
    loc=EarthLocation.from_geocentric(6378.137*c*np.cos(lon),6378.137*c*np.sin(lon),6378.137*s,unit=u.km)
    return ((earth+loc.get_gcrs_posvel(utc)[0].xyz.to_value(u.km))/AU).T

def integrate(eph,step,epoch,state,times):
    # Sample the Sun & eight system barycentres. Positions in AU, time in days.
    grid=np.arange(np.floor(times.min())-3,np.ceil(times.max())+3,step)
    pv=np.array([eph[0,k].compute_and_differentiate(2400000.5,grid) for k in [10,1,2,3,4,5,6,7,8]])/AU
    positions=CubicHermiteSpline(grid,pv[:,0].transpose(2,0,1),pv[:,1].transpose(2,0,1),extrapolate=False)
    mu=np.array([132712440041.9394,22031.86855,324858.592,403503.23550,42828.375816,
                 126712764.10,37940584.8418,5794556.40,6836527.10])*(86400**2/AU**3)
    a,d=np.radians([268.056595,64.495303])
    pole=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)])
    # Oblateness of Jupiter and the secular ring approximation to its four large moons.
    moment=.0146965735*71492**2*126686534.9
    moment+=sum(gm*r*r/2 for gm,r in zip([5959.916,3202.712,9887.833,7179.283],[421800,671100,1070400,1882700]))
    q=1.5*moment*(86400**2/AU**5)
    other=np.array([0,1,2,3,4,6,7,8])
    def force(mjd,y):
        x=y[:3]
        bodies=positions(mjd)
        p=bodies[other]-bodies[5]
        delta=p-x
        def grav(vec):
            return (mu[other]*np.sum(vec**2,axis=1)**(-1.5))@vec
        rr=x@x
        z=x@pole
        jupiter=-mu[5]*x/rr**1.5+q*((5*z*z/rr-1)*x-2*z*pole)/rr**2.5
        return np.concatenate((y[3:],jupiter+grav(delta)-grav(p)))
    arcs=[]
    for stop in [times.min()-1,times.max()+.1]:
        r=solve_ivp(force,(epoch,stop),state,method='DOP853',rtol=2e-12,atol=2e-15,dense_output=True,max_step=3.)
        if not r.success: raise ArithmeticError(r.message)
        arcs.append(r.sol)
    def bary(t):
        pos=positions(t)[:,5].copy()
        for branch,mask in zip(arcs,[t<epoch,t>=epoch]):
            pos[mask]+=branch(t[mask])[:3].T
        return pos
    return bary

def project(kernel,step):
    if hashlib.sha256(kernel.read_bytes()).hexdigest()!=DE440S: raise ValueError('Use the documented DE440s file')
    state,original,rows=inputs()
    times=Time([x[1] for x in rows],format='mjd',scale='utc')
    reception=times.tdb.mjd
    with SPK.open(str(kernel)) as eph:
        obs=observer(eph,times,[x[2] for x in rows])
        sat=integrate(eph,step,state['epoch_mjd_tdb'],state['state_au_au_per_day'],reception)
    emission=reception.copy()
    for _ in range(6):
        ray=sat(emission)-obs
        dist=np.linalg.norm(ray,axis=1)
        emission=reception-dist/C
    uvec=ray/dist[:,None]
    a,d=np.radians(np.array([x[3:] for x in rows])).T
    east=np.array([-np.sin(a),np.cos(a),a*0]).T
    north=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)]).T
    error=-np.degrees(np.column_stack([np.sum(uvec*v,axis=1) for v in [east,north]]))*3600
    expected=np.array([[r['east_oc_arcsec'],r['north_oc_arcsec']] for r in original],float)
    delta=np.linalg.norm(error[:17]-expected,axis=1)
    rad=np.linalg.norm(error,axis=1)
    print('Max difference vs 17 published O-C vectors (arcsec)',round(max(delta),6))
    for label,sl in [('parent',slice(17)),('CFHT',slice(17,36)),('DECam',slice(36,50)),('all additions',slice(17,50)),('tentative',slice(50,None))]:
        print(label,len(rad[sl]),'RMS',round(np.mean(rad[sl]**2)**.5,6),'max',round(max(rad[sl]),6))
    return rows,error,rad,delta

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--kernel',type=Path,required=True)
    ap.add_argument('--step',type=float,choices=[.25,.5,1.],default=.5)
    ap.add_argument('--out',type=Path)
    args=ap.parse_args()
    rows,err,rad,delta=project(args.kernel,args.step)
    if max(delta) > 0.003:
        raise ValueError('Published parent residuals not reproduced to 3 mas')
    if args.out:
        with args.out.open('x',newline='') as f:
            w=csv.writer(f)
            w.writerow(('id','mjd_utc','station','scope','east_as','north_as','radial_as'))
            for i,row in enumerate(rows):
                w.writerow([*row[:3],'control' if i<17 else ('addition' if i<50 else 'tentative'),*(f'{v:.7f}' for v in [*err[i],rad[i]])])

    with (HERE/'case-k.csv').open(newline='') as stream:
        reference=list(csv.DictReader(stream))
    if len(reference)!=len(rad): raise ValueError('Different epoch count')
    for i,r in enumerate(reference):
        if (r['id'],r['station'])!=(rows[i][0],rows[i][2]) or abs(float(r['mjd_utc'])-rows[i][1])>1e-7:
            raise ValueError('Mismatched epoch or observer')
    recorded=np.array([[r['east_as'],r['north_as']] for r in reference],float)
    if np.linalg.norm(err-recorded,axis=1).max()>.003:
        raise ValueError('Projection differs from recorded values by more than 3 mas')
