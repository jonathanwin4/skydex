"""Which companion makes the dip of WDJ0836+2258? Needs numpy.   python3 companion_models.py

White dwarf: disc with linear limb darkening, 0.47 solar masses. Its companion crosses it on a circular orbit of 66.644 minutes. Each kind of companion is fitted to the
single measurements within 7 minutes of predicted mid-eclipse: ZTF (ztf_points.csv, detections; second run ztf_image_points.csv) and ATLAS (atlas_points.csv).
Free in every fit: inclination, white dwarf radius and one time shift. Exposures last 30 seconds.
Three measured values are added to the chi-square: the radius of 0.0149 +- 0.0012 solar radii that brightness and Gaia distance give if all light comes from the white dwarf (a
second light source makes it smaller), the surface gravity from the DESI and Keck spectra (log g 7.78 +- 0.10) and the white dwarf's velocity amplitude from the Keck spectra (numbers.csv: both_exact and both_total).
Second white dwarf: may shine, and may be up to 15% larger than a cold one; the lightest ones (0.16 to 0.20 solar masses) also up to 0.043 solar radii."""
import csv
from pathlib import Path
from statistics import median
import numpy as np
H = Path(__file__).parent; read = lambda n: list(csv.DictReader((H/n).open(encoding='utf-8'))); S = read('star.csv')[0]; Q = {r['key']: r['value'] for r in read('numbers.csv')}; K1, EK = float(Q['both_exact']), float(Q['both_total'])
P, T0 = float(S['period_h'])/24, float(S['mid_eclipse_bjd_tdb']); PM = P*1440; M1, R0, E0 = float(S['wd_mass_used_msun']), float(S['wd_radius_rsun']), float(S['wd_radius_err_rsun'])
minutes = lambda t: ((t-T0)/P+.5) % 1*PM-PM/2; ring = (np.arange(20)+.5)/20; weight = (1-.36*(1-np.sqrt(1-ring**2)))*ring; weight /= weight.sum(); T = np.arange(-8, 8.001, .05); orbit = lambda m: 4.208*m**(1/3)*P**(2/3)


def data(which):
    m, f, e = [], [], []
    if which == 'light curve':
        for r in read('ztf_points.csv'):
            if r['kind'] == 'D': x = 10**(-.4*float(r['dmag'])); m.append(minutes(float(r['bjd_tdb_mid']))); f.append(x); e.append(max(.921*x*float(r['err']), .03))
    else:
        U = [r for r in read('ztf_image_points.csv') if r['used'] == '1']; base = {b: median(float(r['flux_ujy']) for r in U if r['filter'] == b and 'normal' in r['group']) for b in {r['filter'] for r in U}}
        for r in U: m.append(minutes(float(r['bjd_tdb_mid']))); f.append(float(r['flux_ujy'])/base[r['filter']]); e.append(max(float(r['error_ujy'])/base[r['filter']], .03))
    A = read('atlas_points.csv')
    for b in 'co':
        q = [(minutes(float(r['bjd_tdb_mid'])), float(r['flux_ujy']), float(r['err_ujy'])) for r in A if r['band'] == b]; n = median(x[1] for x in q if abs(x[0]) > 2.2); m += [x[0] for x in q]; f += [x[1]/n for x in q]; e += [x[2]/n for x in q]
    m, f, e = map(np.array, (m, f, e)); k = abs(m) < 7; return m[k], f[k], e[k]


def curve(r1, r2, a, cosi, shine):
    x = 2*np.pi*T/PM; d = (a*np.sqrt(np.sin(x)**2+(cosi*np.cos(x))**2)/r1)[:, None]; p = r2/r1
    y = 1-(np.arccos(np.clip((d*d+ring**2-p*p)/(2*d*ring), -1, 1))/np.pi*weight).sum(1)/(1+shine); return np.convolve(np.pad(y, 10, mode='edge'), np.ones(10)/10, 'same')[10:-10]


def best(D, bodies, shines=(0,)):
    m, f, e = D; top = (1e9,)
    for M2, R2 in bodies:
        a = orbit(M1+M2); K = 2*np.pi*a*695700/(P*86400)*M2/(M1+M2)
        for l in shines:
            for r1 in np.arange(.0110, .0181, .0005):
                size = ((r1*(1+l)**.5-R0)/E0)**2+((np.log10(27398*M1/r1**2)-7.78)/.10)**2
                if size > 40: continue
                for c in np.linspace(0, (r1+R2)/a, 60):
                    other = size+((K*np.sqrt(1-c*c)*(1-l*M1/M2)/(1+l)-K1)/EK)**2
                    y = curve(r1, R2, a, c, l)
                    if not .12 < 1-y.min() < .75: continue
                    for s in (-.3, -.2, -.1, 0, .1, .2): z = np.sum(((f-np.interp(m-s, T, y))/e)**2); top = min(top, (z+other, z, M2, R2, r1, np.degrees(np.arccos(c)), l, s, 1-y.min()))
    return top


VR = lambda m: .0114*np.sqrt((m/1.44)**(-2/3)-(m/1.44)**(2/3))*(1+3.5*(m/.00057)**(-2/3)+.00057/m)**(-2/3)      # cold white dwarf, Verbunt & Rappaport 1988
LIGHT = (0, .1, .2, .4, .8)
KINDS = {'brown dwarf, 0.04 to 0.07 solar masses, 0.075 to 0.10 solar radii': ([(a, b) for a in (.04, .05, .06, .07) for b in (.075, .08, .085, .09, .095, .10)], (0,)),
         'star at the lower limit, 0.075 solar masses, 0.09 to 0.10 solar radii': ([(.075, b) for b in (.09, .095, .10)], (0,)),
         'smallest stars, 0.08 to 0.09 solar masses, 0.10 to 0.11 solar radii': ([(a, b) for a in (.08, .09) for b in (.10, .105, .11)], (0,)),
         'dark body below 13 Jupiter masses, up to 0.056 solar radii (such as a light helium donor)': ([(.012, b) for b in (.006, .009, .012, .015, .02, .03, .04, .05, .056)], (0,)),
         'second white dwarf of normal size': ([(a, VR(a)*k) for a in (.2, .25, .3, .4, .5, .6, .8, 1., 1.2) for k in (1, 1.08, 1.15)], LIGHT),
         'second white dwarf, puffed up to 0.025 to 0.043 solar radii': ([(a, b) for a in (.16, .18, .2) for b in (.025, .03, .035, .043)], LIGHT)}
if __name__ == '__main__':
    for which in ('light curve', 'images'):
        D = data(which); print(f'ZTF {which} and ATLAS: {len(D[0])} measurements, chi-square without a dip {np.sum(((D[1]-1)/D[2])**2):.1f}')
        for name, (bodies, shines) in KINDS.items(): b = best(D, bodies, shines); print(f'  {name}: {b[0]:.1f}, light curve alone {b[1]:.1f}   (mass {b[2]:.3f}, radius {b[3]:.4f}, white dwarf {b[4]:.4f}, inclination {b[5]:.1f}, its light {b[6]}, shift {b[7]:+.1f} min, depth {100*b[8]:.0f}%)')
