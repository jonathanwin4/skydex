"""Reddening-map samplers and the on-source minus ring estimator."""
import hashlib
from functools import cache
from pathlib import Path

import numpy as np
from astropy import units as u
from astropy.io import fits
from astropy_healpix import HEALPix
from scipy.ndimage import map_coordinates

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SF11 = 0.86          # Schlafly & Finkbeiner 2011 rescaling of SFD
TAU_TO_EBV = 1.49e4  # Planck 2013 XI, E(B-V) per tau353

HEALPIX = {  # name: (file, column, factor to E(B-V))
    "csfd": ("csfd/csfd_ebv.fits", 0, SF11),
    "gnilc": ("gnilc/COM_CompMap_Dust-GNILC-Model-Opacity_2048_R2.01.fits", 0, TAU_TO_EBV),
    "p13tau": ("planck13/HFI_CompMap_ThermalDustModel_2048_R1.20.fits", 0, TAU_TO_EBV),
    "p13xgal": ("planck13/HFI_CompMap_ThermalDustModel_2048_R1.20.fits", 2, 1.0),
}


@cache
def _healpix(name):
    path, col, factor = HEALPIX[name]
    npy = DATA / f"{name}.npy"
    if not npy.exists():
        with fits.open(DATA / path, memmap=True) as h:
            table = h[1].data
            np.save(npy, np.asarray(table[table.names[col]], dtype="f4").ravel())
    values = np.load(npy, mmap_mode="r")
    order = fits.getheader(DATA / path, 1)["ORDERING"].strip().lower()  # Planck 2013 is NESTED, the others RING
    return HEALPix(nside=int((values.size / 12) ** 0.5), order=order), values, factor


@cache
def _zea(kind, cap):
    return fits.getdata(DATA / f"sfd/SFD_{kind}_4096_{cap}.fits")


def _zea_sample(kind, l, b, order):
    out = np.empty(np.shape(l))
    for cap, n in (("ngp", 1), ("sgp", -1)):
        m = (b >= 0) if n == 1 else (b < 0)
        r = np.sqrt(1 - n * np.sin(np.radians(b[m]))) * 2048
        x, y = r * np.cos(np.radians(l[m])) + 2047.5, -n * r * np.sin(np.radians(l[m])) + 2047.5
        out[m] = map_coordinates(_zea(kind, cap), [y, x], order=order, mode="nearest", output="f8")
    return out


def sample(name, l, b):
    """Map value at Galactic coordinates in degrees. SF11 scale, except p13xgal: published units, gain 1.26."""
    l, b = np.asarray(l, float), np.asarray(b, float)
    if name == "sfd":
        return SF11 * _zea_sample("dust", l, b, 1)
    hp, values, factor = _healpix(name)
    return factor * hp.interpolate_bilinear_lonlat(l.ravel() * u.deg, b.ravel() * u.deg, values).reshape(l.shape)


def source_removed(l, b):
    """True where SFD replaced a catalogued source by the median of its surroundings (mask bit 4)."""
    return (_zea_sample("mask", np.asarray(l, float), np.asarray(b, float), 0).astype(int) & 16) > 0


def offset(l, b, r_arcmin, pa):
    """Great-circle offset. Angles in degrees except r in arcmin."""
    d, t, b0 = np.radians(r_arcmin / 60), np.radians(pa), np.radians(b)
    sb = np.sin(b0) * np.cos(d) + np.cos(b0) * np.sin(d) * np.cos(t)
    dl = np.arctan2(np.sin(t) * np.sin(d) * np.cos(b0), np.cos(d) - np.sin(b0) * sb)
    return (l + np.degrees(dl)) % 360, np.degrees(np.arcsin(np.clip(sb, -1, 1)))


def excess(name, l, b, r1, width=20.0, n_r=4, n_az=24):
    """Value at the position minus the local foreground, and that foreground.

    The foreground is the median over antipodal pair means in a ring, so a linear gradient cancels.
    """
    l, b, r1 = (np.asarray(a, float) for a in np.broadcast_arrays(l, b, r1))
    r = r1[..., None, None] + (np.arange(n_r)[:, None] + 0.5) * width / n_r
    pa = np.arange(n_az) * 360 / n_az
    ll, bb = offset(l[..., None, None], b[..., None, None], *np.broadcast_arrays(r, pa))
    v = sample(name, ll, bb)
    pairs = 0.5 * (v[..., : n_az // 2] + v[..., n_az // 2 :])
    fg = np.median(pairs.reshape(*l.shape, -1), axis=-1)
    return sample(name, l, b) - fg, fg


def require_frozen():
    """Blind guard: supernova positions may be sampled only once the protocol hash matches."""
    want = (ROOT / "protocol.sha256").read_text().split()[0]
    have = hashlib.sha256((ROOT / "protocol.md").read_bytes()).hexdigest()
    assert want == have, "protocol.md differs from the frozen version"


if __name__ == "__main__":
    # A linear gradient must cancel and offsets must have the requested length.
    rng = np.random.default_rng(1)
    l, b = rng.uniform(0, 360, 500), np.degrees(np.arcsin(rng.uniform(-0.98, 0.98, 500)))
    l2, b2 = offset(l, b, 25.0, rng.uniform(0, 360, 500))
    from astropy.coordinates import SkyCoord
    sep = SkyCoord(l, b, unit="deg", frame="galactic").separation(SkyCoord(l2, b2, unit="deg", frame="galactic"))
    assert np.allclose(sep.arcmin, 25, atol=1e-6)
    _s = sample
    sample = lambda name, l, b: 0.03 + 0.001 * np.sin(np.radians(b)) * 60  # smooth field, no source
    d, _ = excess("sfd", l, b, 15.0)
    assert np.abs(d).max() < 2e-5, np.abs(d).max()
    print("maps.py self-check passed")
