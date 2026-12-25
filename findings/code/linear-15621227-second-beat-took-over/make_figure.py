"""Draws the figure from seasons.csv, ztf.csv and atlas.csv.   python3 make_figure.py out.webp   (numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
sys.dont_write_bytecode = True; import measure as M
H = os.path.dirname(os.path.abspath(__file__)); BLUE, ORANGE, INK, GREY, PALE = '#2a78d6', '#eb6834', '#191919', '#5f6368', '#a9afb6'
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(8, 11.4)); R = list(csv.DictReader(open(os.path.join(H, 'seasons.csv'))))
fig.text(.02, .973, 'Two surveys, one takeover', fontsize=22, fontweight='bold')
fig.text(.02, .945, 'Strength of each beat (full height of the wave, mag)', fontsize=16, color=GREY)
L = fig.add_axes([0, .9, 1, .03]); L.axis('off'); L.set_xlim(0, 1); L.set_ylim(0, 1)
for x, c, m, n in ((.035, BLUE, 's', '0.2828 days'), (.33, ORANGE, 'o', '0.2881 days')): L.plot([x], [.5], m, color=c, ms=12); L.text(x + .025, .5, n, fontsize=17, va='center')
L.plot([.61, .66], [.5, .5], '-', color=PALE, lw=3); L.text(.675, .5, 'small third beat', fontsize=16, va='center', color=GREY)
for tel, name, y0 in (('ztf', 'ZTF', .642), ('atlas', 'ATLAS', .372)):
    a = fig.add_axes([.105, y0, .87, .235]); r = [q for q in R if q['survey'] == tel]; g = lambda k: np.array([float(q[k]) for q in r]); x = g('mean_year')
    a.set_axisbelow(True); a.grid(axis='y', color='#e8eaed', lw=1); a.plot(x, g('small'), '-', color=PALE, lw=2.2, zorder=1)
    for k, c, m in (('old', BLUE, 's'), ('new', ORANGE, 'o')): a.errorbar(x, g(k), g(k + '_err'), fmt=m + '-', color=c, ms=10, lw=2.2, mec='white', mew=1.5, elinewidth=1.8, zorder=4 if k == 'new' else 3)
    a.set_xlim(2015.8, 2027.1); a.set_ylim(0, .54); a.set_yticks([0, .2, .4]); a.set_xticks(range(2016, 2028, 2)); a.text(2016.0, .525, name, fontsize=20, fontweight='bold', va='top')
    if tel == 'ztf': a.annotate('equally strong,\nspring 2022', (2022.38, .2), (2020.0, .36), fontsize=15, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=GREY, lw=1.3, shrinkB=9))
fig.text(.02, .312, 'The same seen as a spectrum: strength at every rhythm', fontsize=17, fontweight='bold')
fig.text(.02, .288, 'Line: ZTF.  Dashes: ATLAS.  Third beat taken out.', fontsize=15, color=GREY)
G = np.arange(3.42, 3.5901, .0004)
for j, s in enumerate((2019, 2025)):
    b = fig.add_axes([.105 + .455 * j, .062, .415, .195])
    for f, c in ((M.OLD, BLUE), (M.NEW, ORANGE)): b.axvline(f, color=c, lw=9, alpha=.28)
    for tel, st in (('ztf', '-'), ('atlas', (0, (3, 1.6)))):
        d = M.load(tel); f = M.fitted(M.cut(d, M.season(d[0]) == s)); k = f.k + 8; y = f.m - f.X[:, k:] @ f.c[k:]; o = []
        for g in G: X = np.hstack([f.O, np.c_[np.cos(2 * np.pi * g * f.x), np.sin(2 * np.pi * g * f.x)]]) * f.w[:, None]; c = np.linalg.lstsq(X, y * f.w, rcond=None)[0]; o.append(2 * np.hypot(c[-2], c[-1]))
        b.plot(G, o, ls=st, color=INK, lw=2)
    b.set_ylim(0, .5); b.set_yticks([0, .2, .4]); b.set_xlim(3.42, 3.59); b.set_xticks([3.45, 3.5, 3.55]); b.set_title(str(s), fontsize=17, loc='left')
    if j: b.set_yticklabels([])
    b.plot([M.OLD], [.485], 's', color=BLUE, ms=10, clip_on=False); b.plot([M.NEW], [.485], 'o', color=ORANGE, ms=10, clip_on=False)
fig.text(.54, .008, 'beats per day', fontsize=16, ha='center')
out = sys.argv[1]; fig.savefig(out + '.png', dpi=125); Image.open(out + '.png').convert('RGB').save(out, 'WEBP', quality=88); os.replace(out + '.png', os.path.join(os.path.dirname(os.path.abspath(out)), 'preview.png')); print(os.path.getsize(out))
