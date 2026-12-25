#!/usr/bin/env python3
"""Light added at RA 254.28304, Dec +34.16018 between 2026-10-15 and 2026-10-28 to 31, in eight Roman filters.

Reads a small cutout from each of 160 public single-visit mosaics (programs 1093 and 1009, listed in visits.json)
with byte-range requests, so nothing large is downloaded. All mosaics share the pixel grid of sky cell
253p34x48y68, where the source is at x = 2268.24, y = 1001.69 (0-based, checked with the coordinates in the files).

For each filter it median-combines each date, subtracts, and measures a 0.176 arcsec aperture. Errors come from
the same aperture on 500 blank spots of the difference image.

Needs: numpy lz4 requests. Takes a few minutes.
"""
import argparse, json, os, re, struct
from concurrent.futures import ThreadPoolExecutor
import lz4.block, numpy as np, requests

CELL, XI, YI, HALF, N = "253p34x48y68", 2268, 1002, 60, 5000
X0, Y0 = 0.24, -0.31          # the added light, relative to pixel (XI, YI)
S3 = "https://stpubdata.s3.amazonaws.com/roman/public/{p}/L3/r0{p}_p_v{v}_{c}_{f}_coadd.asdf"
TO_NJY = 23504.43 * 0.055 ** 2  # MJy/sr to nJy per pixel
# share of a star's light inside the aperture, from bright unsaturated stars in the same tile
IN_APERTURE = dict(f062=.76, f087=.73, f106=.70, f129=.68, f146=.65, f158=.64, f184=.565, f213=.53)
S = requests.Session()
S.mount("https://", requests.adapters.HTTPAdapter(pool_maxsize=32, max_retries=4))
yy, xx = np.mgrid[-HALF:HALF + 1, -HALF:HALF + 1]
R = np.hypot(xx, yy)


def read(url, a, b):
    r = S.get(url, headers={"Range": f"bytes={a}-{b}"}, timeout=60)
    r.raise_for_status()
    return r.content


def cutout(p, v, f):
    """Square cutout in nJy per pixel. The image block is a chain of lz4 chunks of 4 MiB each."""
    url, head = S3.format(p=p, v=v, c=CELL, f=f), 400000
    b = read(url, 0, head - 1)
    if b.find(b"\n...\n") < 0:
        head = 3000000
        b = read(url, 0, head - 1)
    end = b.find(b"\n...\n")
    want = int(re.findall(r"\n\s+data: !core/ndarray-1\.1\.0\s+source: (\d+)\s+datatype: float32\s+byteorder: \w+\s+"
                          r"shape: \[5000, 5000\]", b[:end].decode("latin1"))[0])
    pos = b.find(b"\xd3BLK", end)
    for block in range(want + 1):
        h = b[pos:pos + 54] if pos + 54 <= len(b) else read(url, pos, pos + 53)
        size = struct.unpack(">H", h[4:6])[0]
        allocated = struct.unpack(">Q", h[14:22])[0]
        start = pos + 6 + size
        pos = start + allocated
    chunk, y0, y1 = 1 << 22, YI - HALF, YI + HALF + 1
    first, last, q, out = y0 * N * 4 // chunk, (y1 * N * 4 - 1) // chunk, start, b""
    for j in range(last + 1):
        n = struct.unpack("!I", read(url, q, q + 3))[0]
        if j >= first:
            out += lz4.block.decompress(read(url, q + 4, q + 3 + n))
        q += 4 + n
    d = np.frombuffer(out[y0 * N * 4 - first * chunk:y1 * N * 4 - first * chunk], "<f4").reshape(-1, N)
    d = d[:, XI - HALF:XI + HALF + 1].astype(float) * TO_NJY
    d[d == 0] = np.nan
    return d - np.nanmedian(d[(R > 12) & (R < 55)])


def aperture(im, x=X0, y=Y0, radius=3.2):
    return float(np.nansum(im * np.clip(radius + .5 - np.hypot(xx - x, yy - y), 0, 1)))


def centre(im, x, y, sigma=1.3):
    for _ in range(20):
        w = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / 2 / sigma ** 2) * im
        x, y = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
    return np.array([x, y])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "visits.json"))
    ap.add_argument("--out", default="results.json")
    a = ap.parse_args()
    V, res, early, diff, wt = json.load(open(a.list)), {}, {}, {}, {}
    rng = np.random.default_rng(0)
    spots = [p for p in rng.uniform(-52, 52, (900, 2)) if np.hypot(*p) > 12][:500]
    mad = lambda v: 1.48 * np.median(np.abs(v - np.median(v)))
    with ThreadPoolExecutor(16) as ex:
        for f in sorted(V):
            im = {w: np.nanmedian(list(ex.map(lambda q: cutout(q[0], q[1], f), V[f][w])), 0) for w in ("early", "late")}
            d = im["late"] - im["early"]
            blank = {k: np.array([aperture(i, *p) for p in spots]) for k, i in (("early", im["early"]), ("late", im["late"]), ("added", d))}
            r = {"visits": [len(V[f]["early"]), len(V[f]["late"])]}
            for k, i in (("early", im["early"]), ("late", im["late"]), ("added", d)):
                r[k + "_njy"] = round((aperture(i) - np.median(blank[k])) / IN_APERTURE[f])
                r[k + "_err"] = round(mad(blank[k]) / IN_APERTURE[f])
            res[f], early[f], diff[f], wt[f] = r, np.nan_to_num(im["early"]), np.nan_to_num(d), 1 / np.nanstd(d[R > 10]) ** 2
            print(f, json.dumps(r), flush=True)
    F, E = np.array([r["added_njy"] for r in res.values()], float), np.array([r["added_err"] for r in res.values()], float)
    comb = lambda im, fl: sum(im[f] * wt[f] for f in fl) / sum(wt[f] for f in fl)
    use = [f for f in V if f != "f062"]
    galaxy = centre(comb(early, ["f158", "f184", "f213"]), 0, 0)
    D = comb(diff, use)
    added = centre(D, X0, Y0)
    star = np.exp(-((xx - added[0]) ** 2 + (yy - added[1]) ** 2) / 2 / 1.2 ** 2)
    star *= D[R < 4].sum() / star.sum()
    trial = [centre(star + np.roll(D, (int(y), int(x)), (0, 1)), *added) for x, y in rng.integers(-28, 29, (400, 2)) if np.hypot(x, y) > 12]
    res["combined_significance_sigma"] = round(float((F / E ** 2).sum() / np.sqrt((1 / E ** 2).sum())), 1)
    res["offset_from_galaxy_centre_arcsec"] = round(float(np.hypot(*(added - galaxy)) * .055), 3)
    res["offset_err_per_axis_arcsec"] = round(float(mad(np.array(trial)[:, 1]) * .055), 3)
    print({k: v for k, v in res.items() if k not in V})
    json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
