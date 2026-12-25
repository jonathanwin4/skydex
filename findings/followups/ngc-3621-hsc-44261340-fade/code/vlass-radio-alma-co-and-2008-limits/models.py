"""Fluxes of an unresolved dust shell and 3 GHz fading laws of supernovae. Needs numpy only."""

import numpy as np

H, C, K, LSUN, PC = 6.62607015e-34, 299792458.0, 1.380649e-23, 3.828e26, 3.0856775814913673e16


def shell(wave_um, temp, beta, lsun, mpc=6.64):
    """Flux density in uJy of a shell that radiates lsun as nu**beta times a Planck function."""
    grid = np.geomspace(1e10, 3e15, 20000)

    def planck(nu):
        return nu ** (3.0 + beta) / np.expm1(np.minimum(H * nu / (K * temp), 700))

    y = planck(grid) * grid
    total = np.sum((y[1:] + y[:-1]) / 2 * np.diff(np.log(grid)))
    nu = C / (np.asarray(wave_um) * 1e-6)
    return lsun * LSUN * planck(nu) / total / (4 * np.pi * (mpc * 1e6 * PC) ** 2) * 1e32


def temperature(flux77, beta, lsun):
    """Temperature that gives the requested 7.7 micron flux, by bisection below the 7.7 micron maximum."""
    lo, hi = 60.0, 260.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if shell(7.7, mid, beta, lsun) < flux77 else (lo, mid)
    return (lo + hi) / 2


def luminosity(ujy, mpc):
    """Spectral luminosity in erg/s/Hz."""
    return 4 * np.pi * (mpc * 1e8 * PC) ** 2 * ujy * 1e-29


NAMES = ["1978K-like (IIn)", "1979C-like (II-L)", "1993J-like (IIb)", "Faint II-P"]


def supernovae(years):
    """Optically thin 3 GHz luminosities in erg/s/Hz, extrapolated from published fits."""
    d = np.asarray(years, float) * 365.25
    out = [k * 0.6 ** a * d ** b * luminosity(1000, mpc) for k, a, b, mpc in
           ((4e8, -0.77, -1.55, 4.0), (1.7e3, -0.75, -0.8, 15.9), (4.9e3, -0.82, -0.73, 3.63))]
    out[2] = out[2] * np.exp(-np.maximum(0, d - 3100) / 1100)
    return np.array(out + [2.45e25 * 0.6 ** -0.7 * (d / 50) ** -1])
