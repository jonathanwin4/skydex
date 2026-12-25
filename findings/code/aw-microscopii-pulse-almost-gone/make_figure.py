#!/usr/bin/env python3
"""Draws the figure of this entry from the tables beside it (needs numpy, matplotlib, pillow)."""
import csv, io, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rows = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
BLUE, ORANGE, AQUA, VIOLET, INK, GREY = '#257de0', '#f47230', '#00a383', '#6a4ce2', '#191919', '#666666'; NEW = 1 / 3.4922
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#999999', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY, 'font.family': 'DejaVu Sans'})
def get(f, t, m, key=None, val=None): return np.array([[float(r[t]), float(r[m])] for r in rows(f) if key is None or r[key] == val]).T
fig = plt.figure(figsize=(10, 13.4), facecolor='white'); g = fig.add_gridspec(3, 2, height_ratios=[1, .8, 1.15], hspace=.46, wspace=.08, left=.135, right=.975, top=.905, bottom=.06)
# Top: the 6.87-hour pulse by itself; the other three waves are fitted beside it and taken out
P = [('TESS, 2020', *get('tess.csv', 'bjd', 'mag_minus_trend', 'sector', '28'), AQUA, [3.4926, 3.4291, 3.3967, 3.2741]), ('Gaia, 2014 to 2019', *get('gaia_dr4.csv', 'bjd', 'G_minus_median'), VIOLET, [3.49221, 3.42912, 3.39982, 3.2719])]
for i, (n, t, y, c, F) in enumerate(P):
    x = t - t.mean(); A = np.column_stack([np.ones(len(x))] + [h(2 * np.pi * f * x) for f in F for h in (np.cos, np.sin)]); s = np.linalg.lstsq(A, y, rcond=None)[0]; z = y - s[0] - A[:, 3:] @ s[3:]; q = (x * F[0] - np.arctan2(-s[2], -s[1]) / (2 * np.pi)) % 1; a = np.hypot(s[1], s[2])
    X = fig.add_subplot(g[0, i]); [X.plot(q + j, z, 'o', ms=5 if i == 0 else 8, color=c, mec='white', mew=.4 if i == 0 else .8, alpha=.75 if i == 0 else 1) for j in (-1, 0, 1)]
    u = np.linspace(-.5, 1.5, 200); X.plot(u, -a * np.cos(2 * np.pi * u), color=INK, lw=2); X.set_xlim(-.5, 1.5); X.set_ylim(.0125, -.0125); X.set_xticks([0, 1]); X.set_yticks([-.01, 0, .01]); X.set_title(n, fontsize=17, pad=8); X.text(.5, .92, 'swing %.3f mag' % (2 * a), transform=X.transAxes, ha='center', fontsize=15); X.set_xlabel('pulse (one = 6.87 hours)')
    if i == 0: X.set_ylabel('magnitude')
    else: X.set_yticklabels([])
# Middle: nine days of TESS, nothing taken out
X = fig.add_subplot(g[1, :]); t, y = get('tess.csv', 'bjd', 'mag_minus_trend', 'sector', '28'); e = np.r_[0, np.where(np.diff(t) > .5)[0] + 1, len(t)]; k = np.argmax(np.diff(e)); a, b = e[k], e[k + 1]
X.plot(t[a:b] - t[a], y[a:b], '-o', ms=4, lw=.8, color=AQUA); X.set_ylim(.0125, -.0125); X.set_yticks([-.01, 0, .01]); X.set_xlim(0, t[b - 1] - t[a]); X.set_xlabel('days'); X.set_ylabel('magnitude'); X.set_title('TESS, nine days of 2020: four weak pulses beat together', fontsize=17, pad=8)
# Bottom: swing of the old pulse since 1973
X = fig.add_subplot(g[2, :]); LIM = {'2004.6': .03, '2005.7': .02, '2008.4': .02}
for r in rows('swings.csv'):
    n = r['telescope']; yr, v, er = float(r['mean_year']), float(r['swing_mag']), float(r['error'])
    if n == 'ASAS-3' and r['mean_year'] in LIM: X.plot(yr, LIM[r['mean_year']], 'v', ms=11, mfc='white', mec=ORANGE, mew=2, zorder=3); continue
    c, m = {'H': (BLUE, 'o'), 'A': (ORANGE, 's'), 'G': (VIOLET, 'p'), 'T': (AQUA, 'D')}.get(n[0], (GREY, '^' if n[1] == 'u' else 'o'))
    X.errorbar(yr, v, er, fmt=m, ms=11 if n[0] != 'T' else 9, color=c, mfc='white' if n[1] == 'i' and n[0] == 'S' else c, mec=GREY if n[0] == 'S' and n[1] == 'i' else 'white', mew=1.6 if n[0] == 'S' and n[1] == 'i' else 1, lw=2, zorder=3)
X.axhline(0, color='#bbbbbb', lw=1); X.set_xlim(1970, 2028); X.set_ylim(-.006, .112); X.set_ylabel('swing (mag)'); X.set_xlabel('year'); X.grid(axis='y', color='#ececec'); X.set_axisbelow(True); X.set_title('The old 7.3-hour pulse has faded', fontsize=17, pad=8)
for x, y, s in ((1975, .049, '1973, four nights:\nother periods fit too'), (1994, .088, 'Hipparcos'), (2002.7, .045, 'ASAS-3'), (2010, .0265, 'open triangles:\nnot seen, upper limits'), (2005.7, .0052, 'SuperWASP'), (2015.2, .0115, 'Gaia'), (2020.6, .0125, 'TESS')): X.text(x, y, s, fontsize=15, va='center', ha='right' if s == 'SuperWASP' else 'left')
fig.suptitle('AW Microscopii still pulses, weakly', fontsize=21, x=.5, y=.972)
b = io.BytesIO(); fig.savefig(b, dpi=110); o = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, 'pulse.webp'); Image.open(b).convert('RGB').save(o, 'WEBP', quality=86, method=6); print(o, os.path.getsize(o) // 1000, 'kB')
