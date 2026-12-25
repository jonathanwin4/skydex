"""Draws the figure from catalina.csv, atlas.csv, tess.csv (through swings.csv) and the fits.   python3 make_figure.py out.webp   (numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); BLUE, ORANGE, INK, GREY = '#257de0', '#f47230', '#191919', '#5f6368'; F1, FA, FB = 1 / .352267, 1 / .47206, 1 / .47396
plt.rcParams.update({'font.size': 15, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(7.4, 11.8)); a = fig.add_axes([.145, .705, .39, .195]); b = fig.add_axes([.585, .705, .39, .195]); c = fig.add_axes([.145, .365, .83, .235]); d = fig.add_axes([.145, .052, .83, .205])
yr = lambda t: 2000 + (t - 51544.5) / 365.25; W = lambda t, f, h: np.array([g(2 * np.pi * k * f * t) for k in range(1, h + 1) for g in (np.cos, np.sin)]).T
def fold(ax, t, y, w, base, terms, show, col, ms, al):
    """fit all waves together, take out all but the one to show, fold on it"""
    X = np.hstack([base] + [W(t, f, h) for f, h in terms]); s = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)[0]; i = base.shape[1] + sum(2 * h for f, h in terms[:show]); f, h = terms[show]; m = y - X @ s + W(t, f, h) @ s[i:i + 2 * h]
    g = np.linspace(0, 1, 500); z = W(g, 1, h) @ s[i:i + 2 * h]; p0 = g[z.argmin()] - .3; p = (t * f - p0) % 1
    for k in (0, 1): ax.plot(p + k, m, 'o', ms=ms, color=col, mec='none', alpha=al)
    x = np.linspace(0, 2, 600); ax.plot(x, W(x + p0, 1, h) @ s[i:i + 2 * h], color=INK, lw=2); ax.set_xlim(0, 1.6); ax.set_ylim(.5, -.55); ax.grid(axis='y', color='#e8eaed', lw=1); ax.set_axisbelow(True); ax.set_xlabel('Beats')
q = rd('catalina_fits.csv')[0]; R = np.array([[float(r[k]) for k in ('mjd_sun', 'mag', 'mag_err')] for r in rd('catalina.csv')]); R = R[yr(R[:, 0]) < 2008]; t = R[:, 0] - 54500
fold(a, t, R[:, 1], 1 / np.hypot(R[:, 2], .06), np.ones((len(t), 1)), [(1 / float(q['fast_period']), 2), (1 / float(q['slow_period']), 2)], 1, BLUE, 5, .75)
A = [r for r in rd('atlas.csv')]; T = np.array([float(r['mjd_sun']) for r in A]); M = np.array([float(r['mag']) for r in A]); E = np.array([float(r['mag_err']) for r in A]); G = np.array([r['site'] + r['filter'] for r in A]); cy = np.array([r['filter'] == 'c' for r in A]); M[cy] /= 1.4; E[cy] /= 1.4
def part(k): t = T[k] - 59500; g = G[k]; return t, M[k], 1 / np.hypot(E[k], .03), np.array([(g == u).astype(float) for u in np.unique(g)]).T
k = yr(T) >= 2024; t, m, w, B = part(k); fold(b, t, m, w, B, [(F1, 2), (FA, 1), (FB, 1)], 0, ORANGE, 3, .45)
a.set_title('2005-2007: slow beat\n11.4 hours, Siding Spring', fontsize=14.5, loc='left', color=INK); b.set_title('2024-2026: fast beat\n8.5 hours, ATLAS', fontsize=14.5, loc='left', color=INK); a.set_ylabel('Fainter by (mag)'); a.set_yticks([-.4, -.2, 0, .2, .4]); b.set_yticks([-.4, -.2, 0, .2, .4]); b.set_yticklabels([])
# middle: strength of the slow beat against the fast one
c.set_yscale('log'); c.set_ylim(.045, 9); c.axhspan(1, 9, color=BLUE, alpha=.10, lw=0); c.axhspan(.045, 1, color=ORANGE, alpha=.10, lw=0); c.axhline(1, color=GREY, lw=1.5); c.set_yticks([.1, .2, .5, 1, 2, 5]); c.set_yticklabels(['1/10', '1/5', '1/2', '1', '2', '5']); c.minorticks_off(); c.set_xlim(2004.5, 2027.6); c.set_ylabel('Slow beat / fast beat')
for q, lo, hi in zip(rd('catalina_fits.csv'), (2.0, .9, None), (None, 2.0, 1.0)):
    x = float(q['years'][:4]) + 1.5; r = float(q['ratio']); c.plot([x, x], [lo or r, hi or r], color=INK, lw=2); c.plot([x], [r], 'o', ms=11, color=BLUE, mec=INK, mew=1.5, zorder=4)
    if not hi: c.annotate('', (x, 8.2), (x, r), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2))
    if not lo: c.annotate('', (x, .10), (x, r), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2))
g = [r for r in rd('swings.csv') if r['telescope'] == 'Gaia'][0]; u, v = float(g['ratio_4721']), float(g['ratio_4740']); c.fill_between([2014.7, 2019.95], u - v, u + v, color='#00a07f', alpha=.35, lw=0)
c.text(2014.8, u + v + .03, 'Gaia', ha='left', va='bottom', fontsize=14)
for y in range(2017, 2027):
    k = (yr(T) >= y) & (yr(T) < y + 1); t, m, w, B = part(k); X = np.hstack([B, W(t, F1, 2), W(t, FA, 1), W(t, FB, 1)]); s = np.linalg.lstsq(X * w[:, None], m * w, rcond=None)[0]; n = B.shape[1]; x = np.arange(t.min(), t.max(), 2.); z = (s[n + 4] - 1j * s[n + 5]) * np.exp(2j * np.pi * FA * x) + (s[n + 6] - 1j * s[n + 7]) * np.exp(2j * np.pi * FB * x); c.plot(yr(x + 59500), np.maximum(abs(z) / np.hypot(s[n], s[n + 1]), .046), color=ORANGE, lw=2, zorder=3)
e = {'1': .03, '28': .04, '68': .03, '95': .03, '105': .03, '106': .03}
for r in rd('swings.csv'):
    if r['telescope'].startswith('TESS'): c.errorbar([float(r['years'])], [float(r['ratio_4721'])], [e[r['telescope'].split()[-1]]], fmt='o', ms=9, color=INK, mec='white', mew=1, elinewidth=1.5, zorder=5) if r['ratio_4721'] else None
c.text(2009.2, 5.2, 'Siding Spring', fontsize=14, va='center'); c.text(2022.4, .68, 'TESS (dots), ATLAS (line)', fontsize=14, ha='center', va='center'); c.text(2027.3, 7.6, 'slow beat stronger', fontsize=14, va='top', ha='right'); c.text(2004.8, .052, 'fast beat stronger', fontsize=14, va='bottom')
# bottom: the two slow waves in ATLAS
S = [r for r in rd('swings.csv') if r['telescope'] == 'ATLAS' and len(r['years']) == 4]; x = np.array([float(r['years']) + .6 for r in S]); f = lambda k: np.array([float(r[k]) for r in S])
for k, col, mk, o in (('slow_4721', '#7a8087', 's', -.06), ('slow_4740', BLUE, 'o', .06)): d.errorbar(x + o, f(k), f(k + '_err'), fmt=mk + '-', ms=9, lw=2, color=col, mec='white', mew=1, elinewidth=1.5)
d.text(2017.35, .105, '0.4721 days', fontsize=14, ha='left'); d.text(2017.95, .013, '0.4740 days', fontsize=14, ha='left'); d.set_ylim(0, .125); d.set_xlim(2016.9, 2027.1); d.set_xticks([2018, 2020, 2022, 2024, 2026]); d.set_ylabel('Swing (mag)'); d.set_yticks([0, .04, .08, .12]); d.grid(axis='y', color='#e8eaed', lw=1); d.set_axisbelow(True)
fig.text(.02, .975, 'The slow beat ruled this star ...', fontsize=18, fontweight='bold'); fig.text(.02, .622, '... until the fast one took over', fontsize=18, fontweight='bold'); fig.text(.02, .278, 'Its slow beat today: two waves, one growing', fontsize=18, fontweight='bold')
p = sys.argv[1].replace('.webp', '.png'); fig.savefig(p, dpi=135, facecolor='white'); Image.open(p).convert('RGB').save(sys.argv[1], quality=86)
