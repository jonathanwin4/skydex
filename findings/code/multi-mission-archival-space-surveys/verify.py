"""Audit the supplied reduced measurements with Python 3.9 or newer.

This checks tables and summary arithmetic. It does not repeat pixel reduction,
blind grading, fit optimization, archive queries or literature screening.
"""
import csv
from datetime import datetime
from math import comb, isclose
from pathlib import Path
from statistics import median


def rows(name):
    with Path(__file__).with_name(name + ".csv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, label):
    if not condition:
        raise ValueError(label)


def report(name, size, value):
    entry = catalog[name]
    check((size, value) == (int(entry["sample_size"]), float(entry["value"])), name)
    print(name, size, entry["unit"], entry["measure"], value)


catalog = {row["survey"]: row for row in rows("catalog")}
check(len(catalog) == len(rows("catalog")) == 4, "survey count")
seasons = rows("seasons")
check([int(s["season"]) for s in seasons] == list(range(1997, 2027)), "seasons")
for key, expected in (("days_stacked", 687), ("frames", 29011), ("sources", 132),
                      ("planet_residuals", 8), ("stellar_variables_and_red_stars", 121),
                      ("known_novae", 3), ("time_reversed_detections", 0)):
    check(sum(int(s[key]) for s in seasons) == expected, key)
report("LASCO", len(seasons), sum(int(s["unidentified"]) for s in seasons))
for band, expected in (("V7_5", (2303, 2317)), ("V8_5", (3264, 3308))):
    counts = [int(s["inj_n_" + band]) for s in seasons]
    rates = [float(s["inj_recovered_" + band]) for s in seasons]
    # Seasonal fractions were rounded to three decimals in the input.
    hits = [round(n * f) for n, f in zip(counts, rates)]
    check(all(0 < n < 1000 and abs(k/n - f) <= .000501
              for n, f, k in zip(counts, rates, hits)), "recovery precision")
    check((sum(hits), sum(counts)) == expected, band)
    print(band, sum(hits), "/", sum(counts), "lowest fraction", min(rates))
for nova, n in (("V6345 Sgr", 12), ("V5582 Sgr", 7)):
    dates = {a["date"] for a in rows("photometry") if a["nova"] == nova
             and a["good"] == a["detected"] == "True"}
    check(len(dates) == n, nova)
    print(nova, n, "clean forced days")

events = rows("events")
check(len({e["event"] for e in events}) == 5, "unique dates")
report("Space Geiger", len(events), sum(float(e["e0"]) > 3 for e in events))
shared = {e["event"] for e in events if e["vis"]}
fits = rows("energy")
check(len(shared) == 2 and len(fits) == 10, "common events")
for date in shared:
    values = {e["band"]: float(e["MeV"]) for e in fits if e["event"] == date}
    check(set(values) == {"VIS", "e0", "e100", "e500", "charge"}, date)
    check(values.pop("VIS") < min(values.values()), "energy ordering")
for vis, bounds in ((True, (44.8, 45.5)), (False, (59.1, 88.4))):
    energies = [float(e["MeV"]) for e in fits if (e["band"] == "VIS") == vis]
    check((round(min(energies), 1), round(max(energies), 1)) == bounds, "energy range")
    print("VIS" if vis else "TESS", bounds, "MeV")
flux = rows("goes18")
time = [datetime.fromisoformat(e["utc"].replace("Z", "+00:00")) for e in flux]
p100 = [float(e["P100"]) for e in flux]
check(len(time) == 577 and min(p100) > 0 and all(
    (b - a).total_seconds() == 300 for a, b in zip(time, time[1:])), "GOES cadence")
check(round(max(p100), 2) == 37.37, "peak flux")
fluence = sum(150 * (a + b) for a, b in zip(p100, p100[1:]))
check(isclose(fluence, 2009493, abs_tol=1), "fluence")
print("48 h GOES fluence including background", round(fluence), "protons cm^-2 sr^-1")

galaxies = rows("galaxies")
check(len({a["PGC"] for a in galaxies}) == 169, "galaxy IDs")
restricted = [a for a in galaxies if a["restricted"] == "True"]


def radius(sample):
    return round(median(float(a["R_radio_2d"]) / float(a["R_pah_2d"]) for a in sample), 3)


def flattening(sample):
    return round(median(float(a["q_radio_2d"]) - float(a["q_pah_2d"]) for a in sample), 3)


report("Galaxy profiles", len(galaxies), radius(galaxies))
edge = [a for a in restricted if float(a["q_pah_2d"]) < .45]
check((len(restricted), radius(restricted), flattening(restricted)) == (74, 1.300, .123),
      "restricted galaxies")
check((len(edge), flattening(edge)) == (25, .197), "flattened subset")
print("Restricted radius ratio", radius(restricted), "median axis ratio difference",
      flattening(restricted), "flattened subset", flattening(edge))

pairs = rows("grades")
wins = sum(e["target"] == "2" and e["control"] != "2" for e in pairs)
losses = sum(e["target"] != "2" and e["control"] == "2" for e in pairs)
check(all(e["control"] in ("0", "1") for e in pairs), "clear controls")
report("Remnant rims", len(pairs), wins)
n = wins + losses
prob = min(1, 2 * sum(comb(n, i) for i in range(min(wins, losses)+1)) / 2**n)
check(prob == .03125, "paired probability")
print("Discordant pairs", wins, losses, "two-sided sign probability", prob)
rims = rows("rims")
check(len(rims) == len({e["name"] for e in rims}) == wins, "clear subset")
for e in rims:
    check(e["grade"] == "2" and float(e["map_r"]) >= .5 and float(e["hii_radii"]) > 1.5
          and .1 <= float(e["ratio_S11_S9"]) <= 1.5
          and min(float(e[k]) for k in ("S9_fit_snr", "S11_fit_snr")) >= 5, e["name"])
tests = {(e["pair"], e["field"]): (int(e["passed"]), int(e["tested"]))
         for e in rows("line_tests")}
check(tests == {("shifted", "NULL"): (0, 354), ("shifted", "SNR"): (0, 227),
                ("real", "NULL"): (2, 352), ("real", "SNR"): (54, 228)}, "field tests")
print("Matched screen", tests)
for shape, expected in (("fil", [20, 61, 139, 192, 243, 340]),
                        ("shell", [9, 44, 115, 175, 238, 337])):
    records = [e for e in rows("injections") if e["morph"] == shape]
    check([float(e["brightness"]) for e in records] == [.05, .1, .25, .5, 1, 4], shape)
    check([int(e["recovered"]) for e in records] == expected
          and all(int(e["tested"]) == 352 for e in records), shape)
    print(shape, "map recoveries out of 352", expected)
