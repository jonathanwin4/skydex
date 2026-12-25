"""Stream the DESI DR1 FastSpecFit v4.0 catalogue (main bright programme) and keep star-forming galaxies.

Usage: python3 get_desi.py RAW_DIR HP [HP ...]     HP = 1 2 4 6 is the DESI test set, 0 3 5 7 8 9 10 11 was opened first
About 2 GB are read per HP. No cut uses Hbeta."""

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


META = ["FIBERFLUX_G", "FIBERFLUX_R", "FIBERFLUX_Z", "FLUX_G", "FLUX_R", "FLUX_Z"]
LINES = ["HBETA", "HALPHA", "NII_6584", "SII_6716", "SII_6731"]
FAST = [f"{n}_{t}" for n in LINES for t in ("FLUX", "FLUX_IVAR")]
FAST += ["HALPHA_EW", "HALPHA_CONT", "HALPHA_SIGMA", "HALPHA_BROAD_FLUX"]


def tables(u):
    """Header, data offset and row type of the three tables in the file."""
    found, off = {}, 0
    while "FASTSPEC" not in found:
        h, o = head(u, off)
        n = h.get("NAXIS1", 0) * h.get("NAXIS2", 0) if h.get("NAXIS", 0) else 0
        if n and h.get("XTENSION", "").startswith("BINTABLE"):
            found[h["EXTNAME"]] = (o, dt(h), h["NAXIS2"])
        off = o + ((n + h.get("PCOUNT", 0) + 2879) // 2880) * 2880
    return found


def run(hp, step=13000):
    u = B % hp
    t = tables(u)
    rows = t["FASTSPEC"][2]

    def part(a):
        b = min(rows, a + step)
        read = lambda k: np.frombuffer(rng(u, t[k][0] + a * t[k][1].itemsize, t[k][0] + b * t[k][1].itemsize), t[k][1])
        m = read("METADATA")
        good = (m["Z"] > 0.02) & (m["Z"] < 0.45) & (m["ZWARN"] == 0)
        if not good.any():
            return None
        f, s = read("FASTSPEC"), read("SPECPHOT")
        assert (m["TARGETID"] == f["TARGETID"]).all() and (s["TARGETID"] == f["TARGETID"]).all()
        ha, n2 = f["HALPHA_FLUX"].astype(float), f["NII_6584_FLUX"].astype(float)
        k = good & (ha * np.sqrt(f["HALPHA_FLUX_IVAR"].astype(float)) > 30) & (n2 > 0) & (n2 < 0.6 * ha) & (f["HALPHA_EW"] > 6)
        q = {"tid": m["TARGETID"][k], "ra": m["RA"][k], "dec": m["DEC"][k], "z": m["Z"][k]}
        q |= {"phs": m["PHOTSYS"][k].astype(str), "spt": m["SPECTYPE"][k].astype(str), "LOGMSTAR": s["LOGMSTAR"][k].astype(float)}
        q |= {c: m[c][k].astype(float) for c in META} | {c: f[c][k].astype(float) for c in FAST}
        return pd.DataFrame(q)

    with ThreadPoolExecutor(4) as ex:
        out = pd.concat([r for r in ex.map(part, range(0, rows, step)) if r is not None], ignore_index=True)
    out.to_csv(f"{OUT}/desi_hp{hp:02d}.csv", index=False)
    print(hp, rows, "rows read,", len(out), "kept", flush=True)


for h in map(int, sys.argv[2:]):
    run(h)
