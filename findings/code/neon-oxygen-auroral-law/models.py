"""The law and every rival. Each function returns Y = 10 x F(4363)/F(3869)."""

import numpy as np
from scipy.optimize import least_squares


def logs(*v):
    return [np.ones_like(v[0]), *map(np.log, v)]


def quadratic(*v):
    v = [np.log(x) for x in v]
    return [np.ones_like(v[0]), *v] + [v[i] * v[j] for i in range(len(v)) for j in range(i, len(v))]


def exp_of(columns, p):
    return np.exp(np.clip(np.column_stack(columns) @ p, -6, 3))


def pilyugin(p, d):
    """Pilyugin et al. (2006): log(4363/Hb) from R23, or from P and 4959+5007; divided by 3869/Hb."""
    r3 = 1.3355 * d.R3
    r23 = d.R2 + r3
    if len(p) == 2:
        q = p[0] + p[1] * np.log10(r23)
    else:
        lp = np.log10(r3 / r23)
        q = p[0] + p[1] * lp + p[2] * np.log10(r3) + p[3] * lp**2
    return 10 / d.Ne * 10 ** np.clip(q, -5, 1)


def ratio_4363_5007(t, ne=100.0):
    """Izotov et al. (2006) eq. 1-2; t = Te/10,000 K."""
    x = 1e-4 * ne * t**-0.5
    c = (8.44 - 1.09 * t + 0.5 * t**2 - 0.08 * t**3) * (1 + 0.0004 * x) / (1 + 0.044 * x)
    return 1.3355 / (c * 10 ** (1.432 / t))


def temperature(ratio):
    t = np.full_like(np.asarray(ratio, float), 1.2)
    for _ in range(40):
        x = 1e-2 * t**-0.5
        c = (8.44 - 1.09 * t + 0.5 * t**2 - 0.08 * t**3) * (1 + 0.0004 * x) / (1 + 0.044 * x)
        t = 1.432 / (np.log10(1.3355 / ratio) - np.log10(c))
    return t


def perez_diaz(p, d):
    """Perez-Diaz et al. (2026) form: Te = p0 / (log O3Ne3 + p1 log O3O2 + p2) + p3."""
    o3 = 1.3355 * d.R3
    q = np.log10(o3 / d.Ne) + p[1] * np.log10(o3 / d.R2) + p[2]
    t = np.where(q > 0.02, p[0] / np.maximum(q, 0.02) + p[3], 6.0)
    return 10 * ratio_4363_5007(np.clip(t, 0.4, 6)) * d.R3 / d.Ne


def perez_diaz_density_rule(p, d):
    """Their published constants with their density rule: 10,000 per cm3 where log O3O2 > 1.2, else 1,000 (eq. 4)."""
    n = np.where(np.log10(1.3355 * d.R3 / d.R2) > 1.2, 4, 3)
    return perez_diaz([0.17, 0.04 * n - 0.36, 0.08 * n - 1.10, 0.339], d)


LAW = "law: ln[R3 (a + 1/R2^2)]"
SQRT = "a sqrt(R3/R2)"
MODELS = {
    LAW: (lambda p, d: np.log(d.R3 * (abs(p[0]) + d.R2**-2.0)), [0.6]),
    SQRT: (lambda p, d: p[0] * np.sqrt(d.R3 / d.R2), [0.9]),
    "constant": (lambda p, d: p[0] + 0 * d.R2, [1.2]),
    "a R3": (lambda p, d: p[0] * d.R3, [0.3]),
    "a / (R2 + b)": (lambda p, d: p[0] / (d.R2 + p[1]), [3.0, 0.4]),
    "power law in R3/R2": (lambda p, d: p[0] * (d.R3 / d.R2) ** p[1], [0.8, 0.5]),
    "power law in R2, R3": (lambda p, d: exp_of(logs(d.R2, d.R3), p), [0, -0.5, 0.5]),
    "power law in R2, R3, Ne": (lambda p, d: exp_of(logs(d.R2, d.R3, d.Ne), p), [0, -0.5, 0.5, 0]),
    "Pilyugin+06 eq. 11, refitted": (pilyugin, [-4.264, 3.087]),
    "Pilyugin+06 eq. 14, refitted": (pilyugin, [-4.151, -3.118, 2.958, -0.680]),
    "Perez-Diaz+26, refitted": (perez_diaz, [0.5, -0.1, -0.5, 0.3]),
    "quadratic in R2, R3": (lambda p, d: exp_of(quadratic(d.R2, d.R3), p), [0.0] * 6),
    "quadratic in R2, R3, Ne": (lambda p, d: exp_of(quadratic(d.R2, d.R3, d.Ne), p), [0.0] * 10),
}
PUBLISHED = {
    "Pilyugin+06 eq. 11, published": (pilyugin, [-4.264, 3.087]),
    "Pilyugin+06 eq. 14, published": (pilyugin, [-4.151, -3.118, 2.958, -0.680]),
    "Perez-Diaz+26, published": (perez_diaz, [0.17, 0.04 * 3 - 0.36, 0.08 * 3 - 1.10, 0.339]),  # 1,000 per cm3
    "Perez-Diaz+26, published, density rule": (perez_diaz_density_rule, None),
}


def fit(name, d, y, s, starts=1):
    f, p0 = MODELS[name]
    rng, best = np.random.default_rng(0), None
    for j in range(starts):
        start = np.array(p0) + (rng.normal(0, 0.5, len(p0)) if j else 0)
        r = least_squares(
            lambda p: np.nan_to_num((f(p, d) - y) / s, nan=50, posinf=50, neginf=-50), start, loss="soft_l1", x_scale="jac", max_nfev=3000
        )
        if best is None or r.cost < best.cost:
            best = r
    try:
        err = np.sqrt(np.diag(np.linalg.inv(best.jac.T @ best.jac)))
    except np.linalg.LinAlgError:
        err = np.full(len(p0), np.nan)
    return best.x, err


class GaussianProcess:
    """Flexible model without a formula, on ln R2, ln R3, ln Ne: how much better could any smooth function do?"""

    def __init__(self, d, y, s):
        from sklearn.gaussian_process import GaussianProcessRegressor
        from sklearn.gaussian_process.kernels import RBF, ConstantKernel

        x = self.x(d)
        self.mean, self.sd, self.y0 = x.mean(0), x.std(0), np.average(y, weights=1 / s**2)
        kernel = ConstantKernel(1.0, (1e-2, 1e2)) * RBF([2.0] * 3, (0.3, 1e2))
        self.gp = GaussianProcessRegressor(kernel, alpha=np.asarray(s) ** 2, n_restarts_optimizer=3, random_state=0)
        self.gp.fit((x - self.mean) / self.sd, y - self.y0)

    @staticmethod
    def x(d):
        return np.log(np.column_stack([d.R2, d.R3, d.Ne]))

    def __call__(self, d):
        return self.y0 + self.gp.predict((self.x(d) - self.mean) / self.sd)
