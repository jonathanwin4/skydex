"""Importance sampling of scan maxima and exact conditional sign-mask tails."""

import numpy as np
from scipy.optimize import brentq
from scipy.special import logsumexp


def summary(z):
    """Independent likelihood-weighted indicator samples, including zeros."""
    z = np.asarray(z, float)
    if z.ndim != 1 or len(z) < 2 or not np.isfinite(z).all() or (z < 0).any():
        raise ValueError("invalid samples")
    p = z.mean()
    v = z.var(ddof=1)
    return dict(
        n=len(z),
        p=p,
        se=np.sqrt(v / len(z)) if v else None,
        positive=int((z > 0).sum()),
        ess=z.sum() ** 2 / (z @ z) if p else 0.0,
        gain=p * (1 - p) / v if v and p < 1 else None,
    )


def scan(
    bank, threshold, n, rng, fraction=0.0, scale=3.0, phases=16, batch=128, veto=None
):
    """Estimate P(max squared two-quadrature projection > threshold AND veto passes).
    Noise iid (1-f)N(0,1)+f N(0,scale²). veto(X,scores) returns keep flags.
    The bank has shape (frequency,2,observation), with unit orthogonal rows.
    """
    a = np.asarray(bank, float)
    if (
        a.ndim != 3
        or a.shape[1] != 2
        or not len(a)
        or not np.isfinite(a).all()
        or not np.allclose(a @ a.transpose(0, 2, 1), np.eye(2), atol=1e-7)
        or not 0 <= fraction < 1
        or not 1 <= scale < np.inf
        or phases < 4
        or batch < 1
        or not 0 < threshold < np.inf
        or n < 2
    ):
        raise ValueError("invalid scan")
    phi = np.arange(phases) * (2 * np.pi / phases)
    dirs = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    u = (dirs @ a).reshape(-1, a.shape[-1])
    log0 = np.log1p(-fraction)
    log1 = np.log(fraction) if fraction else -np.inf

    def cumulant(theta):
        s = 0.5 * theta**2
        k = np.logaddexp(log0 + s, log1 + scale**2 * s)
        return k, np.exp(log1 + scale**2 * s - k)

    # Shared saddlepoint for the median direction. Exact individual normalizers.
    pilot = u[:: max(1, len(u) // 512)]

    def objective(b):
        prob = cumulant(b * pilot)[1]
        return b * np.median((pilot**2 * (1 + (scale**2 - 1) * prob)).sum(1)) - np.sqrt(
            threshold
        )

    beta = brentq(objective, 0, 2 * np.sqrt(threshold))
    k = cumulant(beta * u)[0].sum(1)
    z = np.zeros(n)
    for start in range(0, n, batch):
        m = min(batch, n - start)
        theta = beta * u[rng.integers(len(u), size=m)]
        sd = np.where(rng.random(theta.shape) < cumulant(theta)[1], scale, 1.0)
        x = theta * sd**2 + sd * rng.standard_normal(theta.shape)
        proj = (x @ a.reshape(-1, a.shape[-1]).T).reshape(m, -1, 2)
        scores = np.einsum("ijk,ijk->ij", proj, proj)
        hit = scores.max(1) > threshold
        if veto is not None:
            hit &= np.asarray(veto(x, scores), bool)
        if hit.any():
            # Marginalize over ALL directions, including correlated aliases.
            e = beta * (proj[hit] @ dirs.T).reshape(hit.sum(), -1) - k
            z[start + np.flatnonzero(hit)] = np.exp(
                np.log(len(k)) - logsumexp(e, axis=1)
            )
    return dict(summary(z), beta=beta)


def empirical_max(values, threshold, draws, n, rng):
    """IID bootstrap maximum, using a tilt of the exceedance indicator.
    Exact discrete answer returned for validation. No tail extrapolation.
    """
    x = np.asarray(values, float)
    if (
        x.ndim != 1
        or not len(x)
        or not np.isfinite(x).all()
        or not np.isfinite(threshold)
        or draws < 1
        or int(draws) != draws
        or n < 2
    ):
        raise ValueError("invalid bootstrap")
    p = (x > threshold).mean()
    if p in (0.0, 1.0):
        return dict(exact=float(p), p=float(p), n=0, se=None, gain=None)
    q = max(p, -np.expm1(-np.log(2) / draws))
    count = rng.binomial(draws, q, n)
    weight = np.exp(count * np.log(p / q) + (draws - count) * np.log((1 - p) / (1 - q)))
    return dict(summary(weight * (count > 0)), exact=-np.expm1(draws * np.log1p(-p)))


def sign_masks(x, t):
    """Exact finite sign randomization for (blocks,frequencies,2).
    Fix block zero positive. Returned array indexed [left mask,right mask].
    Assumes independent symmetric blocks and a fixed linear preprocessor.
    """
    x = np.asarray(x, float)
    if (
        x.ndim != 3
        or x.shape[2] != 2
        or not 2 <= len(x) <= 25
        or not x.shape[1]
        or not np.isfinite(x).all()
        or not 0 <= t < np.inf
    ):
        raise ValueError("invalid sign scan")

    def sums(y):
        v = np.zeros((1, *x.shape[1:]))
        for a in y:
            v = np.concatenate((v + a, v - a))
        return v

    mid = (len(x) + 1) // 2
    left = x[0] + sums(x[1:mid])
    right = sums(x[mid:])
    mask = np.zeros((len(left), len(right)), bool)
    slack = 128 * np.finfo(float).eps * max(1.0, t, np.abs(x).sum(axis=0).max())
    for u, v in zip(left.transpose(1, 0, 2), right.transpose(1, 0, 2)):
        norm = np.hypot(*v.T)
        order = np.argsort(norm)
        start = np.searchsorted(norm[order], t - np.hypot(*u.T) - slack)
        for i in np.flatnonzero(start < len(v)):
            j = order[start[i] :]
            mask[i, j] |= np.hypot(*(u[i] + v[j]).T) >= t
    return mask


def sign_tilt(x, t, n, rng, phases=16, batch=256):
    """Conditional importance sampling for arbitrary symmetric block noise.
    The same random sign applies to every quadrature and frequency in a block.
    No unconditional moment generating function of the noise is needed.
    """
    x = np.asarray(x, float)
    if (
        x.ndim != 3
        or x.shape[-1] != 2
        or min(x.shape) < 1
        or not np.isfinite(x).all()
        or not 0 < t < np.inf
        or phases < 4
        or batch < 1
        or n < 2
    ):
        raise ValueError("invalid sign tilt")
    a = np.arange(phases) * 2 * np.pi / phases
    dirs = np.stack([np.cos(a), np.sin(a)])
    u = (x @ dirs).reshape(len(x), -1).T
    # Cap target at 95% of maximum projection for unattainable directions.
    target = np.minimum(t, 0.95 * np.abs(u).sum(1))
    lower = np.zeros(len(u))
    upper = np.full(len(u), 1.0)
    for _ in range(64):
        low = (np.tanh(upper[:, None] * u) * u).sum(1) < target
        if not low.any():
            break
        upper[low] *= 2
    for _ in range(40):
        b = (lower + upper) / 2
        low = (np.tanh(b[:, None] * u) * u).sum(1) < target
        lower[low] = b[low]
        upper[~low] = b[~low]
    theta = b[:, None] * u
    norm = (np.logaddexp(theta, -theta) - np.log(2)).sum(1)
    z = np.zeros(n)
    for i in range(0, n, batch):
        th = theta[rng.integers(len(theta), size=min(batch, n - i))]
        signs = 2.0 * (rng.random(th.shape) < 0.5 * (1 + np.tanh(th))) - 1
        y = signs @ x.reshape(len(x), -1)
        hit = np.hypot(y[:, ::2], y[:, 1::2]).max(1) >= t
        if hit.any():
            z[i + np.flatnonzero(hit)] = np.exp(
                np.log(len(u)) - logsumexp(signs[hit] @ theta.T - norm, axis=1)
            )
    return summary(z)
