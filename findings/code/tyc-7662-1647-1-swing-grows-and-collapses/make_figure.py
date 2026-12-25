"""Draws figure.webp from the tables in this folder (numpy, matplotlib, pillow). Usage: python3 make_figure.py [folder for the figure]"""
import csv, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else '.'; rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); S = {}
for r in rd('swings.csv'): S.setdefault(r['source'], []).append([float(r[k]) for k in ('year', 'from', 'to', 'swing_mag', 'error')])
S = {k: np.array(v) for k, v in S.items()}; INK, MUT = '#222222', '#666666'; COL = {'ASAS-3': '#2a78d6', 'Bochum r': '#8a5bd0', 'Gaia g': '#12966a', 'TESS': '#e2602c', 'Harvard': '#8a6d1f'}
plt.rcParams.update({'font.size': 15, 'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': MUT, 'ytick.color': MUT, 'axes.edgecolor': '#bbbbbb', 'font.family': 'DejaVu Sans'})
fig = plt.figure(figsize=(10, 12.4)); gs = fig.add_gridspec(2, 2, height_ratios=[1.35, 1], width_ratios=[1, 1.25], hspace=.36, wspace=.32, left=.095, right=.985, top=.955, bottom=.065)
a = fig.add_subplot(gs[0, :])
for k, mk, lab in (('ASAS-3', 'o', 'ASAS-3 (green-yellow)'), ('Bochum r', '^', 'Bochum (red)'), ('Gaia g', 's', 'Gaia (all visible)'), ('TESS', 'D', 'TESS (red)')):
    q = S[k]
    if k == 'Gaia g': q = np.vstack([q[(q[:, 0] < 2017.5) | (q[:, 0] > 2018)], S['Gaia g, single visits']])
    ok = q[:, 3] > 2 * q[:, 4]; a.errorbar(q[ok, 0], q[ok, 3], np.minimum(q[ok, 4], .7 * q[ok, 3]), fmt=mk, color=COL[k], ms=9, lw=1.8, mec='w', mew=1, label=lab, zorder=4); a.plot(q[~ok, 0], q[~ok, 3] + 2 * q[~ok, 4], 'v', color=COL[k], ms=8, mfc='none', mew=1.4, zorder=3)
def line(k, a0, b0, x0, x1, t, xy, ha='right'):
    q = S[k]; q = q[(q[:, 0] > a0) & (q[:, 0] < b0)]; w = q[:, 3] / np.hypot(q[:, 4], .02 * q[:, 3]); p = np.polyfit(q[:, 0] - 2015, np.log(q[:, 3]), 1, w=w); x = np.array([x0, x1]); a.plot(x, np.exp(np.polyval(p, x - 2015)), color=COL[k], lw=2.4, alpha=.75, zorder=2); a.text(*xy, t, color=COL[k], fontsize=14, ha=ha)
line('ASAS-3', 2000, 2005.6, 2000.6, 2005.9, 'doubles in\n1.1 years', (2003.4, .27)); line('Gaia g', 2014, 2016.6, 2012.6, 2017.5, 'doubles in\n1.1 years', (2015.3, .27)); line('TESS', 2019, 2024, 2018.7, 2023.9, 'doubles in\n1.1 years', (2020.75, .0205), 'left')
for x, y0, x1, y1, st in ((2006.02, .42, 2006.75, .055, '-'), (2017.72, .25, 2018.0, .026, '-'), (2023.95, .2, 2024.75, .0145, (0, (4, 3)))): a.annotate('', (x1, y1), (x, y0), arrowprops=dict(arrowstyle='-|>', color=MUT, lw=2, ls=st, mutation_scale=18), zorder=1)
a.text(2006.75, .19, 'collapse\nin 4 months', color=MUT, fontsize=14); a.text(2018.0, .19, 'collapse\nin 4 months', color=MUT, fontsize=14); a.text(2024.55, .1, 'collapse,\nfall itself\nnot seen', color=MUT, fontsize=14)
a.set_yscale('log'); a.set_ylim(.0065, .62); a.set_yticks([.01, .02, .05, .1, .2, .5], ['0.01', '0.02', '0.05', '0.1', '0.2', '0.5']); a.minorticks_off(); a.set_xlim(2000, 2028); a.grid(axis='y', color='#eeeeee'); a.set_axisbelow(True); a.set_ylabel('swing (mag), logarithmic scale'); a.set_title('Straight rise = growth at a steady rate', loc='left', fontsize=18); a.legend(frameon=False, loc='lower left', fontsize=13.5, bbox_to_anchor=(0, -.01), handletextpad=.3, labelspacing=.3)
b = fig.add_subplot(gs[1, 0]); T = np.array([[float(r['sector']), float(r['mjd_sun']), float(r['dmag_r20'])] for r in rd('tess.csv')]); P, T0 = 1.638246, 56000.
for s, off, lab in ((62, 0, '2023: high'), (89, .2, '2025: low')):
    q = T[T[:, 0] == s]; t, y = q[:, 1], q[:, 2].copy(); g = np.r_[0, np.where(np.diff(t) > .8)[0] + 1, len(t)]
    for u, v in zip(g[:-1], g[1:]):
        if v - u < 20: y[u:v] = np.nan; continue
        x = t[u:v]; A = np.array([np.ones(v - u), x - x.mean()] + [f(2 * np.pi * j * (x - T0) / P) for j in (1, 2, 3) for f in (np.cos, np.sin)]).T; c = np.linalg.lstsq(A, y[u:v], rcond=None)[0]; y[u:v] -= A[:, :2] @ c[:2]
    ph = ((t - T0) / P + .2) % 1; k = abs(y) < .12; b.plot(np.r_[ph[k], ph[k] + 1], np.r_[y[k], y[k]] + off, '.', color=COL['TESS'], ms=3.5, alpha=.6); b.text(1.0, off + (-.108 if s == 62 else -.025), lab, ha='center', fontsize=14.5)
b.set_ylim(.24, -.135); b.set_xlim(0, 2); b.set_xticks([0, 1, 2]); b.set_yticks([0, .1, .2], ['0', '0.1', '0.2']); b.set_xlabel('beats of 1.638 days'); b.set_ylabel('brightness (mag, shifted)', labelpad=2); b.set_title('TESS light', loc='left', fontsize=18)
d = fig.add_subplot(gs[1, 1]); q = S['Harvard']; q = q[(q[:, 0] > 1928.9) & (q[:, 0] < 1954)]; d.errorbar(q[:, 0], q[:, 3], q[:, 4], fmt='o', color=COL['Harvard'], ms=8, lw=1.8, mec='w', mew=1, zorder=3)
D = {r['what']: float(r['value']) for r in rd('harvard_cycle.csv')}; C = [D['collapse %d' % i] for i in range(1, 6)]
for i, c in enumerate(C[1:] + [C[-1] + 5.6]):
    x = np.linspace(C[i], c, 100); d.plot(x, D['top swing'] * np.exp(.635 * (x - c)), color=COL['Harvard'], lw=2.4, alpha=.45, zorder=2)
    if i < 4: d.plot([c, c], [D['top swing'], D['top swing'] * np.exp(.635 * (C[i + 1] - ((C[1:] + [C[-1] + 5.6])[i + 1])))], color=MUT, lw=1.5, ls=(0, (4, 3)), zorder=1); d.text(c, (.79, .79, .79, .88)[i], '%d' % c, ha='center', color=MUT, fontsize=14)
d.set_xlim(1928.5, 1953.8); d.set_ylim(0, .95); d.set_xticks([1930, 1940, 1950]); d.set_xlabel('year'); d.set_ylabel('swing (mag, blue)'); d.set_title('Harvard plates: same cycle', loc='left', fontsize=18)
os.makedirs(OUT, exist_ok=True); fig.savefig(os.path.join(OUT, 'figure.png'), dpi=120)
from PIL import Image; Image.open(os.path.join(OUT, 'figure.png')).convert('RGB').save(os.path.join(OUT, 'figure.webp'), quality=88, method=6); print(os.path.getsize(os.path.join(OUT, 'figure.webp')) // 1000, 'kB')
