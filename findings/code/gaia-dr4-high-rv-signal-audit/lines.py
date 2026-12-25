"""Illustrative line-centre checks from the public LAMOST DR11 coadds."""

from pathlib import Path
import requests, io, gzip
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor

BASE = "https://www.lamost.org/dr11/v1.0/spectrum/fits/"
IDS = [
    140807178,
    140907178,
    155902083,
    184401168,
    212509204,
    331001153,
    211114056,
    280513062,
    381914088,
]
REST = {"Ha": 6564.61, "Hb": 4862.68, "Hg": 4341.68}


def measure(obs):
    r = requests.get(BASE + str(obs), timeout=60)
    r.raise_for_status()
    rows = []
    with fits.open(
        io.BytesIO(
            gzip.decompress(r.content)
            if r.content.startswith(bytes.fromhex("1f8b"))
            else r.content
        )
    ) as f:
        hdr = f[0].header
        assert hdr["VACUUM"] and hdr["HELIO"]
        a = f[1].data[0]
        for line, w0 in REST.items():
            vel = 299792.458 * (a["WAVELENGTH"].astype(float) / w0 - 1)
            ok = (abs(vel) < 1550) & (a["IVAR"] > 0) & (a["ANDMASK"] == 0)
            v = vel[ok]
            y = a["FLUX"][ok].astype(float)
            y /= np.median(y)

            def residual(par):
                b, c, d, ctr, width = par
                return (
                    b + c * v / 1000 - d * np.exp(-0.5 * ((v - ctr) / width) ** 2) - y
                )

            # Widely spaced starts, no use of either catalog velocity in the fits.
            fit = min(
                [
                    least_squares(
                        residual,
                        [1, 0, 0.3, x, 135],
                        bounds=([0.5, -0.4, 0, -1100, 40], [1.6, 0.4, 1, 1100, 400]),
                        loss="soft_l1",
                        f_scale=0.035,
                    )
                    for x in (-900, -450, 0, 450, 900)
                ],
                key=lambda r: r.cost,
            )
            b, c, d, ctr, width = fit.x
            rows.append(
                (
                    obs,
                    hdr["MJD"],
                    line,
                    len(y),
                    round(ctr, 1),
                    round(d, 3),
                    round(width, 1),
                )
            )
    return rows


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as t:
        raw = [r for batch in t.map(measure, IDS) for r in batch]
    tab = pd.DataFrame(
        raw,
        columns=["obsid", "mjd", "line", "pixels", "center_kms", "depth", "width_kms"],
    )
    print(tab.to_string(index=False))
    tab.to_csv(Path(__file__).with_name("lines.csv"), index=False)
