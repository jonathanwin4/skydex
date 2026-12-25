"""How bright is each kind of Cepheid at a beat of 1.638 days? Fetches OGLE's lists for the Large Magellanic Cloud and fits a straight line (dust-free brightness W = I - 1.55 (V - I) against the logarithm of the beat) to each kind.
Usage: python3 cepheid_kinds.py   (numpy; writes cepheid_kinds.csv into the current folder)"""
import csv, time, urllib.request, numpy as np
A = 'https://www.astrouw.edu.pl/ogle/ogle4/OCVS/lmc/'; X0 = np.log10(1.638); rows = []
for kind, f, reach in (('classical, first overtone', 'cep/cep1O.dat', .3), ('classical, fundamental', 'cep/cepF.dat', .3), ('classical, second overtone', 'cep/cep2O.dat', .6), ('anomalous, first overtone', 'acep/acep1O.dat', .6), ('anomalous, fundamental', 'acep/acepF.dat', .6), ('Type II', 't2cep/t2cep.dat', .3)):
    q = []
    for line in urllib.request.urlopen(urllib.request.Request(A + f, headers={'User-Agent': 'archive-client/1.0'}), timeout=60).read().decode().splitlines():
        try: q.append([float(v) for v in line.split()[1:4]])   # I, V, beat
        except ValueError: pass                                 # no V measured
    time.sleep(1); q = np.array(q); x = np.log10(q[:, 2]) - X0; W = q[:, 0] - 1.55 * (q[:, 1] - q[:, 0]); near = abs(x) < reach; x, W = x[near], W[near]; k = np.ones(len(x), bool)
    for _ in range(10): c = np.polyfit(x[k], W[k], 1); r = W - np.polyval(c, x); k = abs(r) < 3 * 1.4826 * np.median(abs(r[k]))
    rows.append((kind, int(k.sum()), '%.2f' % c[1], '%.2f' % r[k].std(), '%.2f' % (c[1] - float(rows[0][2]) if rows else 0), '%.2f' % q[:, 2].max()))
with open('cepheid_kinds.csv', 'w', newline='') as o: csv.writer(o, lineterminator='\n').writerows([('kind', 'stars', 'W_at_1.638_d', 'scatter', 'fainter_than_overtones', 'longest_beat_d')] + rows)
