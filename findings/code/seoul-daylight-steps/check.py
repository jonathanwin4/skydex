"""Joshua Wicoff, Open Inquiry, 2026. MIT license. Python 3.9+."""
import csv
from fractions import Fraction as F
from pathlib import Path

def read(name):
    with (Path(__file__).parent / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))

def check(test, context):
    if not test:
        raise ValueError(context)

def nearest(n):
    return int(n + F(1, 2))  # nonnegative, ties up

def display(centi):
    return f"{centi // 100}.{centi % 100:02d}"

def run():
    rows = read("steps.csv")
    check([r["du"] for r in rows] == [str(i) for i in range(92)] + ["91.31"], "positions")
    B, D, C, S, H, E = [[int(r[k]) if r[k] else None for r in rows] for k in
        ("beijing", "beijing_step", "cumulative67", "step67", "seoul894", "step894")]
    check((B[0], H[0], B[-1], H[-1]) == (190796, 195650, 250000, 250000), "endpoints")
    check(D[-1] is S[-1] is E[-1] is None, "terminal blanks")
    for i in range(93):
        check(H[i] - H[0] == C[i], ("cumulative", i))
        if i < 92:
            check(B[i+1] - B[i] == D[i] > 0, ("Beijing", i))
            check(H[i+1] - H[i] == E[i] == S[i] == C[i+1] - C[i], ("Seoul", i))
    old = F(54150, B[-1]-B[0])
    scale = F(C[-1], B[-1]-B[0])
    ids = range(91)
    def hits(ratio, rounding=nearest):
        return sum(rounding(D[i]*ratio) == E[i] for i in ids)
    counts = (hits(old), hits(scale, int), hits(scale), hits(F(918, 1000)))
    check(counts == (8, 55, 91, 91), counts)
    print("Matches out of 91 (printed, corrected truncated, corrected nearest, 0.918 nearest)", counts)
    low = max(F(2*E[i]-1, 2*D[i]) for i in ids)
    high = min(F(2*E[i]+1, 2*D[i]) for i in ids)
    check(low < scale < high, "scale")
    print("Ratio interval, lower inclusive, upper exclusive", low, high)
    direct = sum(nearest((B[i]-B[0])*scale) == C[i] for i in range(1,92))
    check(direct == 27, "direct levels")
    print("Direct cumulative rounding matches", direct)
    printed = read("table8-check.csv")
    check([int(x["du"]) for x in printed] == [*range(6), *range(50,59), *range(88,92)], "sample")
    for x in printed:
        i = int(x["du"])
        check(F(x["recomputed_fen"]) == F(nearest(D[i]*old*1000), 100000), ("Table 8", i))
    print("Table 8 nonzero recomputations matched", len(printed))
    print("du,Beijing step,printed nearest,corrected nearest,Seoul step (fen)")
    for i in range(92):
        print(i, *map(display, (D[i], nearest(old*D[i]), nearest(scale*D[i]), E[i])), sep=",")
    total = H[0] + sum(nearest(scale*d) for d in D[:-1])
    check((total, H[-2], S[-2]) == (249999, 249743, 257), "endpoint")
    print("Independent rounding ends at", display(total), "recorded", display(H[-1]))
    print("At 39 du, if input 7.03 replaces 7.05, the prediction is", display(nearest(scale*703)))

if __name__ == "__main__":
    run()
