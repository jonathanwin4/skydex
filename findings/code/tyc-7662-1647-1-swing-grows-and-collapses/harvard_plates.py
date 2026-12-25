"""Fetches the light curves of the star and of a steady neighbour of the same colour from the Harvard plates (DASCH DR7) and picks the usable plates.
Usage: python3 harvard_plates.py   (needs numpy, pandas, astropy, requests; writes harvard.csv and harvard_neighbour.csv into the current folder)"""
import io, time, requests, numpy as np, pandas as pd, astropy.units as u
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
A = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; H = {'User-Agent': 'archive-client/1.0'}
def table(what, **q):
    for _ in range(5):
        r = requests.post(A + what, json=dict(refcat='apass', **q), headers=H, timeout=180); time.sleep(3)
        if r.status_code != 429: break
        time.sleep(90)   # the service asks for a pause
    r.raise_for_status(); return pd.read_csv(io.StringIO('\n'.join(r.json())), low_memory=False)
def plates(ra, de):
    b = table('querycat', ra_deg=ra, dec_deg=de, radius_arcsec=10).sort_values('num_matches').iloc[-1]
    x = table('lightcurve', gsc_bin_index=int(b.gsc_bin_index), ref_number=int(b.ref_number)); print(len(x), 'plates of the field')
    x = x[x.magcal_magdep.notna() & (x.time_accuracy_days <= .05) & (x.magcal_local_rms < .45) & x.limiting_mag_local.notna()].copy()
    f = x.aflags.fillna(0).astype('int64').values; x = x[(((f >> 11) | (f >> 12) | (f >> 15) | (f >> 23) | (f >> 28)) & 1) == 0]   # defects, blends, bad calibration
    x = x[x.limiting_mag_local - x.magcal_magdep.median() > .2]
    T = Time(x.date_jd.values, format='jd', scale='utc', location=EarthLocation.from_geodetic(-71.1, 42.5, 100)); x['mjd_sun'] = (T.tdb + T.light_travel_time(SkyCoord(ra * u.deg, de * u.deg))).jd - 2400000.5
    x['year'] = 2000 + (x.mjd_sun - 51544.5) / 365.25; x['mag'] = x.magcal_magdep; x = x.groupby('series').filter(lambda g: len(g) >= 8)
    x['dmag'] = x.mag - x.groupby('series').mag.transform('median'); x = x[abs(x.dmag) < 4 * 1.4826 * np.median(abs(x.dmag))]
    x['err'] = x.groupby('series').dmag.transform(lambda v: max(1.4826 * np.median(abs(v - v.median())), .08)); x['plate'] = x.series + x.plate_number.astype(int).astype(str)
    return x.sort_values('mjd_sun')[['plate', 'series', 'mjd_sun', 'year', 'mag', 'dmag', 'err']].round(dict(mjd_sun=4, year=3, mag=3, dmag=3, err=3))
if __name__ == '__main__':
    for name, ra, de in (('harvard.csv', 128.489047, -38.527783), ('harvard_neighbour.csv', 128.415482, -38.400933)): d = plates(ra, de); d.to_csv(name, index=False); print(name, len(d))
