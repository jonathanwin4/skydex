"""The law, the rival formulas and the scoring. Everything predicts D = log10(Halpha/Hbeta).

Columns of the galaxy tables
  c      log10 of the continuum ratio F_lambda(6563)/F_lambda(4861) at rest wavelengths, from imaging
  w_n2   rest-frame equivalent width of [N II] 6584 in Angstrom
  w_ha   rest-frame equivalent width of Halpha in Angstrom (rivals only)
  d, e   measured log10(Halpha/Hbeta) and its error
  mass   log10 stellar mass; n2ha, s2ha: log10 [N II]/Halpha and [S II]/Halpha; sigma: line width in km/s
  lha    log10 observed Halpha luminosity - 40; ba: axis ratio; hu: log10 Halpha/(nu F_nu) at 1539 A + 2 (GALEX)
"""

import numpy as np
from scipy.optimize import least_squares

FLOOR = 0.4564  # log10(2.86), case B at 10,000 K, not fitted
FROZEN = [1.451, -0.143, 0.114, 0.091]  # k, c0 without nitrogen term, nitrogen term, softness of the bend


def law(p, t):
    c0 = p[1] + p[2] * np.exp(-t.w_n2 / 10)
    u = p[0] * (t.c - c0) / 2
    return FLOOR + u + np.sqrt(u**2 + p[3] ** 2)


# N2 metallicity calibration of Curti et al. (2020), [O/H] relative to 8.69, inverted on its rising part
_x = np.linspace(-1.3, 0.2, 3001)
_n = -0.489 + 1.513 * _x - 2.554 * _x**2 - 5.293 * _x**3 - 2.867 * _x**4
_k = np.maximum.accumulate(_n) == _n


def oh(t):
    return np.interp(np.clip(t.n2ha, _n[_k][0], _n[_k][-1]), _n[_k], _x[_k])


def poly(p, x):
    return sum(a * x**i for i, a in enumerate(p))


def lsig(t):
    return np.log10(np.clip(t.sigma, 30, 500) / 100)


def xiao(p, t, v):
    q = np.log10(t.ba)
    return FLOOR + np.exp(p[0] + p[1] * oh(t) + (p[2] + p[4] * oh(t)) * v + (p[3] + p[5] * oh(t)) * q)


def koyama(p, t, v):
    return p[0] + p[1] * v + (p[2] + p[3] * v) * t.hu


def surface_brightness(t):
    """log10 Halpha luminosity per kpc2 inside the 3 arcsec fibre (flat universe, H0 = 70, matter 0.3), + constant."""
    grid = np.linspace(0, 0.5, 2001)
    f = 299792.458 / 70 / np.sqrt(0.3 * (1 + grid) ** 3 + 0.7)
    dist = np.interp(t.z, grid, np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(grid))])  # comoving Mpc
    return t.lha - 2 * np.log10(1.5 * dist / (1 + t.z) * 1000 / 206264.8)


X6 = [-2, 1, 0.2, -0.3, 0, 0]
MODELS = {
    "This law": (law, FROZEN),
    "PySR cubic": (lambda p, t: p[0] + (t.c - p[1] * np.exp(-t.w_n2 / 10)) * (t.c + p[2]) ** 2, [0.689, 0.097, 1.104]),
    "Colour only": (lambda p, t: poly(p, t.c), [0.66, 1, 1, 1]),
    "Stasinska & Sodre 2001 (two equivalent widths)": (lambda p, t: t.c + p[0] + p[1] * np.log10(t.w_ha / 100), [0.68, 0.06]),
    "Garn & Best 2010 (mass)": (lambda p, t: poly(p, t.mass - 10), [0.6, 0.1, 0, 0, 0]),
    "Maheson+ 2024 (mass, metallicity, line width)": (
        lambda p, t: poly(p, t.mass - 10 + 3.67 * oh(t) + 2.96 * lsig(t)),
        [0.6, 0.1, 0, 0],
    ),
    "Maheson+ 2024, weights free": (
        lambda p, t: poly(p[:4], t.mass - 10 + p[4] * oh(t) + p[5] * lsig(t)),
        [0.6, 0.1, 0, 0, 2, 1],
    ),
    "Xiao+ 2012 (Halpha luminosity, metallicity, tilt)": (lambda p, t: xiao(p, t, t.lha - 1), X6),
    "Xiao+ 2012 (Halpha surface brightness, metallicity, tilt)": (lambda p, t: xiao(p, t, surface_brightness(t)), X6),
    "Koyama+ 2015 (Halpha/ultraviolet, Halpha width)": (lambda p, t: koyama(p, t, np.log10(t.w_ha / 100)), [0.7, 0, 0.1, 0]),
    "Koyama+ 2015 (Halpha/ultraviolet, mass)": (lambda p, t: koyama(p, t, t.mass - 10), [0.7, 0, 0.1, 0]),
}


def garn_best(t):
    x = np.clip(t.mass - 10, -1.5, 1.3)
    return FLOOR + (0.91 + 0.77 * x + 0.11 * x**2 - 0.09 * x**3) / 6.53


def maheson(t):
    m = np.clip(t.mass + 3.67 * oh(t) + 2.96 * lsig(t), 7, 13)
    return np.log10(np.clip(-0.027 * m**3 + 0.848 * m**2 - 8.385 * m + 29.856, 2, 12))


def koyama_published(t):
    sfr = t.hu - 2 + np.log10(7.9e-42 / 1.4e-28 * 2.998e18 / 1539)  # star formation rate from Halpha over that from the ultraviolet
    w = np.log10(t.w_ha)
    return FLOOR + ((0.101 * w + 0.872) * sfr - 0.776 * w + 1.688) / 6.53


def song(t):
    m = np.clip(t.mass, 8.2, 11.5)
    return np.log10(0.26 * m**2 - 4.25 * m + 19.75)


PUBLISHED = {  # with the constants printed in the papers
    "Garn & Best 2010, as published": garn_best,
    "Maheson+ 2024, as published": maheson,
    "Koyama+ 2015, as published": koyama_published,
    "Song+ 2026 (mass), as published": song,  # added after the plan was frozen
}


def err(t):
    return np.hypot(t.e, 0.03)  # 0.03 dex of real scatter added to the line errors


def fit(f, p0, t):
    s = err(t)
    return least_squares(lambda p: ((f(p, t) - t.d) / s).values, p0, loss="soft_l1", x_scale="jac", max_nfev=400).x


def rms(r, s):
    return float(np.sqrt(np.average(np.asarray(r) ** 2, weights=1 / np.asarray(s) ** 2)))
