"""Recomputes the numbers quoted in the entry from the tables next to this file. Standard library only, about a second.

Exit code 0 only if every quoted value is reproduced."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent

bad = 0


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def num(x):
    return float(x) if x not in ("", None) else None


def check(label, value, lo, hi):
    global bad
    ok = lo <= value <= hi
    bad += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {label}: {value:.3g}  (expected {lo} to {hi})")


def pct(v, p):
    v = sorted(v)
    x = p * (len(v) - 1)
    i = int(x)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (x - i)


stars = rows("stars.csv")
S = {r["star"]: r for r in stars if r["status"] == "counted"}
dim = [r for r in S.values() if r["direction"] == "dimmed"]
bri = [r for r in S.values() if r["direction"] == "brightened"]
check("stars counted", len(S), 25, 25)
check("dimmed", len(dim), 11, 11)
check("brightened", len(bri), 14, 14)
c = [abs(num(r["change"])) for r in S.values()]
check("smallest change (mag)", min(c), 1.00, 1.01)
check("largest change (mag)", max(c), 2.01, 2.03)
check("changes of 1.00 to 1.04 mag", sum(x < 1.045 for x in c), 4, 4)
check("smallest factor", 10 ** (0.4 * min(c)), 2.5, 2.55)
check("largest factor", 10 ** (0.4 * max(c)), 6.3, 6.5)
check("largest brightening (mag)", max(abs(num(r["change"])) for r in bri), 1.83, 1.85)
check("light left, J174651.38 (%)", 100 * 10 ** (-0.4 * num(S["J174651.38-283154.4"]["change"])), 15, 16.5)
check("light left, J174605.58 (%)", 100 * 10 ** (-0.4 * num(S["J174605.58-284506.2"]["change"])), 20.5, 22)
check("stars whose older image has filter F210M", sum(r["webb_old_filter"] == "F210M" for r in S.values()), 4, 4)

# Webb: change of every star in every visit, from the neighbours
N = defaultdict(list)
for r in rows("webb_neighbours.csv"):
    N[(r["star"], r["visit"])].append(num(r["m50_2026"]) - num(r["m50_old"]))
W = defaultdict(list)
worst, scat, count, shift = 0, [], defaultdict(list), []
for r in rows("webb_visits.csv"):
    if r["star"] not in S:
        continue
    d = N[(r["star"], r["visit"])]
    z = median(d)
    ch = num(r["m50_2026"]) - num(r["m50_old"]) - z
    W[r["star"]].append(ch)
    worst = max(worst, abs(ch - num(S[r["star"]]["change"])))
    scat.append(1.48 * median(abs(x - z) for x in d))
    count[r["star"]].append(len(d))
    shift.append(num(r["shift_mas"]))
check("largest difference between a visit and the quoted change (mag)", worst, 0, 0.13)
check("smallest change in any visit (mag)", min(abs(x) for v in W.values() for x in v), 0.99, 1.01)
check("stars seen in two or three visits of September 2026", sum(len(v) > 1 for v in W.values()), 14, 14)
check("fewest neighbours (best visit)", min(max(v) for v in count.values()), 34, 34)
check("most neighbours", max(max(v) for v in count.values()), 208, 208)
check("typical scatter of the neighbours (mag)", median(scat), 0.045, 0.055)
check("largest scatter of the neighbours (mag)", max(scat), 0.05, 0.09)
check("largest shift of a star (milliarcsec)", max(shift), 38, 42)

# Roman
near, sense = 0, []
for r in S.values():
    v = [x for x in (num(r["roman_8oct"]), num(r["roman_19oct"])) if x is not None]
    near += all(abs(x - num(r["webb_2026"])) <= 0.40 for x in v)
    s = 1 if r["direction"] == "dimmed" else -1
    sense += [s * (x - num(r["webb_old"])) for x in v]
check("stars that Roman found within 0.4 mag of Webb's new level", near, 24, 24)
check("Roman against the older Webb image, smallest change (mag)", min(sense), 0.88, 0.95)
check("Roman against the older Webb image, largest change (mag)", max(sense), 2.3, 2.4)
check("stars that Roman saw on two dates", sum(r["roman_19oct"] != "" for r in S.values()), 20, 20)

# VISTA and VLT
V = defaultdict(list)
for r in rows("vista_nights.csv"):
    V[r["star"]].append((int(2000 + (num(r["mjd"]) - 51544.5) / 365.25), num(r["Ks"])))
steady = []
for n, r in S.items():
    if n not in V or r["vista_note"] or int(r["vista_images_found"]) < 0.6 * int(r["vista_images_taken"]):
        continue
    y = defaultdict(list)
    for a, k in V[n]:
        y[a].append(k)
    q = [median(k) for k in y.values() if len(k) >= 3]
    if max(q) - min(q) <= 0.35:
        steady.append(n)
check("stars that looked steady to VISTA", len(steady), 7, 7)
print("     ", ", ".join(steady))
five = [n for n in steady if S[n]["direction"] == "dimmed"]
check("of them dimmed", len(five), 5, 5)
f = [num(S[n]["webb_2026"]) - num(S[n]["vlt_ks_2015_2018"]) for n in five]
check("now fainter than the VLT saw them, from (mag)", min(f), 1.05, 1.15)
check("now fainter than the VLT saw them, to (mag)", max(f), 2.15, 2.25)
for n in ("J174552.55-285214.2", "J174543.50-285710.3"):
    check(n + " lost before the older Webb image (mag)", num(S[n]["webb_old"]) - num(S[n]["vlt_ks_2015_2018"]), 0.75, 1.2)
check("dimmed stars that the VLT saw as bright or brighter", sum(num(r["vlt_ks_2015_2018"]) < num(r["webb_old"]) + 0.2 for r in dim), 10, 10)
check("stars without a clean VISTA source", sum(r["vista_id"] == "" or r["vista_note"] != "" for r in S.values()), 13, 13)
slow = [n for n in V if n in S and not S[n]["vista_note"] and pct([k for _, k in V[n]], 0.95) - pct([k for _, k in V[n]], 0.05) >= 1]
check("stars with waves of 1 mag or more in VISTA", len(slow), 2, 2)
print("     ", ", ".join(slow))

# 4.8 micron
L = {n: r for n, r in S.items() if r["webb_4p8_2026"]}
check("stars measured at 4.8 micron", len(L), 20, 20)
check("redder than 97% of the field stars", sum(num(r["colour_2p1_4p8"]) > num(r["field_colour_97pct"]) for r in L.values()), 16, 16)
M = [num(r["spitzer_4p5"]) for r in rows("miras_4p5.csv")]
check("Miras with a Spitzer 4.5 micron value", len(M), 290, 290)
check("faintest of them (mag)", max(M), 9.9, 10.0)
check("median of them (mag)", median(M), 6.9, 7.0)
check("our stars at least 1 mag fainter than the faintest Mira", sum(num(r["webb_4p8_2026"]) >= max(M) + 1 for r in L.values()), 19, 19)
dust = 0.39 / (1 - 0.39)  # dimming at 4.8 micron per magnitude of extra 2.1 - 4.8 micron colour (Fritz et al. 2011)
extra = [dust * max(0, num(r["colour_2p1_4p8"]) - num(r["field_colour_median"])) for r in L.values()]
check("the same after allowing for their extra dust", sum(num(r["webb_4p8_2026"]) - x >= max(M) + 1 for r, x in zip(L.values(), extra)), 14, 14)
R = defaultdict(list)
vis = {(r["star"], r["visit"]): num(r["change"]) for r in rows("webb_visits.csv")}
for r in rows("change_4p8.csv"):
    R[r["star"]].append(num(r["change"]) / vis[(r["star"], r["visit"])])
R = {k: sum(v) / len(v) for k, v in R.items()}
check("stars with two dates at 4.8 micron", len(R), 5, 5)
check("change at 4.8 micron / change at 2.1 micron, smallest", min(R.values()), 0.35, 0.40)
check("change at 4.8 micron / change at 2.1 micron, largest", max(R.values()), 0.50, 0.55)
check("stars with a ratio of 0.37 to 0.40", sum(0.365 <= v < 0.405 for v in R.values()), 3, 3)
check("the two others are the stars with slow waves", sum(R[n] > 0.5 for n in slow), 2, 2)

# search
P = rows("planted.csv")
check("planted changes", len(P), 1680, 1680)
check("planted changes found (%)", 100 * sum(r["found"] == "1" for r in P) / len(P), 55.5, 56.5)
J = json.loads((HERE / "search_counts.json").read_text())
check("changed by 1 mag or more, without trouble from neighbours", J["after_checks_on_neighbours_and_blends"], 61, 61)
check("already listed as variable", len(rows("known_variables.csv")), 13, 13)
o = J["of_these"]
check("sum of the three groups", o["described_separately"] + o["listed_as_variable_before"] + o["others"], 61, 61)
check("search arithmetic", J["others_confirmed_by_roman"] - J["set_aside_after_a_second_look"] - J["minus_described_separately"] - J["minus_roman_cannot_separate"], 25, 25)
print("all quoted values reproduced" if not bad else f"{bad} value(s) not reproduced")
sys.exit(1 if bad else 0)
