from standalone import BASE, proj
import pandas as pd
import numpy as np


def xyz(ra, dec):
    a, b = np.deg2rad(ra), np.deg2rad(dec)
    return np.column_stack([np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)])


def extract(g, stream):
    from scipy.spatial import cKDTree

    x = g[g["sample"] == "high"].reset_index(drop=True)
    d = x.dec_gaia - x.pmdec_gaia.fillna(0) * 2.0 / 3600000
    a = x.ra_gaia - x.pmra_gaia.fillna(0) * 2.0 / 3600000 / np.cos(
        np.deg2rad(x.dec_gaia)
    )
    tree = cKDTree(xyz(a, d))
    shift = cKDTree(xyz(a + 30.0 / 3600 / np.cos(np.deg2rad(d)), d))
    blocks = []
    total = 0
    off = 0
    for z in stream:
        total += len(z)
        z = z[
            (z.snrr >= 15)
            & (z.rv_err > 0)
            & (z.rv_err <= 10)
            & z.rv.between(-2000, 2000)
            & z.ra.notna()
            & z.dec.notna()
        ].copy()
        coord = xyz(z.ra, z.dec)
        dist, idx = tree.query(coord, distance_upper_bound=1.0 / 206265)
        off += np.isfinite(
            shift.query(coord, distance_upper_bound=1.0 / 206265)[0]
        ).sum()
        k = np.isfinite(dist)
        o = z.loc[k, ["obsid", "ra", "dec", "snrr", "rv", "rv_err", "mjd"]].copy()
        o["source_id"] = x.iloc[idx[k]].source_id.values
        o["sep"] = dist[k] * 206265
        blocks.append(o)
    print("all rows", total, "offset hits", off, flush=True)
    return pd.concat(blocks, ignore_index=True)


def verify(g, t):
    t = (
        t.rename(columns={"snrr": "snr"})
        .sort_values(["source_id", "mjd", "snr"], ascending=[True, True, False])
        .drop_duplicates("source_id")
        .merge(g, on="source_id")
    )
    print("n stars", len(t), "n flagged", t.flag_k3.sum())
    for day in [-1, -0.5, 0, 0.5, 1]:
        t["mjd"] = t.mjd.astype(int) + day
        t["predicted"] = proj(t).ravel()
        t["err"] = (t.rv - t.predicted).abs() / t.semi_amplitude_primary
        print(day, (t.err <= 0.25).sum(), (t.flag_k3 & (t.err <= 0.25)).sum())
        t["mjd"] -= day
    t["mjd"] += 0.5
    t["predicted"] = proj(t).ravel()
    t["err"] = (t.rv - t.predicted).abs() / t.semi_amplitude_primary
    print(
        "common stars",
        t.source_id.isin(pd.read_csv(BASE / "external.csv").source_id).sum(),
    )
    grid = np.arange(20000) / 20000
    rates = np.mean(
        np.abs(proj(t, grid) - t.rv.to_numpy()[:, None])
        <= 0.25 * t.semi_amplitude_primary.to_numpy()[:, None],
        axis=1,
    )
    print("random matches expected", rates.sum(), rates[t.flag_k3].sum())
    print(
        t[["source_id", "flag_k3", "period", "snr", "rv", "rv_err", "predicted", "err"]]
        .round(3)
        .to_string(index=False)
    )


if __name__ == "__main__":
    import sys

    g = pd.read_csv(BASE / "orbits.csv")
    t = pd.read_csv(BASE / "lamost11.csv")
    if len(sys.argv) > 1:
        cols = ["obsid", "ra", "dec", "snrr", "rv", "rv_err", "mjd"]
        recomputed = extract(
            g,
            pd.read_csv(
                sys.argv[1],
                chunksize=250000,
                usecols=cols,
                dtype={"snrr": "f4", "rv": "f4", "rv_err": "f4"},
            ),
        )
        assert set(recomputed.obsid) == set(t.obsid)
        x = recomputed.sort_values("obsid")
        y = t.sort_values("obsid")
        np.testing.assert_array_equal(x["source_id"], y["source_id"])
        np.testing.assert_allclose(
            x[["rv", "rv_err", "snrr", "mjd", "ra", "dec", "sep"]],
            y[["rv", "rv_err", "snrr", "mjd", "ra", "dec", "sep"]],
            rtol=1e-6,
            atol=1e-8,
        )
    verify(g, t)
