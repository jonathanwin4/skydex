"""Stream DESI DR1 FastSpecFit v4.0 main-bright; keep rows with S/N(Hb)>15, 5007>Hb, 0.01<z<0.49. Nothing about 4363 is used or printed.
Usage: python3 get_desi.py OUT_DIR HP [HP ...], HP = 0 to 11 (28 GB are read, 60 MB are kept)."""

import sys, io, time, numpy as np, pandas as pd, requests, warnings
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor

warnings.filterwarnings("ignore")
B = "https://data.desi.lbl.gov/public/dr1/vac/dr1/fastspecfit/iron/v4.0/catalogs/fastspec-iron-main-bright-nside1-hp%02d.fits"
S = requests.Session()
OUT = sys.argv[1]


def rng(u, a, b):
    for k in range(8):
        try:
            r = S.get(u, headers={"Range": f"bytes={a}-{b-1}"}, timeout=90)
            if r.status_code == 206 and len(r.content) == b - a:
                return r.content
        except Exception as e:
            pass
        time.sleep(2 * (k + 1))
    raise RuntimeError((u, a, b))


def head(u, off):
    raw = b""
    while True:
        raw += rng(u, off + len(raw), off + len(raw) + 28800)
        t = [raw[i : i + 80] for i in range(0, len(raw), 80)]
        e = [i for i, x in enumerate(t) if x.rstrip() == b"END"]
        if e:
            n = ((e[0] * 80 + 80 + 2879) // 2880) * 2880
            return fits.Header.fromstring(raw[:n].decode("latin1")), off + n


def dt(h):
    c = fits.BinTableHDU.from_columns(
        fits.ColDefs([fits.Column(name=h[f"TTYPE{i}"], format=h[f"TFORM{i}"]) for i in range(1, h["TFIELDS"] + 1)]), nrows=0
    ).columns
    d = c.dtype.newbyteorder(">")
    assert d.itemsize == h["NAXIS1"], (d.itemsize, h["NAXIS1"])
    return d


L = [
    "OII_3726",
    "OII_3729",
    "NEIII_3869",
    "HGAMMA",
    "OIII_4363",
    "HBETA",
    "OIII_4959",
    "OIII_5007",
    "HALPHA",
    "NII_6584",
    "SII_6716",
    "SII_6731",
    "OI_6300",
]


def run(hp):
    u = B % hp
    off = 0
    T = {}
    i = 0
    while len(T) < 2 or "FASTSPEC" not in T:
        h, o = head(u, off)
        n = h.get("NAXIS1", 0) * h.get("NAXIS2", 0) if h.get("NAXIS", 0) else 0
        nm = h.get("EXTNAME", "PRIMARY")
        if n and h.get("XTENSION", "").startswith("BINTABLE"):
            T[nm] = (h, o, dt(h))
        off = o + ((n + h.get("PCOUNT", 0) + 2879) // 2880) * 2880
        i += 1
        if i > 8:
            break
    hm, om, dm = T["METADATA"]
    hf, of, df = T["FASTSPEC"]
    N = hm["NAXIS2"]
    assert N == hf["NAXIS2"]
    rm, rf = dm.itemsize, df.itemsize
    st = max(1, 48_000_000 // rf)
    out = []

    def ch(a):
        b = min(N, a + st)
        m = np.frombuffer(rng(u, om + a * rm, om + b * rm), dm)
        g = (m["Z"] > 0.01) & (m["Z"] < 0.49) & (m["ZWARN"] == 0)
        if not g.any():
            return None
        f = np.frombuffer(rng(u, of + a * rf, of + b * rf), df)
        hb, iv = f["HBETA_FLUX"].astype(float), f["HBETA_FLUX_IVAR"].astype(float)
        k = g & (hb * np.sqrt(iv) > 15) & (f["OIII_5007_FLUX"] > hb) & (m["TARGETID"] == f["TARGETID"])
        q = {"tid": m["TARGETID"][k], "ra": m["RA"][k], "dec": m["DEC"][k], "z": m["Z"][k], "spectype": m["SPECTYPE"][k].astype(str)}
        for l in L:
            for s in ("FLUX", "FLUX_IVAR"):
                q[f"{l}_{s}"] = f[f"{l}_{s}"][k].astype(float)
        for s in ("HBETA_EW", "HALPHA_BROAD_FLUX", "HALPHA_BROAD_FLUX_IVAR", "HBETA_BROAD_FLUX"):
            if s in f.dtype.names:
                q[s] = f[s][k].astype(float)
        return pd.DataFrame(q)

    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(ch, range(0, N, st)):
            if r is not None:
                out.append(r)
    o = pd.concat(out, ignore_index=True)
    o["hp"] = hp
    o.to_csv(f"{OUT}/hp{hp:02d}.csv", index=False)
    print(hp, N, len(o), time.strftime("%H:%M:%S"), flush=True)


for h in map(int, sys.argv[2:]):
    run(h)
