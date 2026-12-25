"""Measure the source emission lines of five Euclid lenses in public DESI DR1 spectra.
Needs: numpy, scipy, astropy, s3fs. Reads only the rows it needs from the public bucket s3://desidata.
"""
import numpy as np, s3fs
from astropy.io import fits
from scipy.ndimage import median_filter

# name, TARGETID, healpix, program, lens redshift, source redshift
TARGETS = [
    ("J1420+4241", 39633127328450465, 10603, "bright", 0.3064, 1.1497),
    ("J0051+0630", 39627941755227801, 18164, "dark", 0.5221, 0.9927),
    ("J1021+6851", 39633478819512475, 7626, "bright", 0.1842, 0.3461),
    ("J1715+5640", 39633346430501515, 10180, "bright", 0.2904, 0.7528),
    ("J1242+7135", 39633501770745286, 12003, "bright", 0.2263, 0.9153),
]
LINES = {  # vacuum rest wavelengths (Angstrom) and relative weights
    "[O II]": [(3727.09, 0.43), (3729.88, 0.57)], "H-gamma": [(4341.69, 1)], "H-beta": [(4862.69, 1)],
    "[O III]": [(5008.24, 1)], "H-alpha": [(6564.61, 1)],
}
BASE = "desidata/dr1/spectro/redux/iron/healpix/main"


def spectrum(fs, tid, hpx, prog):
    """Return [(wave, flux, ivar)] for the three arms of one target's coadded spectrum."""
    path = f"{BASE}/{prog}/{hpx // 100}/{hpx}/coadd-main-{prog}-{hpx}.fits"
    with fs.open(path, block_size=2**20) as f, fits.open(f, lazy_load_hdus=True) as h:
        i = int(np.flatnonzero(h["FIBERMAP"].data["TARGETID"] == tid)[0])
        return [(h[f"{a}_WAVELENGTH"].data.astype(float), h[f"{a}_FLUX"].section[i].astype(float),
                 h[f"{a}_IVAR"].section[i].astype(float)) for a in "BRZ"]


def matched_filter(w, r, iv, line, z, width=1.0):
    """Flux and error of a narrow line at redshift z in a continuum-subtracted spectrum."""
    g = sum(a * np.exp(-0.5 * ((w - l * (1 + z)) / width) ** 2) / width / 2.5066 for l, a in line)
    k = np.abs(w - line[0][0] * (1 + z)) < 12
    den = (g[k] ** 2 * iv[k]).sum()
    return ((g[k] * r[k] * iv[k]).sum() / den, den**-0.5) if den > 0 else (np.nan, np.nan)


def measure(arms, z):
    """Flux, error and empirical S/N (scaled by the scatter at 400 nearby blank positions) for each line."""
    out = {}
    for name, line in LINES.items():
        l0 = line[0][0] * (1 + z)
        for w, f, iv in arms:
            if not w[0] + 30 < l0 < w[-1] - 30:
                continue
            r = f - median_filter(f, 125)  # 100 Angstrom running median removes the lens galaxy's continuum
            a, e = matched_filter(w, r, iv, line, z)
            dz = np.r_[np.linspace(-0.04, -0.004, 200), np.linspace(0.004, 0.04, 200)]
            blank = np.array([np.divide(*matched_filter(w, r, iv, line, z + d)) for d in dz])
            scale = 1.4826 * np.nanmedian(np.abs(blank - np.nanmedian(blank)))
            sn = a / e / max(scale, 1.0)
            if name not in out or out[name][2] < sn:  # arms overlap: keep the better one
                out[name] = (a, e * max(scale, 1.0), sn)
    return out


if __name__ == "__main__":
    fs = s3fs.S3FileSystem(anon=True)
    for name, tid, hpx, prog, zl, zs in TARGETS:
        m = measure(spectrum(fs, tid, hpx, prog), zs)
        print(name, f"lens z={zl} source z={zs} |",
              "; ".join(f"{k} {v[0]:.1f}+-{v[1]:.1f} ({v[2]:.1f} sigma)" for k, v in m.items()))
