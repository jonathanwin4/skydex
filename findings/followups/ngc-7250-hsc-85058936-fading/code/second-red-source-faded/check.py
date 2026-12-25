"""Rebuild the numbers quoted in the follow-up from the attached tables (standard library only)."""
import csv, math, pathlib, statistics as st
here = pathlib.Path(__file__).parent
ph = list(csv.DictReader(open(here / "photometry.csv")))
sel = lambda f, y: [(float(r["flux_nJy"]), float(r["err_nJy"])) for r in ph if r["filter"] == f and r["date"].startswith(y)]
a, b = sel("F814W", "2013"), sel("F814W", "2023")
m13, m23 = st.mean(x for x, _ in a), st.mean(x for x, _ in b)
e23 = st.mean(e for _, e in b)  # not reduced by sqrt(4): the visits share the same crowded background
print(f"F814W 2013 mean {m13:.0f} nJy ({len(a)} visits); 2023 mean {m23:.0f} +- {e23:.0f} nJy ({len(b)} visits)")
print(f"fade, 3 sigma minimum: {2.5 * math.log10(m13 / (m23 + 3 * e23)):.2f} mag")
print("F350LP visits detected:", sum(int(r["detected"]) for r in ph if r["filter"] == "F350LP"), "of", len(sel("F350LP", "2013")))
print("F555W:", sel("F555W", "2013"))
c = [r for r in csv.DictReader(open(here / "field_control.csv")) if not r["excluded"]]
for name, lo, hi in (("blue, colour < 0.9", -9, 0.9), ("red, colour >= 0.9", 0.9, 9)):
    z = [r for r in c if lo <= float(r["colour_F350LP_F814W"]) < hi]
    gone = [r["MatchID"] for r in z if float(r["ratio_mean"]) < 10 ** -0.8]
    print(f"{name}: {len(z)} sources, median 2023/2013 ratio {st.median(float(r['ratio_mean']) for r in z):.2f}, faded by more than 2 mag: {len(gone)} {gone}")
