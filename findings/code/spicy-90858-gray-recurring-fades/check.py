"""Rebuild the quoted numbers from photometry.csv and controls.csv (needs numpy)."""
import csv, pathlib, numpy as np
h = pathlib.Path(__file__).parent; rows = lambda n: list(csv.DictReader(open(h / n)))
P = rows("photometry.csv"); lc = lambda s, b: np.array(sorted((float(r["year"]), float(r["mag"])) for r in P if (r["survey"], r["band"]) == (s, b)))
def pairs(a, b, days=3):
    o = []
    for y, m in a:
        q = b[abs(b[:, 0] - y) < days / 365.25]
        if len(q): o.append((y, q[:, 1].mean(), m))
    return np.array(o)
g, r, i, w = lc("ZTF", "g"), lc("ZTF", "r"), lc("ZTF", "i"), lc("NEOWISE", "W1")
print("ZTF epochs g r i:", len(g), len(r), len(i)); print("r range %.2f to %.2f" % (r[:, 1].min(), r[:, 1].max()))
rng = np.random.default_rng(1)
for n, a in (("g", g), ("i", i)):
    p = pairs(a, r); s = (p[:, 0] * 2).astype(int); u = np.unique(s); k = np.polyfit(p[:, 1], p[:, 2], 1)[0]; B = []
    for _ in range(2000):
        q = np.concatenate([p[s == v] for v in rng.choice(u, len(u))]) if n == "g" else p[rng.integers(0, len(p), len(p))]
        B.append(np.polyfit(q[:, 1], q[:, 2], 1)[0])
    print(f"d{n}/dr = {k:.3f} +- {np.std(B):.3f} ({len(p)} pairs)")
p = pairs(w, r, 25); print("dW1/dr = %.2f, correlation %.2f (%d pairs)" % (np.polyfit(p[:, 1], p[:, 2], 1)[0], np.corrcoef(p[:, 1], p[:, 2])[0, 1], len(p)))
for s in "12":
    print("control star", s, {b: round(float(np.std([float(x["mag"]) for x in rows("controls.csv") if x["star"] == s and x["band"] == b])), 3) for b in "gr"})
