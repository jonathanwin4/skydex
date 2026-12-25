"""Layden 1998 (AJ 115, 193; VizieR J/AJ/115/193, table1): 12 V measurements of VY Oct in 1993 and 1994. How much would they span if the slow beat still had its old strength?
Swing of 0.77 mag on blue plates is about 0.6 mag in V (assumed ratio 1.3). 4,000 stars with that swing and any phase, sine and saw-tooth shape. Standard library only."""
import csv, math, os, random
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'layden_1998.csv')))); t = [float(r['hjd']) for r in R]; v = [float(r['v_mag']) for r in R]
span = max(v) - min(v); print(len(v), 'measurements, span %.2f mag' % span); assert len(v) == 12 and round(span, 2) == .36
random.seed(2); saw = lambda x: (x / .18 if x < .18 else (1 - x) / .82) - .5; sine = lambda x: -math.cos(2 * math.pi * x) / 2
for name, f in (('sine', sine), ('saw-tooth', saw)):
    n = 0
    for _ in range(4000):
        p = random.random(); y = [.6 * f((a / .46123 + p) % 1) + random.gauss(0, .01) for a in t]; n += max(y) - min(y) <= span
    print(name, 'swing 0.6 mag:', n, 'of 4000 span as little'); assert n <= 4
