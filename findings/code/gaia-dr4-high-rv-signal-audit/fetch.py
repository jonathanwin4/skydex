"""Rebuild the comparison tables using public archives. Run from fresh scratch space.
Requirements: requests, numpy, pandas, scipy. This reads all 7,774,147 LAMOST stellar rows.
"""

from pathlib import Path
import requests, time, gzip
import pandas as pd, numpy as np
from scipy.spatial import cKDTree
import json

url = "https://gea.esac.esa.int/tap-server/tap/async"


def job(k, q="", polls=40):
    if Path(k + ".csv").exists():
        return
    u = Path(k + ".url")
    if not u.exists():
        if not q:
            raise TypeError(k)
        r = requests.post(
            url,
            data=dict(
                REQUEST="doQuery",
                LANG="ADQL",
                FORMAT="csv",
                MAXREC=2000000,
                QUERY=q,
                PHASE="RUN",
            ),
            timeout=90,
            allow_redirects=False,
        )
        print(k, r.status_code, r.text[:240], flush=True)
        if not r.headers.get("location"):
            return
        u.write_text(r.headers["location"])
    j = u.read_text().strip()
    for i in range(polls):
        try:
            s = requests.get(j + "/phase", timeout=30).text.strip()
            print(k, i, s[:70], flush=True)
            if "COMPLETED" in s:
                r = requests.get(j + "/results/result", timeout=120)
                if r.ok and not r.content.startswith(b"<"):
                    Path(k + ".csv").write_bytes(r.content)
                    print(k, len(r.content), r.content[:120])
                    return
            if "ERROR" in s or "ABORTED" in s:
                raise SystemExit(
                    f"TAP failure {k}. Resubmit this job later or split query by source_id."
                )
        except Exception as e:
            print(str(e))
        time.sleep(8)


def viz(k, cat, cols, cond, maxrows=20000):
    par = {"-source": cat, "-out": cols, "-out.max": maxrows, **cond}
    r = requests.get(
        "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params=par, timeout=120
    )
    r.raise_for_status()
    Path(k + ".tsv").write_bytes(r.content)


URL = "https://www.lamost.org/dr11/v1.0/catdl?name=dr11_v1.0_LRS_stellar.csv.gz"
cols = {
    "obsid": "i8",
    "gaia_source_id": "i8",
    "mjd": "i4",
    "ra": "f8",
    "dec": "f8",
    "snrr": "f4",
    "rv": "f4",
    "rv_err": "f4",
    "gaia_g_mean_mag": "f4",
    "teff": "f4",
    "logg": "f4",
}


def getlamost():
    p = Path("lamost.bin")
    n = 0
    with requests.get(URL, stream=True, timeout=150) as r, p.open("wb") as f:
        r.raise_for_status()
        print("download", r.headers.get("Content-Length"))
        for a in pd.read_csv(
            gzip.GzipFile(fileobj=r.raw),
            chunksize=100000,
            usecols=list(cols),
            dtype={**cols, "gaia_source_id": "str"},
            na_filter=False,
        ):
            a["gaia_source_id"] = pd.to_numeric(
                a.gaia_source_id.where(
                    a.gaia_source_id.str.fullmatch(r"\d{1,19}"), "0"
                ),
                errors="raise",
            ).astype("i8")
            rec = a[list(cols)].to_records(index=False, column_dtypes=cols)
            rec.tofile(f)
            n += len(a)
            print(n, rec.dtype.itemsize)
    assert n == 7774147


def load():
    return np.memmap("lamost.bin", mode="r", dtype=np.dtype(list(cols.items())))


def proj(ra, de):
    l, b = np.deg2rad(ra), np.deg2rad(de)
    return np.array([np.cos(l) * np.cos(b), np.sin(l) * np.cos(b), np.sin(b)]).T


def cat(n):
    if n == "galah":
        fn = "ga.tsv"
        mx = [
            "GALAH",
            "GaiaEDR3",
            "RA_ICRS",
            "DE_ICRS",
            "RVgalah",
            "e_RVgalah",
            "Flagsp",
            "redflag",
        ]
    else:
        fn = "apogee.tsv"
        mx = [
            "APOGEE",
            "GaiaEDR3",
            "RAJ2000",
            "DEJ2000",
            "HRV",
            "e_HRV",
            "s_HRV",
            "Nvis",
            "FlRV",
            "SNR",
            "Gmag",
        ]
    a = (
        pd.read_csv(fn, sep="\t", comment="#", dtype="str", na_filter=False, usecols=mx)
        .iloc[2:]
        .reset_index(drop=True)
    )
    for c in a.columns[2:]:
        if c not in mx[:2]:
            a[c] = pd.to_numeric(a[c], errors="coerce")
    a[mx[2]] = pd.to_numeric(a[mx[2]], errors="coerce")
    a["GaiaEDR3"] = pd.to_numeric(a.GaiaEDR3.str.strip().replace("", "0"))
    a = a.rename(columns=dict(zip(mx, ["ob", "dr3", "x", "y", "v", "e"])))
    return a[
        (a.e > 0)
        & (a.e < 10)
        & a.x.notna()
        & a.y.notna()
        & a.v.notna()
        & ((a.SNR > 20) & (a.FlRV == 0) if n == "apo" else a.redflag == 0)
    ]


small = "source_id,ra,dec,pmra,pmdec,parallax,parallax_error,ruwe,phot_g_mean_mag,bp_rp,radial_velocity,radial_velocity_error,rv_nb_transits,rv_expected_sig_to_noise,rv_renormalised_gof,rv_invalid_reason,rv_single_outlier_probability,blended,unreliable_astrometry,tentative_parallax_bias"
BATCHES = ["p0", "p1", "p3", "p6s48", "p6s49"]


def merge():
    g = pd.concat(
        [pd.read_csv(i + ".csv") for i in BATCHES], ignore_index=True
    ).sort_values("source_id")
    assert (
        len(g) == g.source_id.nunique() == 92619 and g.radial_velocity.abs().min() > 400
    )
    print("Gaia:", len(g))
    counts = {"gaia": len(g)}
    out = []
    for n in ["apo", "galah", "lamost"]:
        r = 2 if n == "apo" else 1
        dt = {"apo": -17.5, "galah": -2, "lamost": 0}[n]
        dec = g.dec + g.pmdec.fillna(0) * dt / 3.6e6
        ra = g.ra + g.pmra.fillna(0) * dt / np.cos(np.deg2rad(g.dec)) / 3.6e6
        t = cKDTree(proj(ra, dec))

        def parts():
            if n != "lamost":
                yield cat(n), 0
                return
            m = load()
            assert len(m) == 7774147
            for i in range(0, 7774147, 200000):
                a = pd.DataFrame(m[i : i + 200000])
                a = a.loc[
                    (a.rv_err > 0)
                    & (a.rv_err < 10)
                    & (a.snrr > 20)
                    & (a.rv.abs() < 3000)
                ]
                yield (
                    a.rename(
                        columns={
                            "obsid": "ob",
                            "gaia_source_id": "dr3",
                            "ra": "x",
                            "dec": "y",
                            "rv": "v",
                            "rv_err": "e",
                            "snrr": "SNR",
                            "gaia_g_mean_mag": "Gmag",
                        }
                    ),
                    int(i >= 2000000) + int(i >= 4000000),
                )

        for a, hold in parts():
            key = n + str(hold)
            counts[key] = counts.get(key, 0) + len(a)
            for shift in [0, 30]:
                d, i = t.query(
                    proj(a.x, a.y + shift / 3600),
                    distance_upper_bound=np.deg2rad(r / 3600),
                )
                ok = d < 1
                b = pd.concat(
                    [
                        a[ok].reset_index(drop=True),
                        g.iloc[i[ok]].reset_index(drop=True),
                    ],
                    axis=1,
                )
                b["sep"] = d[ok] * 206264.806
                b["shift"] = shift
                b["survey"] = n
                b["hold"] = hold
                b["same_ID"] = b.source_id == b.dr3
                b["ob"] = b.ob.astype(str).str.strip()
                out.append(b)
    print(counts, flush=True)
    o = pd.concat(out, ignore_index=True).rename(
        columns=dict(
            rv_expected_sig_to_noise="sn",
            rv_single_outlier_probability="score",
            radial_velocity="rv",
            radial_velocity_error="erv",
            phot_g_mean_mag="g",
            rv_nb_transits="nrv",
            tentative_parallax_bias="bias",
            parallax_error="ep",
            unreliable_astrometry="bad",
        )
    )
    for k, g in o.groupby("hold"):
        keep = "source_id survey ob hold shift sep same_ID v e Gmag SNR Nvis s_HRV mjd ra dec parallax ep pmra pmdec bias g sn score rv erv nrv bad ruwe blended".split()
        g[keep].to_csv(OUT / f"comparisons_{k}.csv", index=False, float_format="%.9g")
    (OUT / "counts.json").write_text(json.dumps(counts, indent=2) + "\n")


if __name__ == "__main__":
    OUT = Path.cwd()
    for i in BATCHES:
        index = int(i[1]) if "s" not in i else int(i[3:])
        width = 12 * 2**59 // (8 if "s" not in i else 64)
        q = f"SELECT {small} FROM gaiadr4.gaia_source WHERE source_id>={index * width} AND source_id<{(index + 1) * width} AND abs(radial_velocity)>400"
        job(i, q)
        assert Path(i + ".csv").exists(), (
            f"TAP incomplete for {i}, resume from the same scratch directory"
        )
    if not Path("ga.tsv").exists():
        viz(
            "ga",
            "J/MNRAS/506/150/stars",
            "GALAH,GaiaEDR3,RA_ICRS,DE_ICRS,RVgalah,e_RVgalah,Flagsp,redflag,Teff,logg",
            {},
            1000000,
        )
    if not Path("apogee.tsv").exists():
        viz(
            "apogee",
            "III/286/catalog",
            "APOGEE,RAJ2000,DEJ2000,HRV,s_HRV,e_HRV,TeffRV,loggRV,FlRV,GaiaEDR3,Gmag,SNR,Nvis,SFlag,AFlag,Field",
            {},
            1000000,
        )
    if not Path("lamost.bin").exists():
        getlamost()
    merge()
