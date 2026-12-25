"""Check the new lensed quasars J0219+1451, J1254-0345 and J0223+0651 with public data only.

1. Spectrum: read the DESI DR1 spectrum, subtract a quasar model, and compare what is left with an average old galaxy
   at every redshift from 0.02 to 1.2. This gives the redshift of the galaxy in front.
2. Pictures: fit the Legacy Surveys DR10 cutouts (g, r, z) with a galaxy alone, with a galaxy plus one point source,
   and with a galaxy plus two point sources whose positions are left free. A lensed quasar needs two points on
   opposite sides of the galaxy with the same brightness ratio in every colour.

Needs numpy, scipy, astropy, s3fs, requests. Takes about three minutes.
Usage: python3 check_new_lenses.py              all objects
       python3 check_new_lenses.py J1254-0345   one object
"""
import io
import os
import sys
import urllib.request

import numpy as np
import requests
import s3fs
from astropy.cosmology import FlatLambdaCDM
from astropy.io import fits
from scipy.ndimage import binary_dilation, gaussian_filter1d as smooth
from scipy.optimize import least_squares, nnls
from scipy.signal import fftconvolve

HERE = os.path.dirname(os.path.abspath(__file__))
QSO_URL = "https://raw.githubusercontent.com/desihub/redrock-templates/0.7.2/rrtemplate-qso.fits"

# name, ra, dec, TARGETID, survey, program, healpix, quasar redshift
OBJECTS = [
    ("J0219+1451", 34.94962, 14.85712, 2790100551335936, "main", "dark", 539, 2.839),
    ("J1254-0345", 193.55013, -3.76571, 39627697399268128, "main", "dark", 26142, 1.304),
    ("J0223+0651", 35.77405, 6.85047, 2789910570336256, "main", "dark", 17909, 2.365),
]

STEP = 2e-4  # log10 wavelength per pixel
LOG0 = np.log10(3600.0)
WAVE = 10 ** (LOG0 + STEP * np.arange(int((np.log10(9824.0) - LOG0) / STEP)))
ZGRID = np.arange(0.02, 1.2, 0.0004)
SKY = [(5572, 5586), (5888, 5899), (6296, 6305), (6361, 6367), (6868, 6890), (7590, 7700)]
# quasar emission lines to ignore: rest wavelength, half width as a fraction of the wavelength
QSO_LINES = [(1216, .03), (1240, .02), (1400, .012), (1549, .016), (1640, .008), (1909, .016), (2799, .014),
             (3426.8, .004), (3729, .004), (3869.8, .004), (4102.9, .012), (4341.7, .012), (4862.7, .016),
             (4960.3, .005), (5008.2, .006), (5877, .01), (6564.6, .022)]


def read_spectrum(fs, tid, survey, program, hpx):
    """Return flux and inverse variance of one DESI target, the three arms merged onto WAVE."""
    path = (f"desidata/dr1/spectro/redux/iron/healpix/{survey}/{program}/{hpx // 100}/{hpx}/"
            f"coadd-{survey}-{program}-{hpx}.fits")
    num, ivar = np.zeros(WAVE.size), np.zeros(WAVE.size)
    with fs.open(path, block_size=2**20) as f, fits.open(f, lazy_load_hdus=True) as h:
        i = int(np.flatnonzero(h["FIBERMAP"].data["TARGETID"] == tid)[0])
        for arm in "BRZ":
            w = h[f"{arm}_WAVELENGTH"].data.astype(float)
            y = h[f"{arm}_FLUX"].section[i].astype(float)
            v = h[f"{arm}_IVAR"].section[i].astype(float)
            k = np.floor((np.log10(w) - LOG0) / STEP + 0.5).astype(int)
            ok = (k >= 0) & (k < WAVE.size) & (v > 0) & np.isfinite(y)
            num += np.bincount(k[ok], (y * v)[ok], WAVE.size)
            ivar += np.bincount(k[ok], v[ok], WAVE.size)
    for lo, hi in SKY:
        ivar[(WAVE > lo) & (WAVE < hi)] = 0
    return np.where(ivar > 0, num / np.maximum(ivar, 1e-30), 0), ivar


def quasar_model(flux, ivar, zq, qso):
    """Weighted fit of the DESI quasar templates, each allowed a quadratic slope change, with 5 sigma clipping."""
    qwave, qflux = qso
    x = np.linspace(-1, 1, WAVE.size)
    t = np.array([np.interp(WAVE / (1 + zq), qwave, q) for q in qflux])
    basis = np.vstack([t, t * x, t * x**2, [np.ones_like(x), x, x**2]])
    basis /= np.sqrt((basis**2).mean(axis=1) + 1e-30)[:, None]
    good, s = ivar > 0, np.sqrt(ivar)
    for _ in range(3):
        a = basis[:, good] * s[good]
        n = a @ a.T
        n[np.diag_indices_from(n)] += 1e-8 * np.trace(n) / len(n)
        model = np.linalg.solve(n, a @ (flux * s)[good]) @ basis
        good &= np.abs((flux - model) * s) < 5
    return model


def lens_strength(flux, ivar, zq, qso, galaxy):
    """Matched-filter signal to noise of the old-galaxy template at every redshift in ZGRID."""
    ivar = ivar.copy()
    if zq is not None:
        ivar[WAVE < 1260 * (1 + zq)] = 0  # skip the forest of hydrogen absorption
        for line, width in QSO_LINES:
            ivar[np.abs(WAVE / (line * (1 + zq)) - 1) < width] = 0
        flux = flux - quasar_model(flux, ivar, zq, qso)
    # keep only structure narrower than about 1%: spectral lines, not the continuum
    flux = flux - smooth(flux * ivar, 17) / np.maximum(smooth(ivar, 17), 1e-30)
    used = (ivar > 0).astype(float)
    s = np.clip(flux * np.sqrt(ivar), -5, 5)
    noise = np.sqrt(smooth(s**2 * used, 60) / np.maximum(smooth(used, 60), 1e-3))
    ivar = ivar / np.maximum(noise, 1) ** 2  # errors never smaller than the real scatter
    if zq is not None:
        flux = np.where(np.abs(flux * np.sqrt(ivar)) > 6, 0, flux)
    gwave, gflux = galaxy
    t = np.array([np.interp(WAVE / (1 + z), gwave, gflux, left=0, right=0) for z in ZGRID])
    norm = (t**2) @ ivar
    return np.where(norm > 0, (t @ (flux * ivar)) / np.sqrt(np.maximum(norm, 1e-30)), 0)


def load_templates():
    with urllib.request.urlopen(QSO_URL, timeout=60) as r:
        data = r.read()
    with fits.open(io.BytesIO(data)) as h:
        q, hd = h[0].data.astype(float), h[0].header
    qw = hd["CRVAL1"] + hd["CDELT1"] * np.arange(q.shape[1])
    qw = 10**qw if qw.max() < 10 else qw
    w, g = np.loadtxt(os.path.join(HERE, "old_galaxy_template.csv"), delimiter=",", skiprows=1).T
    lw = np.arange(np.log10(w[0]), np.log10(w[-1]), STEP)
    g = np.interp(10**lw, w, g)
    empty = binary_dilation(g == 0, iterations=60)
    empty[:60] = empty[-60:] = True
    for lo, hi in ((3715, 3742), (4940, 5025), (6530, 6600)):  # gas emission lines: vary from galaxy to galaxy
        empty |= (10**lw > lo) & (10**lw < hi)
    g = np.where(empty, 0, g - smooth(g, 17))
    return (qw, q), (10**lw, g)


PIX = 0.262  # arcsec per pixel
BANDS = "grz"


def cutout(ra, dec, size=61):
    """Legacy Surveys DR10 pictures, inverse variances and star shapes in g, r, z."""
    base, where = "https://www.legacysurvey.org/viewer/", f"ra={ra}&dec={dec}&layer=ls-dr10&bands={BANDS}"
    get = lambda url: fits.open(io.BytesIO(requests.get(base + url, timeout=90).content))
    h = get(f"fits-cutout?{where}&pixscale={PIX}&size={size}&invvar")
    psf = [x.data for x in get(f"coadd-psf/?{where}") if x.data is not None]
    psf = list(psf[0]) if len(psf) == 1 and psf[0].ndim == 3 else psf
    m = min(p.shape[0] for p in psf)
    trim = lambda p: p[(p.shape[0] - m) // 2:(p.shape[0] + m) // 2, (p.shape[0] - m) // 2:(p.shape[0] + m) // 2]
    return h[0].data, h[1].data, [trim(p) / trim(p).sum() for p in psf]


def sersic(n, x0, y0, log_re, axis, angle, index, over=3):
    c = (np.arange(n * over) + 0.5) / over - 0.5
    x, y = np.meshgrid(c - x0, c - y0)
    q = 1 / (1 + np.exp(-axis))
    u, v = x * np.cos(angle) + y * np.sin(angle), -x * np.sin(angle) + y * np.cos(angle)
    r = np.sqrt(q * u**2 + v**2 / q + 1e-3) / np.exp(log_re)
    b = 2 * index - 1 / 3 + 0.009876 / index
    return np.exp(-b * (r ** (1 / index) - 1)).reshape(n, over, n, over).mean(axis=(1, 3))


def point(psf, n, x, y):
    """The star shape moved to (x, y) with a Fourier shift."""
    m = psf.shape[0]
    f = np.fft.fft2(np.pad(psf, (0, n)))
    k = np.fft.fftfreq(n + m)
    dx, dy = x - (m - 1) / 2 + m, y - (m - 1) / 2 + m
    return np.real(np.fft.ifft2(f * np.exp(-2j * np.pi * (k[None] * dx + k[:, None] * dy))))[m:m + n, m:m + n]


class Picture:
    def __init__(self, ra, dec, radius=12):
        self.image, self.ivar, self.psf = cutout(ra, dec)
        self.n = self.image.shape[1]
        self.c = self.n // 2
        y, x = np.mgrid[:self.n, :self.n]
        self.inside = np.hypot(x - self.c, y - self.c) < radius

    def parts(self, p, k):
        """Galaxy, point sources and flat sky in band k, each with unit brightness."""
        gal = fftconvolve(sersic(self.n, *p[:6]), self.psf[k], "same")
        return np.array([gal] + [point(self.psf[k], self.n, *q) for q in p[6:].reshape(-1, 2)] + [np.ones_like(gal)])

    def weight(self, k):
        w = np.sqrt(np.maximum(self.ivar[k], 0)) * self.inside
        return w / np.sqrt(1 + (0.02 * np.maximum(self.image[k], 0) * w) ** 2)  # 2% floor for the star shape

    def residual(self, p, full=False):
        out, flux = [], []
        for k in range(len(BANDS)):
            w, a = self.weight(k), self.parts(p, k)
            design, data = (a * w)[:, self.inside], (self.image[k] * w)[self.inside]
            c, _ = nnls(np.vstack([design, -design[-1:]]).T, data)
            c = np.r_[c[:-2], c[-2] - c[-1]]
            out.append(data - c @ design)
            err = np.sqrt(np.diag(np.linalg.pinv(design @ design.T)))
            flux.append((c, err))
        return flux if full else np.concatenate(out)

    def fit(self, p):
        points = (len(p) - 6) // 2
        lo = np.r_[5, 5, -1.5, -2, -9, 0.5, np.full(2 * points, 2.0)]
        hi = np.r_[self.n - 5, self.n - 5, 3.5, 5, 9, 6, np.full(2 * points, self.n - 2.0)]
        scale = np.r_[0.5, 0.5, 0.3, 1, 0.5, 1, np.full(2 * points, 0.5)]
        r = least_squares(self.residual, p, bounds=(lo, hi), x_scale=scale, max_nfev=30)
        return r.x, 2 * r.cost


def two_point_fit(pic):
    """Best galaxy + 2 points, started from a grid of image pairs at all angles around the galaxy."""
    gal, chi_gal = pic.fit(np.array([pic.c, pic.c, np.log(3.0), 1.0, 0.5, 3.0]))
    start = np.r_[gal[:2], np.log(3.0), 1.0, gal[4], 3.0]
    grid = []
    for t in np.arange(8) * np.pi / 8:
        for r1 in (0.6, 1.2):
            for r2 in (0.6, 1.2):
                d = np.array([np.cos(t), np.sin(t)]) / PIX
                p = np.r_[start, gal[:2] + r1 * d, gal[:2] - r2 * d]
                grid.append(((pic.residual(p) ** 2).sum(), tuple(p)))
    best, chi_two = min((pic.fit(np.array(p)) for _, p in sorted(grid)[:2]), key=lambda x: x[1])
    chi_one = min(pic.fit(np.r_[best[:6], best[i:i + 2]])[1] for i in (6, 8))
    return best, chi_gal, chi_one, chi_two


def lens_numbers(zl, zs, far, near):
    """Velocity dispersion (km/s) and delay (days) for the simplest lens, a singular isothermal sphere, H0 = 70."""
    c = FlatLambdaCDM(H0=70, Om0=0.3)
    dl, ds, dls = (x.to_value("m") for x in (c.angular_diameter_distance(zl), c.angular_diameter_distance(zs),
                                             c.angular_diameter_distance_z1z2(zl, zs)))
    a = np.radians(1 / 3600)
    sigma = 2.998e5 * np.sqrt((far + near) / 2 * a * ds / dls / (4 * np.pi))
    return sigma, (1 + zl) * dl * ds / dls / 2.998e8 * 0.5 * (far**2 - near**2) * a**2 / 86400


if __name__ == "__main__":
    pick = set(sys.argv[1:])
    fs = s3fs.S3FileSystem(anon=True)
    qso, galaxy = load_templates()
    for name, ra, dec, tid, survey, program, hpx, zq in OBJECTS:
        if pick and name not in pick:
            continue
        s = lens_strength(*read_spectrum(fs, tid, survey, program, hpx), zq, qso, galaxy)
        s = np.where(ZGRID < zq - 0.1, s, -9)
        i = int(s.argmax())
        other = s[np.abs(ZGRID - ZGRID[i]) > 0.01 * (1 + ZGRID[i])].max()
        zl = ZGRID[i]
        print(f"\n{name}: quasar z = {zq}, galaxy in front z = {zl:.3f} (strength {s[i]:.1f}, next best {other:.1f})")
        pic = Picture(ra, dec)
        p, chi_gal, chi_one, chi_two = two_point_fit(pic)
        print(f"  chi2 for {3 * pic.inside.sum()} pixels: galaxy {chi_gal:.0f}, + 1 point {chi_one:.0f}, "
              f"+ 2 points {chi_two:.0f}")
        d = (p[6:].reshape(-1, 2) - p[:2]) * PIX * [-1, 1]
        r = np.hypot(*d.T)
        a, b = np.argsort(r)
        angle = np.degrees(np.arccos(d[0] @ d[1] / r[0] / r[1]))
        sigma, delay = lens_numbers(zl, zq, r[b], r[a])
        print(f"  images at (E, N) = {np.round(d[a], 2)} and {np.round(d[b], 2)} arcsec from the galaxy, "
              f"{np.hypot(*(d[0] - d[1])):.2f} apart, {angle:.0f} degrees apart as seen from the galaxy")
        for band, (c, e) in zip(BANDS, pic.residual(p, full=True)):
            near, far = c[1 + a], c[1 + b]
            ratio = near / far
            err = ratio * np.hypot(e[1 + a] / near, e[1 + b] / far)
            print(f"  {band}: magnitudes {22.5 - 2.5 * np.log10(near):.2f} (near) {22.5 - 2.5 * np.log10(far):.2f} (far),"
                  f" near/far = {ratio:.2f} +- {err:.2f}")
        print(f"  simplest lens: velocity dispersion {sigma:.0f} km/s, delay about {delay:.0f} days")
