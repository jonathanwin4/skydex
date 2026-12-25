"""Added after the freeze: is the Planck excess Milky Way dust? HI at |v| < 90 km/s (HI4PI, Lenz et al. 2017) cannot see the hosts.

Every map is smoothed to the 16.1 arcmin HI beam by averaging over a Gaussian, then the same on-minus-ring excess is compared.
"""
import json

import numpy as np
import pandas as pd

import maps
from maps import ROOT, excess, offset, sample
from training import FWHM, ring_start

maps.HEALPIX["hi"] = ("lenz/mom0_-90_90_1024.hpx.fits", 0, 1 / 8.8e21)  # E(B-V) = N_HI / 8.8e21


def smooth(name, l, b):
    """Map value at the HI resolution."""
    if name == "hi":
        return sample(name, l, b)
    sigma = np.sqrt(16.1**2 - FWHM[name] ** 2) / 2.3548
    r = sigma * np.sqrt(-2 * np.log(1 - (np.arange(12) + 0.5) / 12))  # equal-weight radii of a Gaussian
    ll, bb = offset(l[:, None, None], b[:, None, None], *np.meshgrid(r, np.arange(12) * 30.0, indexing="ij"))
    return sample(name, ll, bb).mean((1, 2))


t = pd.read_csv(ROOT / "results/leak_p13tau.csv")
t = t[t.cal].drop_duplicates("host").reset_index(drop=True)
l, b, r1 = t.l.values, t.b.values, ring_start(t.r25.values, t.off.values) + 10  # clear of the wider beam
out = pd.DataFrame({"host": t.host, **{m: 1e3 * (smooth(m, l, b) - excess(m, l, b, r1)[1]) for m in ("hi", "sfd", "p13tau", "p13xgal", "gnilc")}})
high = np.abs(b) > 30
rng = np.random.default_rng(1)
res = {}
for m in out.columns[1:]:
    x = out[m][high].values
    res[m] = dict(mean=x.mean(), err=np.std([rng.choice(x, len(x)).mean() for _ in range(4000)]), median=np.median(x))
m101 = out[out.host == "NGC 5457"].iloc[0, 1:].to_dict()
summary = dict(n_hosts=int(high.sum()), unit="mmag at 16.1 arcmin resolution, |b| > 30", maps=res, M101=m101)
(ROOT / "results/hi_check.json").write_text(json.dumps(summary, indent=1, default=float))
print(json.dumps(summary, default=lambda v: round(float(v), 2)))
print(out[high].set_index("host").loc[["NGC 5457", "NGC 1365", "NGC 1448", "NGC 4536", "NGC 1559"]].round(1).to_string())
