"""Measure the redshift of the lens galaxy hidden in the DESI DR1 spectrum of a lensed quasar.

For each target: read the public spectrum, fit and subtract a quasar model, then compare what is left with an
average old galaxy at every redshift from 0.02 to 1.2. "strength" is the matched-filter signal to noise of the best
redshift, "next" the strongest value at any other redshift. Lenses with a published redshift are run first as a check.

Needs numpy, scipy, astropy, s3fs. Reads only the rows it needs from the public bucket s3://desidata.
Usage: python3 measure_lens_redshifts.py            all targets, about a minute
       python3 measure_lens_redshifts.py J2124+1632  one target
"""
import io
import os
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import s3fs
from astropy.cosmology import FlatLambdaCDM
from astropy.io import fits
from scipy.ndimage import binary_dilation, gaussian_filter1d as smooth

HERE = os.path.dirname(os.path.abspath(__file__))
QSO_URL = "https://raw.githubusercontent.com/desihub/redrock-templates/0.7.2/rrtemplate-qso.fits"

# name, TARGETID, survey, program, healpix, quasar redshift (None: DESI sees mostly the lens), lens redshift
PUBLISHED = [
    ("J2205+1019", 39628036752018047, "main", "dark", 19376, 1.7774, 0.108),
    ("SDSS1155+6346", 39633429989428598, "main", "bright", 6133, 2.9132, 0.176),
    ("J0124-0033", 39627773001604745, "main", "bright", 18004, 2.8619, 0.211),
    ("SDSS1332+0347", 39627878710642095, "main", "bright", 26381, 1.4580, 0.191),
    ("J1220+0112", 39627818031646108, "main", "dark", 26290, 1.7309, 0.488),
    ("SDSSJ1617+3827", 39633049607996977, "main", "dark", 9797, 2.0790, 0.602),
    ("SDSS0924+0219", 2349999224520705, "main", "dark", 27318, 1.5245, 0.393),
    ("SDSS1138+0314", 39627866169672352, "main", "dark", 27004, 2.4443, 0.445),
    ("Q0957+561", 39633335340762625, "main", "bright", 7426, 1.4181, 0.356),
    ("SDSSJ1537+3014", 39628486750504439, "main", "bright", 9046, 1.5591, 0.490),
    ("CXCOJ1002+0203", 146572042043393, "sv1", "other", 27256, 2.0092, 0.439),
    ("B1600+434", 39633136493004806, "sv3", "dark", 9837, 1.6065, 0.414),
    ("J1003+0651", 39627950064145035, "main", "dark", 27528, 2.5903, 0.225),
]
NEW = [
    ("J0011-0845", 2789536501334016, "main", "dark", 17260, 1.6995, 0.521),
    ("J0028+0631", 39627941662950738, "main", "dark", 19524, 1.0697, 0.453),
    ("J0440-0905", 39627569221337679, "main", "dark", 22636, 2.1017, 0.419),
    ("J0642+5617", 39633338255806502, "main", "dark", 7069, 1.9264, 0.734),
    ("J0904+3343", 39632955244546560, "main", "bright", 5063, 2.4778, 0.408),
    ("J0943+3532", 39632990262790154, "main", "dark", 5669, 1.2113, 0.220),
    ("J1508+3844", 39633054108486152, "main", "dark", 9205, 2.3555, 0.744),
    ("J1515+3137", 39628517784162663, "main", "bright", 9069, 1.9782, 0.416),  # probable
    ("J1524+4801", 39633216830702309, "main", "bright", 11285, None, 0.262),
    ("J1550+0221", 39627843071644800, "main", "dark", 31429, 2.3974, 0.669),
    ("J1553+3149", 39628517922571370, "main", "dark", 9390, 2.5383, 0.398),
    ("J1709+3828", 39633049775771666, "main", "dark", 9528, 1.3486, 0.522),
    ("J2124+1632", 39628183523299627, "main", "bright", 12675, 1.2929, 0.341),
    ("J2250+2117", 39628292529062975, "main", "dark", 20147, 1.7416, 0.708),
    ("KIDS1042+0023", 39627799501212835, "main", "dark", 27052, 3.0962, 0.656),
    ("SDSSJ1458-0202", 39627740176979351, "main", "dark", 45052, None, 0.516),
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


def measure(args):
    fs, target, qso, galaxy = args
    name, tid, survey, program, hpx, zq, zref = target
    s = lens_strength(*read_spectrum(fs, tid, survey, program, hpx), zq, qso, galaxy)
    ok = ZGRID < (min(zq - 0.1, 1.2) if zq else 1.2)
    s = np.where(ok, s, -9)
    i = int(s.argmax())
    elsewhere = s[np.abs(ZGRID - ZGRID[i]) > 0.01 * (1 + ZGRID[i])].max()
    return name, zref, ZGRID[i], s[i], elsewhere


def delay_days(zl, zs, far, near, h0=70):
    """Arrival delay for the simplest lens (singular isothermal sphere), image distances in arcsec."""
    c = FlatLambdaCDM(H0=h0, Om0=0.3)
    dl, ds, dls = (x.to_value("m") for x in (c.angular_diameter_distance(zl), c.angular_diameter_distance(zs),
                                             c.angular_diameter_distance_z1z2(zl, zs)))
    a = np.radians(1 / 3600)
    return (1 + zl) * dl * ds / dls / 2.998e8 * 0.5 * (far**2 - near**2) * a**2 / 86400


if __name__ == "__main__":
    pick = set(sys.argv[1:])
    fs = s3fs.S3FileSystem(anon=True)
    qso, galaxy = load_templates()
    for title, group in (("Lenses with a published redshift", PUBLISHED), ("New lens redshifts", NEW)):
        todo = [(fs, t, qso, galaxy) for t in group if not pick or t[0] in pick]
        if not todo:
            continue
        print(f"\n{title}\n{'name':16s} {'listed':>7s} {'measured':>9s} {'strength':>9s} {'next':>6s}")
        with ThreadPoolExecutor(8) as pool:
            for name, zref, z, s, far in pool.map(measure, todo):
                print(f"{name:16s} {zref:7.3f} {z:9.4f} {s:9.1f} {far:6.1f}", flush=True)
    if not pick or "J2124+1632" in pick:
        print(f"\nJ2124+1632, simplest lens model, H0 = 70: delay {delay_days(0.341, 1.293, 2.550, 0.478):.0f} days"
              " (Gaia measured 171.8 +- 5.5)")
