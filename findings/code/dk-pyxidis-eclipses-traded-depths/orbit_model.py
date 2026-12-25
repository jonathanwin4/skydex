"""DK Pyxidis: two round stars on an oval orbit whose long axis turns steadily. Needs numpy.
Prints the depth of both eclipses for any year and compares them with model_depths.csv.   python3 orbit_model.py [year ...]"""
import sys, csv, os, numpy as np
# fitted to the 71 TESS eclipses of 2019 to 2026 and to nothing else
TP, PERIOD, ECC, W0, WDOT, COSI, RSUM, J, U = 2458524.629033, 6.178423429, .3248329, 3.2598035, .01263961207, .2644854, .2999077, .9692015, .25
#    passage, days, eccentricity, direction of the axis on JD 2459800 and its turn per year (radians), cosine of the tilt,
#    both radii together / mean distance (two equal stars), brightness ratio per area, limb darkening (assumed)
x, w = np.polynomial.legendre.leggauss(40); R, W = .5 * (x + 1), .5 * w

def hidden(z, r):
    """share of a star's light covered by an equally large disc whose middle lies z away; r = radius"""
    z = np.asarray(z, float) / r; out = np.zeros(len(z)); k = z < 2
    lo, hi = np.maximum(0, z[k] - 1)[:, None], 1.; q = lo + (hi - lo) * R; zz = np.maximum(z[k], 1e-9)[:, None]
    phi = np.arccos(np.clip((q * q + zz * zz - 1) / (2 * q * zz), -1, 1)); I = 1 - U * (1 - np.sqrt(1 - q * q))
    out[k] = (2 * q * phi * I * (hi - lo) * W).sum(1) / (np.pi * (1 - U / 3)); return out

def dimming(t):
    yr = (t - 2459800.) / 365.25; turn = W0 + WDOT * yr; n = 2 * np.pi / PERIOD - WDOT / 365.25
    M = np.mod(n * (t - TP) + np.pi, 2 * np.pi) - np.pi; E = M + ECC * np.sin(M)
    for _ in range(12): E -= (E - ECC * np.sin(E) - M) / (1 - ECC * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + ECC) * np.sin(E / 2), np.sqrt(1 - ECC) * np.cos(E / 2)); s = np.sin(nu + turn)
    d = (1 - ECC * np.cos(E)) * np.sqrt(np.maximum(1 - (1 - COSI ** 2) * s * s, 0)); h = hidden(d, RSUM / 2)
    return np.where(s < 0, -2.5 * np.log10(1 - h * J / (1 + J)), 0), np.where(s > 0, -2.5 * np.log10(1 - h / (1 + J)), 0)

def depths(year):
    t0 = 2451545 + (year - 2000) * 365.25; a, b = dimming(np.arange(t0, t0 + PERIOD, 1 / 288.)); return a.max(), b.max()

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for y in map(float, sys.argv[1:]): print(y, 'first %.4f  second %.4f' % depths(y))
    else:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model_depths.csv')
        for r in csv.DictReader(open(p)):
            a, b = depths(float(r['year'])); print(r['year'], 'first %.4f (table %s)  second %.4f (table %s)' % (a, r['first_mag'], b, r['second_mag'])); assert abs(a - float(r['first_mag'])) < 8e-4 and abs(b - float(r['second_mag'])) < 8e-4
        print('table reproduced')
