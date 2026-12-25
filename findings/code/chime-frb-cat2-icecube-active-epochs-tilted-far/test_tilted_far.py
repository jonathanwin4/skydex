import numpy as np
import pytest
from scipy.integrate import quad

from tilted_far import empirical_max, scan, sign_masks, sign_tilt, summary


def agree(r, p):
    assert abs(r["p"] - p) < 5 * r["se"]


@pytest.mark.parametrize("p", [1e-4, 1e-6, 1e-9, 1e-12])
def test_analytic_gaussian(p):
    # Coincident templates do not multiply the look-elsewhere factor.
    agree(
        scan(
            np.array([np.eye(2)] * 3), -2 * np.log(p), 16001, np.random.default_rng(1)
        ),
        p,
    )


def test_outliers_and_veto():
    # Polar integration for two independent scale-mixture coordinates.
    t = 40
    q = (
        quad(
            lambda a: np.exp(-t / (2 * (9 * np.cos(a) ** 2 + np.sin(a) ** 2))),
            0,
            np.pi / 2,
        )[0]
        * 2
        / np.pi
    )
    p = 0.97**2 * np.exp(-t / 2) + 2 * 0.97 * 0.03 * q + 0.03**2 * np.exp(-t / 18)
    r = scan(
        np.eye(2)[None],
        t,
        40000,
        np.random.default_rng(11),
        0.03,
        veto=lambda x, y: x[:, 0] > 0,
    )
    agree(r, p / 2)


def test_max():
    r = empirical_max(np.arange(1000), 998, 5, 10000, np.random.default_rng(4))
    agree(r, 1 - 0.999**5)
    assert empirical_max([1], 1, 1, 2, np.random.default_rng(0))["exact"] == 0


@pytest.mark.parametrize("b", [2, 9, 10])
def test_split(b):
    x = np.random.default_rng(3).normal(size=(b, 11, 2))
    k = np.arange(2 ** (b - 1))[:, None]
    mid = (b + 1) // 2
    shifts = np.r_[np.arange(mid - 1) + b - mid, np.arange(b - mid)]
    signs = np.c_[np.ones(len(k)), 1 - 2 * ((k >> shifts) & 1)]
    z = (signs @ x.reshape(b, -1)).reshape(len(k), -1, 2)
    for t in [0, 2 * np.sqrt(b), 100]:
        assert np.array_equal(sign_masks(x, t).ravel(), (np.hypot(*z.T).max(0) >= t))
    assert sign_masks(np.array([[[1, 0]], [[1, 0]]]), 2).tolist() == [[True, False]]


def test_sign_tilt():
    x = np.random.default_rng(7).standard_t(3, (16, 6, 2))
    agree(sign_tilt(x, 18, 30000, np.random.default_rng(22)), sign_masks(x, 18).mean())


def test_invalid():
    with pytest.raises(ValueError):
        scan(np.ones((1, 2, 4)), 2, 10, None)
    with pytest.raises(ValueError):
        sign_masks(np.ones((26, 2, 2)), 2)
    with pytest.raises(ValueError):
        empirical_max([np.nan], 2, 2, 2, None)
    assert summary([0, 0])["se"] is None
