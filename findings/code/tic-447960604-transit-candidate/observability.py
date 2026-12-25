"""Velocity-extreme dates and visibility from La Silla for both stars (circular orbits)."""
import numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.auto_max_age=None
from astropy.time import Time; from astropy.coordinates import EarthLocation,SkyCoord,AltAz,get_sun,get_body; import astropy.units as u
L=EarthLocation.from_geodetic(-70.7313*u.deg,-29.2584*u.deg,2400*u.m)
S={'TIC 447960604':(136.071666,-42.974140,2458522.8611,109.03491),'TIC 282901810':(103.746539,-4.147602,2459579.7971,23.244021)}
def night(c,mid):   # mid: JD UTC near local midnight
    t=Time(mid+np.arange(-.4,.4,1/288),format='jd'); f=AltAz(obstime=t,location=L); sun=get_sun(t).transform_to(f).alt.deg; a=c.transform_to(f).alt.deg; k=(sun<-18)
    m=get_body('moon',Time(mid,format='jd'),L); s=get_sun(Time(mid,format='jd')); ms=c.separation(SkyCoord(m.ra,m.dec)).deg; ph=np.radians(SkyCoord(m.ra,m.dec).separation(SkyCoord(s.ra,s.dec)).deg)
    return (k&(a>30)).sum()/12,a[k].max(),ms,50*(1-np.cos(ph))
for n,(ra,de,T0,P) in S.items():
    c=SkyCoord(ra,de,unit='deg'); print('\n'+n)
    for i in range(400):
        for ph,l in((.25,'velocity min'),(.75,'velocity max')):
            j=T0+(i+ph)*P
            if 2461410<j<2461530:
                d=np.floor(j-.5-.2+.5)+.5+.2; h,am,ms,il=night(c,d); print(f"  {Time(j,format='jd').iso[:16]} {l}; within {1e2*(1-np.cos(2*np.pi*2/P)):.0f}% of peak for +-2 d; La Silla night {Time(d,format='jd').iso[:10]}: {h:.1f} h above 30 deg in full dark, highest {am:.0f} deg, Moon {ms:.0f} deg away {il:.0f}% lit")
        j=T0+i*P
        if 2461400<j<2461700:
            t=Time(j,format='jd',scale='tdb'); lt=t.light_travel_time(c,location=L); g=(t-lt).utc; f=AltAz(obstime=g,location=L); print(f"  transit mid {g.iso[:16]} UTC (La Silla): star {c.transform_to(f).alt.deg:.0f} deg up, Sun {get_sun(g).transform_to(f).alt.deg:.0f}")
