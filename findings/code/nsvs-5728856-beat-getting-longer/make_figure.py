"""Draws the figure from beat_times.csv, beat_lengths.csv and gaia_values.csv.  Needs numpy, matplotlib, pillow.   python3 make_figure.py out.webp"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); BLUE, ORANGE, GREEN, INK, GREY = '#257de0', '#f47230', '#008f70', '#191919', '#5f6368'
T0, P0, D = 48000., 2.515467, 3.183 / 3.15576e7; T35 = 27799.5; at = lambda t: P0 + D * (t - T0); yr = lambda t: 2000 + (np.asarray(t) - 51544.5) / 365.25; day = lambda y: 51544.5 + (np.asarray(y) - 2000) * 365.25
behind = lambda t: .5 * D * (t - T35) ** 2 / at(T35)
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(7.4, 9.2)); a = fig.add_axes([.125, .455, .845, .475]); b = fig.add_axes([.125, .085, .845, .265]); y = np.linspace(1930, 2028, 400); t = day(y)
R = rd('beat_times.csv'); f = lambda r, k: float(r[k])
a.axhline(0, color=GREY, lw=1.5, ls=(0, (5, 4))); a.plot(y, behind(t), color=INK, lw=2, zorder=2)
for tel, c, mk, ms in (('Harvard', BLUE, 'o', 10), ('TESS', ORANGE, 's', 10)):
    q = [r for r in R if r['source'].startswith(tel)]; T = np.array([f(r, 'bjd') for r in q]); L = np.array([f(r, 'late') for r in q]) - (.023 if tel == 'TESS' else 0); a.errorbar(yr(T), behind(T) + L * P0, [f(r, 'err') * P0 for r in q], fmt=mk, ms=ms, color=c, mec='white', mew=1.2, elinewidth=1.8, zorder=4)
g = 56949.6598; a.plot([yr(g)], [behind(g) - .010 * P0], 'D', ms=11, color=GREEN, mec='white', mew=1.2, zorder=5)
a.text(1934, 3.1, 'Harvard plates', fontsize=16); a.text(2011.8, behind(day(2014.8)) + .3, 'Gaia', fontsize=16, ha='right'); a.text(2018, 22.6, 'TESS', fontsize=16, ha='right'); a.text(2027.5, .7, 'a steady clock set in 1935', fontsize=15, color=GREY, ha='right')
a.set_xlim(1930, 2028); a.set_ylim(-1.8, 25); a.set_yticks([0, 5, 10, 15, 20]); a.set_ylabel('Days behind the steady clock'); a.set_xticks([1940, 1960, 1980, 2000, 2020]); a.grid(axis='y', color='#e8eaed', lw=1); a.set_axisbelow(True)
fig.text(.02, .955, 'The star falls ever further behind ...', fontsize=19, fontweight='bold')
b.plot(y, (at(t) - at(T35)) * 1440, color=INK, lw=2, zorder=2); span = {'Harvard plates 1932-1943': (1932, 1943), 'Harvard plates 1943-1956': (1943, 1956), 'Harvard plates 1956-1990': (1956, 1990), 'Gaia DR4, its table': (2014.8, 2020), 'TESS 2019-2024': (2019.6, 2024.7)}
for r in rd('beat_lengths.csv'):
    c, mk, ms = (BLUE, 'o', 10) if 'Harvard' in r['source'] else (GREEN, 'D', 11) if 'Gaia' in r['source'] else (ORANGE, 's', 11); x0, x1 = span[r['source']]; z = f(r, 'year'); b.errorbar([z], [(f(r, 'beat') - at(T35)) * 1440], [f(r, 'err') * 1440], [[z - x0], [x1 - z]], fmt=mk, ms=ms, color=c, mec='white', mew=1.2, elinewidth=1.8, zorder=4)
b.set_xlim(1930, 2028); b.set_ylim(-.3, 5.6); b.set_yticks([0, 1, 2, 3, 4, 5]); b.set_xticks([1940, 1960, 1980, 2000, 2020]); b.set_ylabel('Minutes longer\nthan in 1935'); b.set_xlabel('Year'); b.grid(axis='y', color='#e8eaed', lw=1); b.set_axisbelow(True)
b.text(1946.4, 1.35, 'Harvard', fontsize=16, ha='center'); b.text(2012.5, 4.55, 'Gaia', fontsize=16, ha='right'); b.text(2027.6, 3.5, 'TESS', fontsize=16, ha='right')
fig.text(.02, .365, '... because every beat lasts longer', fontsize=19, fontweight='bold')
fig.savefig(sys.argv[1].replace('.webp', '.png'), dpi=120, facecolor='white')
from PIL import Image
Image.open(sys.argv[1].replace('.webp', '.png')).convert('RGB').save(sys.argv[1], quality=88)
