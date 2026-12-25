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
print("ALL NUMBERS MATCH" if not bad else "%d numbers differ" % bad)
