"""Eclipse model used for every survey: two spheres, limb darkening, one tilt per group of data. Standard library only.

Shared numbers (star sizes, period, eclipse time) come from one fit to all surveys; the tilt is free in every season."""
import math

PERIOD = 3.172496          # days
T0 = 53845.3124            # middle of an eclipse, BJD_TDB - 2400000.5
DRIFT = 0.00485            # days per (10 years) squared, eclipse times around MJD 56000
R1, RATIO = 0.08049, 0.68031   # radius of the brighter star / orbit size; ratio of the two radii
T1, T2 = 5090.0, 3730.0    # temperatures (K)
ECOSW, ESINW = 0.06298, 0.09346
WAVE = dict(clear=0.61, V=0.55, g=0.475, r=0.63, i=0.77, z=0.87, y=0.96, G=0.62, BP=0.51, RP=0.78, TESS=0.80)
DARK = dict(clear=(.50, .20), V=(.55, .19), g=(.66, .12), r=(.45, .23), i=(.35, .25), z=(.30, .25), y=(.27, .25),
            G=(.48, .20), BP=(.58, .18), RP=(.36, .24), TESS=(.36, .24))   # limb darkening, rounded, ~5000 K dwarf


def _legendre(n):
    out = []
    for k in range(n):
        x = math.cos(math.pi * (k + 0.75) / (n + 0.5))
        for _ in range(60):
            a, b = 1.0, x
            for j in range(2, n + 1):
                a, b = b, ((2 * j - 1) * x * b - (j - 1) * a) / j
            dp = n * (x * b - a) / (x * x - 1)
            x -= b / dp
        out.append((x, 2 / ((1 - x * x) * dp * dp)))
    return out


NODES = _legendre(24)


def blocked(d, big, small, u):
    """Share of the light of a disc of radius `big` hidden by a dark disc of radius `small` at centre distance d."""
    d = max(abs(d), 1e-9)
    if d >= big + small:
        return 0.0
    full = min(max(small - d, 0.0), big)
    lo, hi = max(d - small, full, 0.0), min(d + small, big)
    dim = lambda s: 1 - u[0] * (1 - math.sqrt(max(1 - (s / big) ** 2, 0))) - u[1] * (1 - math.sqrt(max(1 - (s / big) ** 2, 0))) ** 2
    v = 0.0
    for x, w in NODES:
        s = (hi + lo) / 2 + (hi - lo) / 2 * x
        c = min(max((d * d + s * s - small * small) / (2 * d * s), -1), 1)
        v += 2 * math.acos(c) * s * dim(s) * w * (hi - lo) / 2
        if full > 0:
            s = full / 2 * (1 + x)
            v += 2 * math.pi * s * dim(s) * w * full / 2
    return v / (math.pi * big * big * (1 - u[0] / 3 - u[1] / 6))


def brightness(hours, band, cosi):
    """Relative brightness `hours` after the middle of the main eclipse, for a tilt with cosine `cosi`."""
    e2 = ECOSW ** 2 + ESINW ** 2
    rho, rate = (1 - e2) / (1 + ESINW), (1 + ESINW) ** 2 / (1 - e2) ** 1.5
    th = 2 * math.pi * hours / 24 / PERIOD * rate
    planck = lambda t: 1 / (math.exp(14387.8 / (WAVE[band] * t)) - 1)
    second = planck(T2) / planck(T1) * RATIO ** 2
    return 1 - blocked(rho * math.hypot(math.sin(th), cosi * math.cos(th)), R1, RATIO * R1, DARK[band]) / (1 + second)


def loss(cosi, band="r"):
    """Percent of the light lost at the middle of the main eclipse."""
    return 100 * (1 - brightness(0.0, band, cosi))


def mid_eclipse(t):
    return T0 + DRIFT * ((t - 56000) / 3652.5) ** 2


def hours_from_mid(t):
    return (((t - mid_eclipse(t)) / PERIOD + 0.25) % 1 - 0.25) * PERIOD * 24


GRID = [k * 0.001 for k in range(201)]            # trial tilts, cos i = 0 to 0.2
LOSS = [loss(c) for c in GRID]


def fit_depth(points):
    """points: (hours, band, brightness, error). Returns (median, low 95%, high 95%) light loss in percent and
    the chi-square-like cost of the old depth (cos i = 0.012) against the best depth."""
    like, cache = [], {}
    for c in GRID:
        s = 0.0
        for h, b, y, e in points:
            key = (h, b, c)
            if key not in cache:
                cache[key] = brightness(h, b, c)
            r = (y - cache[key]) / e
            s += math.log(0.985 * math.exp(-0.5 * r * r) + 0.015 / 6 * math.exp(-0.5 * (r / 6) ** 2) + 1e-300)
        like.append(s)
    top = max(like)
    w = [math.exp(x - top) for x in like]
    tot, run, cum = sum(w), 0.0, []
    for x in w:
        cum.append((run + x / 2) / tot)        # each grid value stands for the step around it
        run += x

    def quantile(p):
        k = next((i for i, v in enumerate(cum) if v >= p), len(cum) - 1)
        if k == 0:
            return LOSS[0]
        f = (p - cum[k - 1]) / (cum[k] - cum[k - 1])
        return LOSS[k - 1] + f * (LOSS[k] - LOSS[k - 1])
    return quantile(0.5), quantile(0.975), quantile(0.025), 2 * (top - like[12])
