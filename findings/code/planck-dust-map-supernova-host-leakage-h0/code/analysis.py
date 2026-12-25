"""Host leakage at the ladder supernovae and its effect on H0. Run `rehearse` before the freeze, `unblind` after."""
import json
import sys

import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord

from h0 import h0, ladder
from hosts import HOST
from maps import ROOT, excess, offset, require_frozen, sample, source_removed
from training import dose, ring_start

K = 0.74            # mean of results/response.json
N_NULL, N_DRAW = 1000, 2000


def targets():
    """One row per ladder light curve, with host radius, offset from the host centre and catalogued infrared flux."""
    d, cal, _, _ = ladder()
    h = pd.read_csv(ROOT / "results/host_fluxes.csv").set_index("host")
    hf = pd.read_csv(ROOT / "results/hf_fluxes.csv", dtype={"cid": str}).set_index("cid")
    host = np.array([HOST[c] if k else c for c, k in zip(d.CID, cal)])
    col = lambda c: np.array([(h if k else hf).at[x, c] for x, k in zip(host, cal)], float)
    centre = SkyCoord([h.at[x, "ra"] if k else r for x, k, r in zip(host, cal, d.RA)],
                      [h.at[x, "dec"] if k else r for x, k, r in zip(host, cal, d.DEC)], unit="deg")
    off = centre.separation(SkyCoord(d.RA.values, d.DEC.values, unit="deg")).arcmin
    r25 = np.array([h.at[x, "r25"] if k else 0.5 for x, k in zip(host, cal)])  # Hubble-flow hosts are unresolved
    return d.assign(cal=cal, host=host, r25=r25, off=off, f60=np.nan_to_num(col("f60")), f100=np.nan_to_num(col("f100")))


def forecast(name, t):
    """Leakage expected at each supernova from its host's catalogued flux and the law measured on other galaxies.

    The training samples are split by the SFD removal flag, so the same flag picks the law here.
    """
    law = {k: json.loads((ROOT / f"results/training_{name}_{k}.json").read_text())["A"] for k in ("bright", "faint")}
    amp = np.where(source_removed(t.l.values, t.b.values), law["bright"], law["faint"])
    return amp * dose(name, *(t[c].values for c in ("f60", "f100", "r25", "off")))


def displaced(t, seed):
    """Control positions 2-6 deg away. Supernovae in one host share each displacement."""
    rng = np.random.default_rng(seed)
    codes, _ = pd.factorize(t.host)
    n = codes.max() + 1
    dist = np.sqrt(rng.uniform(120**2, 360**2, (n, N_DRAW)))[codes]
    pa = rng.uniform(0, 360, (n, N_DRAW))[codes]
    l, b = offset(t.l.values[:, None], t.b.values[:, None], dist, pa)
    clean = ~source_removed(l, b)
    for a in np.arange(8) * 45.0:
        clean &= ~source_removed(*offset(l, b, 8.0, a))
    # Same accepted draws for every supernova of a host, so host-level correlations survive.
    clean = pd.DataFrame(clean).groupby(codes).transform("all").values
    order = np.argsort(~clean, axis=1, kind="stable")[:, :N_NULL]
    assert np.take_along_axis(clean, order, 1).all(), "too few clean control positions"
    return np.take_along_axis(l, order, 1), np.take_along_axis(b, order, 1)


def per_host(t, x):
    """Mean over the light curves of each calibrator host."""
    return pd.Series(np.asarray(x)[t.cal]).groupby(t.host[t.cal].values).mean()


def dose_response(d, sd, pred, rng, scatter=0.5, n=10000):
    """Slope of measured on forecast leakage over the hosts, and its permutation p-value (one-sided)."""
    w = 1 / (sd**2 + (scatter * pred.mean()) ** 2)
    slope = lambda x: (w * x * d).sum() / (w * x * x).sum()
    corr = lambda x: (w * (x - np.average(x, weights=w)) * (d - np.average(d, weights=w))).sum() / np.sqrt((w * (x - np.average(x, weights=w)) ** 2).sum())
    c0 = corr(pred)
    p = (1 + sum(corr(rng.permutation(pred)) >= c0 for _ in range(n))) / (1 + n)
    return slope(pred), 1 / np.sqrt((w * pred * pred).sum()), p


def measure(name, t, l0, b0, nl, nb, shift=0.0, width=20.0):
    """Control-subtracted leakage at the targets and at every control draw, plus the local foreground."""
    r1 = ring_start(t.r25.values, t.off.values) + shift
    d, fg = excess(name, l0, b0, r1, width)
    dn = np.concatenate([excess(name, nl[:, j:j + 100], nb[:, j:j + 100], r1[:, None], width)[0] for j in range(0, N_NULL, 100)], axis=1)
    bias = dn.mean(1)
    return d - bias, dn - bias[:, None], fg


def rank_p(x, null, two_sided):
    return float((1 + ((np.abs(null) >= abs(x)) if two_sided else (null >= x)).sum()) / (1 + len(null)))


def summarise(name, t, d, dn, keep=None, k=K):
    """Mean leakage and H0 effect, refitting the ladder if hosts are left out."""
    keep = np.ones(len(t), bool) if keep is None else keep
    drop = tuple(sorted(set(t.CID[~keep])))
    t, d, dn = t[keep], d[keep], dn[keep]
    cal, base = t.cal.values, h0(drop=drop)
    dh = h0(-k * d, drop) - base
    dh_null = np.array([h0(-k * x, drop) - base for x in dn.T])
    hosts = per_host(t, d)
    hosts_null = np.array([per_host(t, x).values for x in dn.T])
    w = 1 / hosts_null.var(0)
    w /= w.sum()
    wmean, wnull = w @ hosts.values, hosts_null @ w
    return dict(n_hosts=len(hosts), dH0=dh, dH0_sd=dh_null.std(), dH0_p=rank_p(dh, dh_null, True),
                wmean=wmean, wmean_sd=wnull.std(), wmean_p=rank_p(wmean, wnull, False),
                mean=hosts.mean(), mean_sd=hosts_null.mean(1).std(), median=hosts.median(),
                hf_mean=d[~cal].mean(), hf_mean_sd=dn[~cal].mean(0).std()), hosts, hosts_null.std(0)


def run(name, t, l0, b0, nl, nb):
    d, dn, fg = measure(name, t, l0, b0, nl, nb)
    main, hosts, sd = summarise(name, t, d, dn)
    pred = forecast(name, t)
    ph = per_host(t, pred)
    slope, slope_err, p_perm = dose_response(hosts.values, sd, ph.values, np.random.default_rng(11))
    main |= dict(slope=slope, slope_err=slope_err, slope_p=p_perm, forecast_dH0=h0(-K * pred) - h0(),
                 forecast_mean=ph.mean(), forecast_hf_mean=pred[~t.cal.values].mean())
    high_b = ~(t.cal & (t.b.abs() <= 25)).values
    var = {"K = 0.57": summarise(name, t, d, dn, k=0.57)[0], "K = 0.94": summarise(name, t, d, dn, k=0.94)[0],
           "no M101": summarise(name, t, d, dn, (t.host != "NGC 5457").values)[0],
           "no NGC 1365": summarise(name, t, d, dn, (t.host != "NGC 1365").values)[0],
           "|b| > 25": summarise(name, t, d, dn, high_b)[0]}
    for label, kw in (("ring +5 arcmin", dict(shift=5.0)), ("ring width 30", dict(width=30.0))):
        x, xn, _ = measure(name, t, l0, b0, nl, nb, **kw)
        var[label] = summarise(name, t, x, xn)[0]
    clean = lambda q: {k: (v if isinstance(v, int) else float(v)) for k, v in q.items()}
    table = pd.DataFrame(dict(leak=hosts, null_sd=sd, forecast=ph))
    return dict(map=name, main=clean(main), variations={k: clean(v) for k, v in var.items()}), d, fg, dn.std(1), pred, table


if __name__ == "__main__":
    mode, name = sys.argv[1], sys.argv[2]
    t = targets()
    if mode == "forecast":
        x = forecast(name, t)
        ph = per_host(t, x)
        print(f"| {name} | {1e3*ph.mean():+.2f} | {1e3*x[~t.cal.values].mean():+.2f} | {h0(-K * x) - h0():+.3f} | {ph.idxmax()} {1e3*ph.max():+.1f} |")
        raise SystemExit
    nl, nb = displaced(t, seed=20261224)
    if mode == "unblind":
        require_frozen()
        l0, b0 = t.l.values, t.b.values
    else:  # rehearsal: one extra displaced position stands in for every supernova
        l, b = displaced(t, seed=7)
        l0, b0 = l[:, 0], b[:, 0]
    s, d, fg, sd, pred, table = run(name, t, l0, b0, nl, nb)
    if mode == "unblind":
        on = sample(name, l0, b0)
        s["matches_MWEBV"] = float((np.abs(on - t.MWEBV) < 0.002).mean())
        (ROOT / f"results/leak_{name}.json").write_text(json.dumps(s, indent=1))
        t[["CID", "IDSURVEY", "cal", "host", "l", "b", "zHD", "r25", "off", "f60", "f100", "MWEBV"]].assign(
            h0_weight=ladder()[2][1], on_position=on, leak=d, foreground=fg, null_sd=sd, forecast=pred).to_csv(ROOT / f"results/leak_{name}.csv", index=False, float_format="%.6g")
        table.to_csv(ROOT / f"results/hosts_{name}.csv", index_label="host", float_format="%.6g")
    m = s["main"]
    print(name, " ".join(f"{k}={v:.4g}" for k, v in m.items()))
    for k, v in s["variations"].items():
        print(f"   {k:16s} dH0={v['dH0']:+.4f} +- {v['dH0_sd']:.4f}  wmean={v['wmean']:+.5f} +- {v['wmean_sd']:.5f}")
