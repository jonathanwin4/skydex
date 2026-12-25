"""Rebuild the quoted numbers from the attached tables (standard library only)."""
import csv, pathlib, statistics as st
h = pathlib.Path(__file__).parent; rd = lambda n: list(csv.DictReader(open(h / n)))
w = [(float(r["half_year"]), float(r["flux_above_dip_vega22p5"])) for r in rd("neowise.csv") if r["band"] == "W1"]
f = lambda m: 10 ** (-0.4 * (m - 22.5))
hi = st.mean(v for y, v in w if y < 2016.3); lo = st.mean(v for y, v in w if 2018 <= y < 2021.6); late = st.mean(v for y, v in w if y >= 2023)
print(f"W1 light lost {hi - lo:.0f}, regained by 2023-24 {late - lo:.0f}; star in Spitzer [3.6] = 12.855: {f(12.855):.0f}; ratio {(hi - lo) / f(12.855):.2f}")
near = [14.384, 14.314, 14.052, 14.236, 13.302, 14.174]
print(f"six Spitzer neighbours within 6.5 arcsec: {sum(map(f, near)):.0f}; AllWISE W1 = 12.044: {f(12.044):.0f}")
for r in rd("ps1.csv"):
    if r["yr"].startswith("2011") and r["b"] in "gi": print("PS1", r["yr"], r["b"], f"{float(r['d']):+.2f} mag fainter; field stars {float(r['off']):+.2f}")
z = {(r["year"], r["band"]): (float(r["mag"]), float(r["err"])) for r in rd("ztf_stacks.csv")}
for y in ("2018", "2019"): print(y, f"g-r = {z[y, 'g'][0] - z[y, 'r'][0]:.2f} +- {(z[y, 'g'][1] ** 2 + z[y, 'r'][1] ** 2) ** 0.5:.2f}")
