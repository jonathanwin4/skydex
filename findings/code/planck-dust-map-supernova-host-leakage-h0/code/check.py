"""Recompute the headline numbers and the pre-registered decisions from the tables in results/. Standard library only."""
import csv
import json
import statistics
from pathlib import Path

R = Path(__file__).resolve().parents[1] / "results"
MAPS = ["p13tau", "p13xgal", "gnilc", "csfd", "sfd"]
H0, K = 73.53, 0.74


def table(name):
    return list(csv.DictReader(open(R / name)))


def close(a, b, tol):
    assert abs(a - b) <= tol, (a, b)


main = {m: json.loads((R / f"leak_{m}.json").read_text())["main"] for m in MAPS}
order = sorted(MAPS, key=lambda m: main[m]["wmean_p"])
holm, worst = {}, 0.0
for i, m in enumerate(order):
    worst = max(worst, min(1.0, (len(MAPS) - i) * main[m]["wmean_p"]))
    holm[m] = worst

print("map       dH0 (km/s/Mpc)    mean leak  weighted mean (mmag)  Holm p   SN 2011fe E(B-V)  full swap from SFD")
sfd = {(r["CID"], r["IDSURVEY"]): float(r["on_position"]) for r in table("leak_sfd.csv")}
for m in MAPS:
    rows, hosts, s = table(f"leak_{m}.csv"), table(f"hosts_{m}.csv"), main[m]
    shift = lambda get: H0 * (10 ** (sum(-K * float(r["h0_weight"]) * get(r) for r in rows) / 5) - 1)
    dh = shift(lambda r: float(r["leak"]))
    swap = shift(lambda r: float(r["on_position"]) - sfd[r["CID"], r["IDSURVEY"]])
    w = [1 / float(h["null_sd"]) ** 2 for h in hosts]
    wmean = sum(a * float(h["leak"]) for a, h in zip(w, hosts)) / sum(w)
    mean = sum(float(h["leak"]) for h in hosts) / len(hosts)
    close(dh, s["dH0"], 2e-3), close(wmean, s["wmean"], 2e-5), close(mean, s["mean"], 2e-5)
    fe = next(float(r["on_position"]) for r in rows if r["CID"] == "2011fe")
    print(f"{m:8s} {dh:+.3f} +- {s['dH0_sd']:.3f}   {1e3 * mean:+6.1f}     {1e3 * wmean:+5.1f} +- {1e3 * s['wmean_sd']:.1f}         {holm[m]:.3f}    {fe:.3f}             {swap:+.3f}")

t, s = main["p13tau"], main["sfd"]
h1 = t["wmean_p"] < 0.01 and t["slope_p"] < 0.01
print(f"H1 tau353 leaks: {h1}. Slope {t['slope']:.2f} +- {t['slope_err']:.2f}, permutation p {t['slope_p']:.4f}, forecast dH0 {t['forecast_dH0']:+.2f}")
hi = json.loads((R / "leak_sfd.json").read_text())["variations"]["K = 0.94"]
low, high = hi["dH0"] - 1.96 * hi["dH0_sd"], hi["dH0"] + 1.96 * hi["dH0_sd"]
h2 = abs(s["dH0"]) < 3 * s["dH0_sd"] and -0.2 < low and high < 0.2
print(f"H2 SFD clean enough: {h2}. 95% interval at K = 0.94: {low:+.2f} to {high:+.2f} km/s/Mpc")
d = {m: json.loads((R / f"dhawan_{m}.json").read_text()) for m in MAPS if m != "sfd"}
x = d["p13tau"]
h3 = all(-0.6 <= v <= -0.2 for v in (x["host_part"], x["total"])) and abs(x["host_part"]) > abs(x["foreground_part"]) and x["p"] < 0.01
print(f"H3 leakage explains the published -0.39: {h3}")
for m, v in d.items():
    print(f"   {m:8s} host part {v['host_part']:+.2f} +- {v['null_sd']:.2f} (blank sky) +- {v['sampling_sd']:.2f} (sample), total {v['total']:+.2f}")
assert (h1, h2, h3) == (True, True, False)

# Added after the freeze: which Planck map do the published median changes (mB -0.045, c -0.012) look like?
response = json.loads((R / "response.json").read_text())["rows"]
per_mag = {k: statistics.mean(r[k] for r in response) for k in ("dmB", "dc")}
print(f"Simulated dmB/dc {per_mag['dmB'] / per_mag['dc']:.2f}, published on real light curves {0.045 / 0.012:.2f}")
for m in ("p13tau", "p13xgal", "gnilc"):
    pairs = [(float(r["leak"]) + float(r["foreground"]), float(r["leak_sfd"]) + float(r["foreground_sfd"])) for r in table(f"dhawan_{m}.csv")]
    x = statistics.median(a - b for a, b in pairs if b < 0.25)
    print(f"   {m:8s} expected median change: mB {per_mag['dmB'] * x:+.3f}, c {per_mag['dc'] * x:+.4f}")
