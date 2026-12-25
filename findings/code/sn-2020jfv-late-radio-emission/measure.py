#!/usr/bin/env python3
"""Radio measurements at SN 2020jfv from public image cutouts (numpy, scipy, astropy).
usage: measure.py vlass_cutout_dir askap_cutout_dir
VLASS cutouts are named VLASS<epoch>.<ql|se>.fits, ASKAP cutouts carry their CASDA cube number (see archive.json).
Every flux density is the least-squares amplitude of the image's own restoring beam at a fixed position, without a background term.
Reads field_sources.csv and askap_images.csv next to this file; writes vlass_light_curve.csv, vlass_blank_fits.csv,
askap_light_curve.csv, askap_neighbours.csv, askap_blank_fits.csv, askap_1367_cutout.csv, askap_1367_two_component_blanks.csv and askap_joint_fits.csv."""
import csv, glob, os, re, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares, minimize
warnings.filterwarnings('ignore')
H = os.path.dirname(os.path.abspath(__file__)); RA, DE = 346.64893, 0.61214; HRA, HDE = 346.649935, 0.611587; CD = np.cos(np.radians(DE)); DAY0 = 58969.0      # 2020-04-30, adopted explosion date (arXiv:2107.14503)
rows = lambda n: list(csv.DictReader(open(os.path.join(H, n), newline='')))
fmt = lambda k, v: (round(float(v), 6 if k in ('ra_deg', 'dec_deg', 'mjd') else 3) if isinstance(v, (float, np.floating)) else v)
def write(n, R):
    with open(os.path.join(H, n), 'w', newline='') as f: w = csv.DictWriter(f, list(R[0])); w.writeheader(); w.writerows([{k: fmt(k, v) for k, v in r.items()} for r in R])
def cov(maj, mn, pa):
    s1, s2, t = maj/2.35482, mn/2.35482, np.radians(pa); u = np.array([np.sin(t), np.cos(t)]); v = np.array([np.cos(t), -np.sin(t)]); return s1**2*np.outer(u, u)+s2**2*np.outer(v, v)
class Image:
    def __init__(s, p):
        h = fits.open(p)[0]; s.H = h.header; s.d = np.squeeze(h.data).astype(float)*1e3; s.w = WCS(s.H).celestial; s.px = abs(s.H['CDELT2'])*3600; s.beam = (s.H['BMAJ']*3600, s.H['BMIN']*3600, s.H['BPA']); s.J = np.linalg.inv(cov(*s.beam))
        x, y = s.w.world_to_pixel_values(RA, DE); a, b = s.w.world_to_pixel_values(RA, DE+.01); s.rot = np.arctan2(float(a-x), float(b-y))
    def en(s, xx, yy, x, y): X, Y = (xx-x)*s.px, (yy-y)*s.px; c, z = np.cos(s.rot), np.sin(s.rot); return -(X*c-Y*z), X*z+Y*c
    def box(s, ra, de, n): x, y = [float(v) for v in s.w.world_to_pixel_values(ra, de)]; xi, yi = int(round(x)), int(round(y)); return x, y, np.s_[yi-n:yi+n+1, xi-n:xi+n+1], np.mgrid[yi-n:yi+n+1, xi-n:xi+n+1], min(xi, yi)-n >= 0 and xi+n < s.d.shape[1] and yi+n < s.d.shape[0]
    def fit(s, ra, de, e0=0., n0=0., free=False, R=1.0):
        n = int(np.ceil(1.3*R*s.beam[0]/s.px)); x, y, sl, (yy, xx), ok = s.box(ra, de, n)
        if not ok: return None
        z = s.d[sl]; e, q = s.en(xx, yy, x, y); J = s.J; Q = lambda a, b: J[0, 0]*(e-a)**2+2*J[0, 1]*(e-a)*(q-b)+J[1, 1]*(q-b)**2; m = Q(0, 0) < (R*2.35482)**2
        if not np.isfinite(z[m]).all(): return None
        P = lambda a, b: np.exp(-.5*Q(a, b))[m]
        if free: e0, n0 = least_squares(lambda p: p[2]*P(p[0], p[1])-z[m], [e0, n0, max(z[m].max(), .05)]).x[:2]
        p = P(e0, n0); return float((p*z[m]).sum()/(p*p).sum()), e0, n0
    def centroid_error(s, flux, pos, R=1.0):               # the fitted source added at empty positions and fitted again
        o = []; n = int(np.ceil(1.4*R*s.beam[0]/s.px)); J = s.J
        for a, b in pos:
            x, y, sl, (yy, xx), ok = s.box(a, b, n)
            if not ok: continue
            e, q = s.en(xx, yy, x, y); keep = s.d[sl].copy(); s.d[sl] += flux*np.exp(-.5*(J[0, 0]*e**2+2*J[0, 1]*e*q+J[1, 1]*q**2)); g = s.fit(a, b, free=True, R=R); s.d[sl] = keep
            if g and np.hypot(g[1], g[2]) < .6*s.beam[0]: o.append(g[1:])
        return np.std(o, axis=0)
def sep(a, b, S): return min(3600*np.hypot((q[0]-a)*CD, q[1]-b) for q in S)
def mad(a): a = np.asarray(a, float); a = a[np.isfinite(a)]; return 1.4826*np.median(abs(a-np.median(a)))
FS = [(r['source'], float(r['ra_deg']), float(r['dec_deg']), r['frame'] == 'True', r['scale'] == 'True') for r in rows('field_sources.csv')]; ALL = [f[1:3] for f in FS]+[(RA, DE)]
val = lambda g: g[0] if g else np.nan

def vlass(folder):
    E = ('1.1.ql', '2.1.ql', '3.1.ql', '4.1.ql', '2.1.se', '3.1.se'); I = {e: Image(f'{folder}/VLASS{e}.fits') for e in E}; rng = np.random.default_rng(3); P = []
    while len(P) < 1500:
        a, b = RA+rng.uniform(-.13, .13)/CD, DE+rng.uniform(-.13, .13)
        if sep(a, b, ALL) > 15: P.append((a, b))
    BL = [dict(position=k, ra_deg=a, dec_deg=b) for k, (a, b) in enumerate(P)]; LC = []
    for e in E:
        i = I[e]; f = i.fit(RA, DE, R=1.2)[0]; v = np.array([val(i.fit(a, b, R=1.2)) for a, b in P]); s = np.nanstd(v); t = i.H['DATE-OBS']; mjd = float((np.datetime64(t[:19])-np.datetime64('1858-11-17T00:00:00'))/np.timedelta64(1, 'D')); r = dict(epoch=e[:3], image={'ql': 'Quick Look', 'se': 'Single Epoch'}[e[4:]], date=t[:10], mjd=mjd, day=mjd-DAY0, beam_maj=i.beam[0], beam_min=i.beam[1], beam_pa=i.beam[2], flux_mjy=f, err_mjy=s, nucleus_flux_mjy=i.fit(HRA, HDE, R=1.2)[0], free_flux_mjy='', free_e_arcsec='', free_n_arcsec='', centroid_err_e='', centroid_err_n='')
        if f > 2.5*s: g = i.fit(RA, DE, free=True, R=1.2); c = i.centroid_error(g[0], P[:400], 1.2); r.update(free_flux_mjy=g[0], free_e_arcsec=g[1], free_n_arcsec=g[2], centroid_err_e=c[0], centroid_err_n=c[1])
        LC.append(r)
        for q, x in zip(BL, v): q[e.replace('.', '_')] = float(x)
    write('vlass_light_curve.csv', LC); write('vlass_blank_fits.csv', BL)

def askap(folder):
    info = {r['cube']: r for r in rows('askap_images.csv')}; I = {}
    for p in glob.glob(folder+'/*.fits'):
        c = re.search(r'imagecube-(\d+)', p).group(1)
        if c in info: I[c] = Image(p)
    order = sorted(I, key=lambda c: float(info[c]['mjd'])); rng = np.random.default_rng(5); P = []
    while len(P) < 400:
        r, t = 540*np.sqrt(rng.uniform()), rng.uniform(0, 2*np.pi); a, b = RA+r*np.sin(t)/3600/CD, DE+r*np.cos(t)/3600
        if sep(a, b, ALL) > 30: P.append((a, b))
    F = {}; fr = [f for f in FS if f[3]]; sc = [f for f in FS if f[3] or f[4]]; use = np.array([f[4] for f in sc])      # source B varies at 888 MHz and does not set the flux scale
    for c in order:                                        # image frame from the bright field sources, then fixed-position fits
        i = I[c]; g = np.array([(x[1], x[2], x[0]) for x in (i.fit(f[1], f[2], free=True) for f in fr) if x]); de, dn = np.average(g[:, 0], weights=g[:, 2]), np.average(g[:, 1], weights=g[:, 2]); F[c] = dict(de=de, dn=dn, sde=g[:, 0].std(), sdn=g[:, 1].std(), sn=val(i.fit(RA, DE, de, dn)), nb=[val(i.fit(f[1], f[2], de, dn)) for f in sc], bl=np.array([val(i.fit(a, b, de, dn)) for a, b in P]))
    scale = {}
    for band in ((800, 1000), (1300, 1400), (1600, 1700)):  # one flux-scale factor per image, relative to the band median
        cs = [c for c in order if band[0] < float(info[c]['mhz']) < band[1]]; A = np.array([F[c]['nb'] for c in cs])[:, use]; s = np.array([mad(F[c]['bl']) for c in cs]); A = A[:, np.isfinite(A).any(0)]; ok = np.isfinite(A); X = np.nan_to_num(A); ref = np.nanmedian(A, 0)
        for _ in range(6): W = ok/(s[:, None]**2+(.05*ref)**2); g = (X*ref*W).sum(1)/(ref**2*W).sum(1); ref = np.nanmedian(A/g[:, None], 0)
        W = ok/(s[:, None]**2+(.05*ref)**2); eg = (ref**2*W).sum(1)**-.5
        for c, x, y in zip(cs, g, eg): scale[c] = (x/np.median(g), y/np.median(g))
    LC, NB, BL = [], [], [dict(position=k, ra_deg=a, dec_deg=b) for k, (a, b) in enumerate(P)]
    for c in order:
        r, k, (g, eg) = info[c], F[c], scale[c]; LC.append(dict(cube=c, sbid=r['sbid'], survey=r['survey'], date=r['date'], mjd=float(r['mjd']), day=float(r['mjd'])-DAY0, mhz=r['mhz'], quality=r['quality'], beam_maj=I[c].beam[0], beam_min=I[c].beam[1], frame_e=k['de'], frame_n=k['dn'], flux_scale=g, flux_scale_err=eg, flux_mjy=k['sn']/g, err_mjy=float(np.nanstd(k['bl'])/g)))
        NB.append(dict(cube=c, mhz=r['mhz'], date=r['date'], **{f[0]: float(v/g) for f, v in zip(sc, k['nb'])}))
        for q, x in zip(BL, k['bl']): q['c'+c] = float(x/g)
    write('askap_light_curve.csv', LC); write('askap_neighbours.csv', NB); write('askap_blank_fits.csv', BL)
    c = '525030'; i, k = I[c], F[c]; n = 16; hE, hN = (HRA-RA)*3600*CD, (HDE-DE)*3600
    def cut(a, b): x, y, sl, (yy, xx), ok = i.box(a, b, n); e, q = i.en(xx, yy, x, y); return e-k['de'], q-k['dn'], i.d[sl], ok
    def two(a, b, fwhm):                                   # point source at the supernova plus the galaxy as a point or a round Gaussian at its centre
        e, q, z, ok = cut(a, b)
        if not ok: return None
        C1 = cov(*i.beam); C2 = C1+np.eye(2)*(fwhm/2.35482)**2; J2 = np.linalg.inv(C2); m = np.hypot(e, q) < 15.5; f = lambda J, a, b: np.exp(-.5*(J[0, 0]*(e-a)**2+2*J[0, 1]*(e-a)*(q-b)+J[1, 1]*(q-b)**2))[m]; return np.linalg.lstsq(np.c_[f(i.J, 0, 0), np.sqrt(np.linalg.det(C1)/np.linalg.det(C2))*f(J2, hE, hN)], z[m], rcond=None)[0]
    e, q, z, ok = cut(RA, DE); write('askap_1367_cutout.csv', [dict(e_arcsec=float(a), n_arcsec=float(b), mjy_per_beam=float(v)) for a, b, v in zip(e.ravel(), q.ravel(), z.ravel())]); g = i.fit(RA, DE, k['de'], k['dn'], free=True); print('1367 MHz, Aug 2025: beam', i.beam, 'free fit', g[0], g[1]-k['de'], g[2]-k['dn'], 'centroid error', i.centroid_error(g[0], P)); T = []
    for m, (a, b) in enumerate(P):
        u, v = two(a, b, 0), two(a, b, 8)
        if u is not None: T.append(dict(position=m, sn_point=float(u[0]), galaxy_point=float(u[1]), sn_disc8=float(v[0]), galaxy_disc8=float(v[1])))
    write('askap_1367_two_component_blanks.csv', T); print('two components', two(RA, DE, 0), two(RA, DE, 8), len(T))
    joint(I, {r['cube']: r for r in LC}, P)

def joint(I, L, P):                                        # one source fitted to many 0.9 GHz images at once, weighted like the flux averages
    low = [c for c in L if float(L[c]['mhz']) < 1000]; late, early = [c for c in low if L[c]['date'] > '2024-03-01'], [c for c in low if L[c]['date'] < '2024-03-01']; hE, hN = (HRA-RA)*3600*CD, (HDE-DE)*3600
    def load(cs, a, b, R=1.0, inject=0.):
        o = []
        for c in cs:
            i, r = I[c], L[c]; n = int(np.ceil(1.4*R*i.beam[0]/i.px)); x, y, sl, (yy, xx), ok = i.box(a, b, n)
            if not ok: return None
            e, q = i.en(xx, yy, x, y); e, q, z = e-r['frame_e'], q-r['frame_n'], i.d[sl]/r['flux_scale']; J = i.J; Q = J[0, 0]*e**2+2*J[0, 1]*e*q+J[1, 1]*q**2; m = Q < (R*2.35482)**2; g = np.exp(-.5*Q); o.append((e[m], q[m], z[m]+inject*g[m], 1/r['err_mjy']**2/(g[m]**2).sum(), cov(*i.beam)))
        return o
    def amp(D, e0, n0, fwhm=0.):                           # best flux at a fixed place, for a point or a round Gaussian, and the misfit
        num = den = zz = 0.
        for e, q, z, w, C1 in D:
            C2 = C1+np.eye(2)*(fwhm/2.35482)**2; J = np.linalg.inv(C2); g = np.sqrt(np.linalg.det(C1)/np.linalg.det(C2))*np.exp(-.5*(J[0, 0]*(e-e0)**2+2*J[0, 1]*(e-e0)*(q-n0)+J[1, 1]*(q-n0)**2)); num += w*(g*z).sum(); den += w*(g*g).sum(); zz += w*(z*z).sum()
        return num/den, zz-num**2/den
    def free(D): o = minimize(lambda p: amp(D, p[0], p[1])[1], [0., 0.], method='Nelder-Mead', options=dict(xatol=.01, fatol=1e-6)); return amp(D, *o.x)[0], o.x[0], o.x[1]
    s = free(load(late, RA, DE)); R = [dict(position='supernova', late_free_mjy=s[0], late_e_arcsec=s[1], late_n_arcsec=s[2], early_point_mjy=amp(load(early, RA, DE, 1.3), 0, 0)[0], early_galaxy8_mjy=amp(load(early, RA, DE, 1.3), hE, hN, 8.)[0], early_galaxy12_mjy=amp(load(early, RA, DE, 1.3), hE, hN, 12.)[0])]
    for k, (a, b) in enumerate(P):                         # empty positions: the late source is added there and fitted again
        D, F_ = load(late, a, b, inject=s[0]), load(early, a, b, 1.3)
        if D is None or F_ is None: continue
        t = free(D); R.append(dict(position=k, late_free_mjy=t[0], late_e_arcsec=t[1], late_n_arcsec=t[2], early_point_mjy=amp(F_, 0, 0)[0], early_galaxy8_mjy=amp(F_, hE, hN, 8.)[0], early_galaxy12_mjy=amp(F_, hE, hN, 12.)[0]))
    write('askap_joint_fits.csv', R); print('joint fits', R[0], len(R)-1)
if __name__ == '__main__': vlass(sys.argv[1]); askap(sys.argv[2])
