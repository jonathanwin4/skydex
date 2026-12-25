"""Draws the figure from harvard.csv, asas3_catalina.csv and swings.csv.  Needs numpy, matplotlib, pillow.   python3 make_figure.py out.webp"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); BLUE, ORANGE, INK, GREY = '#257de0', '#f47230', '#191919', '#5f6368'
plt.rcParams.update({'font.size': 15, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(7.4, 9.6)); a = fig.add_axes([.125, .625, .40, .27]); b = fig.add_axes([.575, .625, .40, .27]); c = fig.add_axes([.125, .075, .175, .42]); d = fig.add_axes([.32, .075, .655, .42])
def fold(ax, t, m, P, h, col, ms):
    X = lambda x: np.array([np.ones(len(x))] + [g(2 * np.pi * k * x) for k in range(1, h + 1) for g in (np.cos, np.sin)]).T
    p = t / P; w = np.ones(len(t), bool)
    for _ in range(4): q = np.linalg.lstsq(X(p[w]), m[w], rcond=None)[0]; r = m - X(p) @ q; w = abs(r) < max(4 * 1.4826 * np.median(abs(r)), .3)
    f = np.linspace(0, 1, 500); y = X(f) @ q; s = f[y.argmin()] - .3; ph = (p - s) % 1; m = m - q[0]
    for k in (0, 1): ax.plot(ph + k, m, 'o', ms=ms, color=col, mec='white', mew=.5, alpha=.85)
    x = np.linspace(0, 2, 600); ax.plot(x, X(x + s) @ q - q[0], color=INK, lw=2); ax.set_xlim(0, 1.6); ax.set_ylim(.95, -.95); ax.grid(axis='y', color='#e8eaed', lw=1); ax.set_axisbelow(True)
h = [r for r in rd('harvard.csv') if 1942.3 <= float(r['year']) < 1954.5]; t = np.array([float(r['mjd_sun']) for r in h]); m = np.array([float(r['mag_corrected']) for r in h]); s = np.array([r['series'] for r in h])
for x in set(s): m[s == x] -= np.median(m[s == x])
fold(a, t, m, .461225, 3, BLUE, 6); k = rd('asas3_catalina.csv'); k = [r for r in k if r['telescope'] == 'Catalina']; fold(b, np.array([float(r['mjd_sun']) for r in k]), np.array([float(r['mag']) for r in k]), .341871, 2, ORANGE, 6)
a.set_title('1942-1951: slow beat\n11.1 hours, Harvard plates', fontsize=14.5, loc='left', color=INK); b.set_title('2005-2012: fast beat\n8.2 hours, Catalina', fontsize=14.5, loc='left', color=INK)
a.set_ylabel('Fainter by (magnitudes)'); b.set_yticklabels([]); [z.set_xlabel('Beats') for z in (a, b)]; fig.text(.02, .966, 'The star swapped its beat ...', fontsize=18, fontweight='bold')
R = rd('swings.csv'); f = lambda r, k: float(r[k])
for z in (c, d):
    z.set_yscale('log'); z.set_ylim(.055, 7); z.axhspan(1, 7, color=BLUE, alpha=.10, lw=0); z.axhspan(.055, 1, color=ORANGE, alpha=.10, lw=0); z.axhline(1, color=GREY, lw=1.5); z.set_yticks([.1, .2, .5, 1, 2, 5]); z.set_yticklabels(['1/10', '1/5', '1/2', '1', '2', '5']); z.minorticks_off()
q = [r for r in R if r['telescope'] == 'Harvard plates' and r['first'] == '1942.5'][0]; lo = f(q, 'ratio_low95'); c.plot([f(q, 'first'), f(q, 'last')], [lo, lo], color=INK, lw=3); c.annotate('', (1947.1, 6.6), (1947.1, lo), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2)); c.text(1947.1, lo * .86, 'Harvard', ha='center', va='top', fontsize=14); c.set_xlim(1939, 1955); c.set_xticks([1945])
c.set_ylabel('Strength of slow beat / fast beat'); d.tick_params(labelleft=False, left=False); d.spines['left'].set_visible(False); d.set_xlim(1999, 2028.5); d.set_xticks([2000, 2010, 2020])
q = [r for r in R if r['telescope'] == 'ASAS-3 and Catalina'][0]; hi = .46   # from limits.py: the period of the slow beat in those years is unknown
d.plot([f(q, 'first'), f(q, 'last')], [hi, hi], color=INK, lw=3); d.annotate('', (2006.8, .12), (2006.8, hi), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2)); d.text(2006.8, hi * 1.12, 'ASAS-3, Catalina', ha='center', va='bottom', fontsize=14)
for tel, mk, col, ms in (('Gaia', 'D', '#00a07f', 10), ('ATLAS', 's', '#ffffff', 11), ('TESS', 'o', INK, 9)):
    q = [r for r in R if r['telescope'].startswith(tel)]; d.errorbar([f(r, 'year') for r in q], [f(r, 'ratio') for r in q], [f(r, 'ratio_err') for r in q], fmt=mk, ms=ms, color=INK, mfc=col, mec=INK if tel == 'ATLAS' else 'white', mew=2 if tel == 'ATLAS' else 1, ecolor=INK, elinewidth=1.5, zorder=3 if tel != 'TESS' else 4)
d.text(2015.2, .165, 'Gaia', ha='right', va='top', fontsize=14); d.text(2019.9, .265, 'TESS', ha='left', va='top', fontsize=14); d.text(2021.8, .52, 'ATLAS', ha='right', va='center', fontsize=14)
d.text(1999.8, 6.1, 'slow beat stronger', color=INK, fontsize=14, va='top'); d.text(1999.8, .062, 'fast beat stronger', color=INK, fontsize=14, va='bottom'); [z.set_xlabel('Year') for z in (d,)]
fig.text(.02, .53, '... and the slow beat is coming back', fontsize=18, fontweight='bold')
fig.savefig(sys.argv[1].replace('.webp', '.png'), dpi=120, facecolor='white')
from PIL import Image
Image.open(sys.argv[1].replace('.webp', '.png')).convert('RGB').save(sys.argv[1], quality=88)
