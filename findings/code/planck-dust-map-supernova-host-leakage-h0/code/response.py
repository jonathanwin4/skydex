"""K = magnitudes of standardised SN Ia over-brightening per magnitude of overestimated Milky Way E(B-V).

Noise-free SALT2 light curves reddened by the true E(B-V) are refitted with a wrong E(B-V).
"""
import json
import warnings
from pathlib import Path

import numpy as np
import sncosmo
from astropy.table import Table

warnings.filterwarnings("ignore")
ALPHA, BETA = 0.148, 3.09  # Pantheon+ (Brout et al. 2022)
BANDS = {
    "BVRI": ["bessellb", "bessellv", "bessellr", "besselli"],
    "BVR": ["bessellb", "bessellv", "bessellr"],
    "gri": ["sdssg", "sdssr", "sdssi"],
    "UBVRI": ["bessellux", "bessellb", "bessellv", "bessellr", "besselli"],
}


def model():
    return sncosmo.Model("salt2", effects=[sncosmo.F99Dust(3.1)], effect_names=["mw"], effect_frames=["obs"])


def response(bands, z, c, ebv=0.05, step=0.02):
    truth = model()
    truth.set(z=z, t0=0, x1=0, c=c, mwebv=ebv)
    truth.set_source_peakabsmag(-19.3, "bessellb", "ab")
    t = np.tile(np.arange(-8, 36, 3.0), len(bands))
    band = np.repeat(bands, len(t) // len(bands))
    flux = truth.bandflux(band, t, zp=25.0, zpsys="ab")
    peak = {b: flux[band == b].max() for b in bands}
    err = 0.02 * np.array([peak[b] for b in band])
    data = Table(dict(time=t, band=band, flux=flux, fluxerr=err, zp=np.full(len(t), 25.0), zpsys=["ab"] * len(t)))
    mu = []
    for e in (ebv - step, ebv + step):
        fit = model()
        fit.set(z=z, mwebv=e, x0=truth.get("x0"), t0=0, x1=0, c=c)
        _, out = sncosmo.fit_lc(data, fit, ["t0", "x0", "x1", "c"], bounds={"c": (-1, 1), "x1": (-5, 5)},
                                guess_amplitude=False, guess_t0=False)
        mu.append([-2.5 * np.log10(out.get("x0")), out.get("x1"), out.get("c")])
    dmb, dx1, dc = (np.array(mu[1]) - mu[0]) / (2 * step)
    return dict(dmB=dmb, dx1=dx1, dc=dc, K=-(dmb + ALPHA * dx1 - BETA * dc))


rows = [dict(bands=k, z=z, c=c, **response(b, z, c)) for k, b in BANDS.items() for z in (0.005, 0.04) for c in (-0.05, 0.1)]
K = np.array([r["K"] for r in rows])
for r in rows:
    print(f"{r['bands']:6s} z={r['z']:.3f} c={r['c']:+.2f}  dmB={r['dmB']:+.3f} dx1={r['dx1']:+.3f} dc={r['dc']:+.3f}  K={r['K']:+.3f}")
print(f"K mean {K.mean():.3f}  min {K.min():.3f}  max {K.max():.3f}")
out = Path(__file__).resolve().parents[1] / "results/response.json"
out.write_text(json.dumps(dict(alpha=ALPHA, beta=BETA, rows=rows, mean=K.mean(), min=K.min(), max=K.max()), indent=1))
