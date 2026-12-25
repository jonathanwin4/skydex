"""Recounts the numbers quoted in the entry from nights.csv (nightly means, light relative to the star's normal level) and windows.csv. Standard library only."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); N = list(csv.DictReader(open(os.path.join(H, "nights.csv"))))
def mean(a, b, survey, flt):
    q = [(float(r["light"]), float(r["error"])) for r in N if r["survey"] == survey and (flt == "all" or r["filter"] == flt) and float(a) <= float(r["night"]) <= float(b)]
    if not q: return None
    w = [1 / (e * e + .03 ** 2) for _, e in q]; m = sum(x * y[0] for x, y in zip(w, q)) / sum(w); c = sum(x * (y[0] - m) ** 2 for x, y in zip(w, q)) / max(len(q) - 1, 1)
    return m, sum(w) ** -.5 * max(1, c ** .5), len(q)
bad = 0
for r in csv.DictReader(open(os.path.join(H, "windows.csv"))):
    x = mean(r["mjd_from"], r["mjd_to"], r["survey"], r["filter"]); ok = x and abs(x[0] - float(r["light"])) < .006 and abs(x[1] - float(r["error"])) < .006 and x[2] == int(r["means"]); bad += not ok
    print(("ok  " if ok else "BAD ") + r["window"], r["survey"], r["filter"], "light %.3f +- %.3f from %d nightly means" % x if x else "no data")
import statistics as st
I = list(csv.DictReader(open(os.path.join(H, "ztf_image_apertures.csv")))); quiet = ("2018 to 2019", "quiet weeks 2020", "2024")
def level(f, windows):
    y = [v for r in I if r["window"] in windows and (v := f(r)) is not None]; m = st.median(y); d = max(st.median(abs(x - m) for x in y), .005); y = [x for x in y if abs(x - m) < 4 * 1.4826 * d]
    return st.mean(y), st.stdev(y) / len(y) ** .5
col = lambda c: (lambda r: float(r[c]) if r[c] else None); both = lambda r: float(r["star_2arcsec"]) + float(r["neighbour_2arcsec"]) if r["star_2arcsec"] and r["neighbour_2arcsec"] else None
for name, f, own, quoted in (("both stars, 7 arcsec", col("both_7arcsec"), 1, ((.90, .05), (.92, .08))), ("both stars, 2 arcsec each", both, 1, ((.93, .02), (.91, .03))), ("our star, 2 arcsec", col("star_2arcsec"), 1, ((.84, .02), (.85, .02))), ("neighbour, 2 arcsec", col("neighbour_2arcsec"), 1, ((1.13, .04), (1.05, .07)))):
    n, en = level(f, quiet)
    for w, (q, eq) in zip(("July to October 2020", "April 2020"), quoted):
        x, ex = level(f, (w,)); r = x / n; e = r * ((ex / x) ** 2 + own * (en / n) ** 2) ** .5 if own else ex / n; ok = abs(r - q) < .006 and abs(e - eq) < .006; bad += not ok
        print(("ok  " if ok else "BAD ") + name, w, "%.3f +- %.3f" % (r, e))
G = list(csv.DictReader(open(os.path.join(H, "ztf_g_image_apertures.csv"))))
def glevel(window, quadrant, c, start=0):
    d = {}
    for r in G:
        if r["window"] == window and r["quadrant"] == quadrant and r[c] and float(r["mjd"]) >= start: d.setdefault(int(float(r["mjd"])), []).append((float(r[c]), float(r["sky_noise"]) ** -2))
    n = [(sum(a * w for a, w in x) / sum(w for _, w in x), sum(w for _, w in x)) for x in d.values()]; W = sum(w for _, w in n); m = sum(a * w for a, w in n) / W; k = len(n)
    return m, (sum((w * (a - m)) ** 2 for a, w in n) / W ** 2 * k / (k - 1)) ** .5
for window, quadrant, start, quoted in (("April 2020", "1", 0, dict(both_6arcsec=(.89, .03), star_2p5arcsec=(.86, .01))), ("July to October 2020", "1", 0, dict(both_6arcsec=(.92, .02), star_2p5arcsec=(.88, .01))), ("July to October 2020", "1", 59080, dict(both_6arcsec=(.79, .03))), ("June and July 2021", "2", 0, dict(star_2p5arcsec=(.80, .04)))):
    for c, (q, eq) in quoted.items():
        (a, ea), (b, eb) = glevel(window, quadrant, c, start), glevel("quiet weeks 2020", quadrant, c); r = a / b; e = r * ((ea / a) ** 2 + (eb / b) ** 2) ** .5; ok = abs(r - q) < .006 and abs(e - eq) < .006; bad += not ok
        print(("ok  " if ok else "BAD ") + "ZTF g images", c, window, "from night %d" % start if start else "", "%.3f +- %.3f of the quiet weeks" % (r, e))
print("ALL NUMBERS MATCH" if not bad else "%d numbers differ" % bad)
