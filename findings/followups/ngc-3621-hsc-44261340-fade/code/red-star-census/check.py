"""Recount the census and the second star's Hubble history from the attached tables. Standard library only."""
import csv, math, os

here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "census.csv"))))
for r in rows:
    f, late, err = (float(r[k]) for k in ("f814w_2003_ujy", "f814w_late_ujy", "f814w_late_err_ujy"))
    r["f"] = f
    r["measured"] = -2.5 * math.log10(max(late, err) / f)
    r["at_least"] = -2.5 * math.log10((max(late, 0) + 3 * err) / f)

for lo, hi in ((1.5, 8), (0.8, 1.5)):
    group = [r for r in rows if r["in_sample"] == "1" and lo <= r["f"] < hi]
    kept = [r for r in group if not r["rejected_as"]]
    counts = {m: sum(r["at_least"] > m for r in kept) for m in (1, 1.5, 2, 2.5, 3)}
    print(f"{lo}-{hi} uJy: {len(group)} red stars; faded by at least (3 sigma):", counts)
for name, i in (("HSC 44261340", "26867"), ("HSC 81318511", "7141"), ("SN 2024ggi progenitor", "16600")):
    r = next(r for r in rows if r["id"] == i)
    print(f"{name} (V-I {r['v_minus_i_ab']}, in red sample: {r['in_sample']}): "
          f"2003 {r['f']:.2f} uJy, measured fade {r['measured']:.2f} mag, at least {r['at_least']:.2f} mag")

epochs = list(csv.DictReader(open(os.path.join(here, "second_star.csv"))))
for band in ("F555W", "F814W"):
    e = [(float(r["flux_ujy"]), float(r["err_ujy"])) for r in epochs if r["band"] == band and r["epoch"] == "1994-95" and r["used"] == "1"]
    w = [1 / s ** 2 for _, s in e]
    print(f"HSC 81318511, {band}, 1994-95: {sum(a * b for (a, _), b in zip(e, w)) / sum(w):.3f} +- {sum(w) ** -0.5:.3f} uJy from {len(e)} images")
