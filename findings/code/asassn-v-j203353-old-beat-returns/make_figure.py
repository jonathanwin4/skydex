"""Draws the figure from swings.csv, tess.csv and harvard.csv.   python3 make_figure.py out.webp   (numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); BLUE, ORANGE, INK, GREY = '#2a78d6', '#eb6834', '#191919', '#5f6368'
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(8, 11.2)); R = rd('swings.csv')
fig.text(.02, .972, 'The old beat takes back the lead', fontsize=22, fontweight='bold'); fig.text(.02, .944, 'Strength of the two main beats (full height of the wave, in mag)', fontsize=16, color=GREY)
L = fig.add_axes([0, .9, 1, .03]); L.axis('off'); L.set_xlim(0, 1); L.set_ylim(0, 1)
for x, c, m, n in ((.035, BLUE, 's', '0.3330 days, the old beat'), (.50, ORANGE, 'o', '0.3194 days')): L.plot([x], [.5], m, color=c, ms=12); L.text(x + .025, .5, n, fontsize=17, va='center')
for tel, name, y0 in (('ztf', 'ZTF', .652), ('atlas', 'ATLAS', .372)):
    a = fig.add_axes([.105, y0, .87, .235]); a.set_axisbelow(True); a.grid(axis='y', color='#e8eaed', lw=1); a.axvspan(2017.05, 2025.05, color='#fdf1ea', lw=0, zorder=0); a.axhspan(0, .03, color='#e4e6e9', lw=0, zorder=.5)
    for t, ms, lw in ((tel, 10, 2.2),) + ((('asassn', 8, 0),) if tel == 'atlas' else ()):
        r = sorted((q for q in R if q['telescope'] == t), key=lambda q: float(q['mean_year'])); g = lambda k: np.array([float(q[k]) for q in r])
        for k, c, m in (('old', BLUE, 's'), ('new', ORANGE, 'o')): a.errorbar(g('mean_year'), g(k), g(k + '_err'), fmt=(m if lw else {'s': 'D', 'o': '^'}[m]) + ('-' if lw else ''), color=c, ms=ms, lw=lw, mfc=c if lw else 'white', mec='white' if lw else c, mew=1.5 if lw else 2, elinewidth=1.8, zorder=4 if lw else 3)
    a.text(2014.12, .008, 'chance', fontsize=13, color=GREY); a.set_xlim(2014, 2027.1); a.set_ylim(0, .5); a.set_yticks([0, .1, .2, .3, .4]); a.set_xticks(range(2014, 2028, 2)); a.text(2014.15, .492, name, fontsize=20, fontweight='bold', va='top')
    if tel == 'atlas': a.text(2017.3, .475, 'open symbols: ASAS-SN', fontsize=15, va='top', color=GREY)
    else: a.text(2021.05, .45, '0.3194 days leads', fontsize=15, ha='center', color=GREY)
fig.text(.02, .308, 'Three snapshots of the same beats', fontsize=18, fontweight='bold')
def spectrum(t, y, F): t = t - t.mean(); y = y - y.mean(); return 2 * abs(np.exp(-2j * np.pi * np.outer(F, t)) @ y) / len(t)
P = [(float(q['time']), float(q['mag'])) for q in rd('harvard.csv')]; P = np.array([p for p in P if 1935 <= 2000 + (p[0] - 51544.5) / 365.25 < 1942]); T = rd('tess.csv'); S = lambda s: np.array([(float(q['time']), float(q['flux'])) for q in T if q['sector'] == s])
for j, (d, lab, sub) in enumerate(((P, '1935 to 1942', 'Harvard plates'), (S('54'), 'July 2022', 'TESS'), (S('81'), 'August 2024', 'TESS'))):
    F = np.arange(2.93, 3.2, .0001 if j == 0 else .001); A = spectrum(d[:, 0], d[:, 1], F); A = A / A.max(); b = fig.add_axes([.03 + .328 * j, .062, .29, .165])
    b.axvline(1 / .33294, color=BLUE, lw=7, alpha=.35); b.axvline(1 / .31939, color=ORANGE, lw=7, alpha=.35); b.plot(F, A, color=INK, lw=1. if j == 0 else 2.2); b.set_ylim(0, 1.12); b.set_yticks([]); b.set_xlim(2.93, 3.2); b.set_xticks([3.0, 3.1]); b.set_title(lab + '\n' + sub, fontsize=15, loc='left', linespacing=1.15, pad=14); b.spines['left'].set_visible(False)
    b.plot([1 / .33294], [1.12], 's', color=BLUE, ms=10, clip_on=False); b.plot([1 / .31939], [1.12], 'o', color=ORANGE, ms=10, clip_on=False)
    if j == 1: b.set_xlabel('beats per day')
out = sys.argv[1]; png = os.path.splitext(out)[0] + '.png'; fig.savefig(png, dpi=125); Image.open(png).convert('RGB').save(out, 'WEBP', quality=88); print(os.path.getsize(out))
