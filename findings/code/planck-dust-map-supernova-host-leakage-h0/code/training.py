"""Leakage law measured on galaxies that host no ladder supernova.

leakage = A x 1e-9 F60 (F100/F60)^(1+g) x profile(offset). `shape` fits the disc size and g, `<map> <bright|faint>` fits A.
"""
import json
import sys

import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord

from hosts import DATA, nearest, pantheon, rbgs, rc3
from maps import ROOT, excess, offset, source_removed

FWHM = {"sfd": 6.1, "csfd": 6.1, "p13xgal": 5.0, "p13tau": 5.0, "gnilc": 5.0}  # arcmin
SCALE = 0.14                # infrared scale length over R25, from `shape`
COLOUR = {"p13tau": 2.0}    # g: colder dust gives more tau per F100. SFD-type maps show no trend
OFFSETS = np.array([0.0, 2.0, 4.0, 6.0, 8.0])  # arcmin from the galaxy centre
UNREMOVED = {"NGC 0224", "LMC", "SMC"}  # left in SFD by construction


def ring_start(r25, off):
    return np.maximum(15.0, 1.25 * r25 + off + 9.0)


def profile(s, r25, f, fwhm):
    """Beam-convolved surface brightness per unit flux (sr^-1) at s arcmin. Gaussian approximation."""
    var = (fwhm / 2.3548) ** 2 + 3 * (f * r25) ** 2  # exponential disc of scale length f*R25
    return np.exp(-(s**2) / (2 * var)) / (2 * np.pi * var) * (60 * 180 / np.pi) ** 2


def dose(name, f60, f100, r25, off):
    """Leakage expected for A = 1. Zero without an IRAS source. F100/F60 above 4 is mostly cirrus or an upper limit."""
    colour = np.minimum(np.divide(f100, f60, out=np.zeros(np.shape(f100)), where=np.asarray(f60) > 0), 4)
    return 1e-9 * f60 * colour ** (1 + COLOUR.get(name, 0)) * profile(off, r25, SCALE, FWHM[name])


def galaxies():
    g, r, p = rbgs(), rc3(), pantheon()
    i, _ = nearest(g, r, 2.0)
    g = g[i >= 0].assign(r25=r.r25.values[i[i >= 0]]).dropna(subset=["r25"])
    c = SkyCoord(g.ra.values, g.dec.values, unit="deg")
    sn = p[(p.IS_CALIBRATOR == 1) | (p.USED_IN_SH0ES_HF == 1)]
    _, sep, _ = c.match_to_catalog_sky(SkyCoord(sn.RA.values, sn.DEC.values, unit="deg"))
    g = g.assign(l=c.galactic.l.deg, b=c.galactic.b.deg, sn_sep=sep.deg)
    return g[(np.abs(g.b) > 20) & (g.sn_sep > 1) & ~g.Name.isin(UNREMOVED) & (g.r25 < 20)].reset_index(drop=True)


def faint_galaxies():
    """RC3 galaxies with 0.3 < F60 < 0.6 Jy, below the SFD removal threshold, and not flagged as removed."""
    g, r, p = pd.read_csv(DATA / "iras/fsc_faint.csv"), rc3(), pantheon()
    g = g.rename(columns={"fnu_60": "f60", "fnu_100": "f100"})
    i, _ = nearest(g, r, 1.0)
    g = g[i >= 0].assign(r25=r.r25.values[i[i >= 0]]).dropna(subset=["r25"])
    c = SkyCoord(g.ra.values, g.dec.values, unit="deg")
    sn = p[(p.IS_CALIBRATOR == 1) | (p.USED_IN_SH0ES_HF == 1)]
    _, sep, _ = c.match_to_catalog_sky(SkyCoord(sn.RA.values, sn.DEC.values, unit="deg"))
    g = g.assign(l=c.galactic.l.deg, b=c.galactic.b.deg)[sep.deg > 1]
    return g[~source_removed(g.l.values, g.b.values)].reset_index(drop=True)


def measure(name, g):
    s, pa = np.meshgrid(OFFSETS, np.arange(8) * 45.0, indexing="ij")
    ll, bb = offset(g.l.values[:, None, None], g.b.values[:, None, None], s, pa)
    d, fg = excess(name, ll, bb, ring_start(g.r25.values[:, None, None], s))
    return d.mean(-1), np.median(fg, axis=(1, 2))


def load(name, kind):
    g = galaxies() if kind == "bright" else faint_galaxies()
    d, fg = measure(name, g)
    keep = (fg < 0.15) & (g.f60 > 0) & (g.f100 > 0)
    return g[keep].reset_index(drop=True), d[keep]


def shape():
    """Disc size with one free amplitude per galaxy, then the colour exponent from those amplitudes."""
    g, d = load("p13tau", "bright")
    big = d[:, 0] > 0.02
    g, d = g[big], d[big]
    grid = np.arange(0, 0.42, 0.01)
    amp = lambda x: (d * x).sum(1, keepdims=True) / (x * x).sum(1, keepdims=True)
    prof = [profile(OFFSETS, g.r25.values[:, None], f, FWHM["p13tau"]) for f in grid]
    miss = np.array([np.abs(d - amp(x) * x).sum(1) for x in prof])
    rng = np.random.default_rng(1)
    boot = [grid[miss[:, rng.integers(0, len(g), len(g))].sum(1).argmin()] for _ in range(500)]
    best = miss.sum(1).argmin()
    colour, a = np.log10(g.f100 / g.f60).values, np.log10(amp(prof[best])[:, 0] / g.f100.values)
    slopes = [np.polyfit(colour[j], a[j], 1)[0] for j in rng.integers(0, len(g), (500, len(g)))]
    return dict(n=len(g), scale=grid[best], scale_err=np.std(boot), misfit=miss[best].sum() / np.abs(d).sum(),
                colour_slope=np.polyfit(colour, a, 1)[0], colour_slope_err=np.std(slopes))


if __name__ == "__main__":
    if sys.argv[1] == "shape":
        out, target = shape(), "shape"
    else:
        name, kind = sys.argv[1:]
        g, d = load(name, kind)
        x = dose(name, *(g[c].values[:, None] for c in ("f60", "f100", "r25")), OFFSETS)
        amp = lambda j: d[j, :3].sum() / x[j, :3].sum()
        A = amp(np.arange(len(g)))
        colour = pd.qcut(g.f100 / g.f60, 3, labels=False).values
        boot = np.random.default_rng(3).integers(0, len(g), (500, len(g)))
        out = dict(map=name, sample=kind, n=len(g), A=A, A_err=np.std([amp(j) for j in boot]),
                   A_by_colour_tercile=[amp(np.where(colour == k)[0]) for k in range(3)],
                   offsets_arcmin=OFFSETS.tolist(), mean_excess=d.mean(0).tolist(), mean_model=(A * x).mean(0).tolist(),
                   sfd_removed=source_removed(g.l.values, g.b.values).mean())
        target = f"training_{name}_{kind}"
    text = json.dumps(out, indent=1, default=float)
    (ROOT / f"results/{target}.json").write_text(text)
    print(json.dumps(out, default=lambda v: round(float(v), 4)))
