from standalone import *
from scipy.spatial import cKDTree


def choose(x):
    x = x.sort_values("source_id").reset_index(drop=True)
    mf = fmass(x)
    hi = x[mf >= 1].copy()
    lo = x[(mf >= 0.05) & (mf < 0.3)].copy()

    def features(g):
        return np.column_stack(
            (
                np.log(g.period) / np.log(2),
                g.eccentricity / 0.15,
                np.log(g.semi_amplitude_primary / g.semi_amplitude_primary_error)
                / np.log(2),
                np.log(g.semi_major_axis / g.semi_major_axis_error) / np.log(2),
                np.log(g.nplx / g.nplxerr) / np.log(2),
            )
        )

    lo = lo[np.isfinite(features(lo)).all(axis=1)]
    v = features(hi)
    t = cKDTree(features(lo))
    d, j = t.query(v, k=205, p=np.inf)
    used = set()
    pair = {}
    dist = {}
    for i in np.argsort(-d[:, 0]):
        k = next(k for k, idx in enumerate(j[i]) if idx not in used)
        if d[i, k] > 1:
            continue
        used.add(j[i, k])
        pair[i] = j[i, k]
        dist[i] = d[i, k]
    ctrl = lo.iloc[list(pair.values())].copy()
    ctrl["paired_with"] = hi.iloc[list(pair.keys())].source_id.astype(str).values
    ctrl["max_offset"] = [dist[i] for i in pair.keys()]
    hi["sample"] = "high"
    ctrl["sample"] = "control"
    return pd.concat([hi, ctrl], ignore_index=True)


if __name__ == "__main__":
    x = pd.read_csv("joint.csv")
    assert len(x) == 171714 and x.source_id.nunique() == len(x)
    mf = fmass(x)
    low = x[(mf >= 0.05) & (mf < 0.3)]
    print("all controls", len(low), "flagged", sum(ratio(low, 3) < 1))
    z = choose(x)
    populated = pd.read_csv(BASE / "orbits.csv", dtype={"paired_with": str})
    assert set(populated.source_id) == set(z.source_id)
    for name in ["high", "control"]:
        a = populated[populated["sample"] == name].sort_values("source_id")
        b = z[z["sample"] == name].sort_values("source_id")
        assert np.all(a.source_id.values == b.source_id.values)
        for col in x.columns:
            if col not in ("source_id", "solution_type"):
                assert np.allclose(a[col], b[col], equal_nan=True)
        if name == "control":
            assert list(a.paired_with) == list(b.paired_with)
    print("Parent sample and control matches verified.")
