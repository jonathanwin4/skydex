"""Draws the figure from swings.csv and tess.csv.   python3 make_figure.py out.webp   (numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); BLUE, ORANGE, INK, GREY = '#2a78d6', '#eb6834', '#191919', '#5f6368'
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(8, 11.2)); R = rd('swings.csv')
L = fig.add_axes([0, .9, 1, .03]); L.axis('off'); L.set_xlim(0, 1); L.set_ylim(0, 1)
for x, c, m, n in ((.035, BLUE, 's', '0.3343 days'), (.33, ORANGE, 'o', '0.3400 days')): L.plot([x], [.5], m, color=c, ms=12); L.text(x + .025, .5, n, fontsize=17, va='center')
L.plot([.61, .66], [.5, .5], '-', color='#b5babf', lw=3); L.text(.675, .5, 'slow beat, 0.458 days', fontsize=16, va='center', color=GREY)
fig.text(.02, .972, 'One fast beat fades, another takes its place', fontsize=21, fontweight='bold')
fig.text(.02, .944, 'Strength of the fast beats (full height of the wave, in mag)', fontsize=16, color=GREY)
for tel, name, y0 in (('ztf', 'ZTF', .652), ('atlas', 'ATLAS', .372)):
    a = fig.add_axes([.105, y0, .87, .235]); r = [q for q in R if q['telescope'] == tel and not (q['start'] == '2018.2' and q['end'] == '2019.2') and float(q['old_err']) < .1]; r.sort(key=lambda q: float(q['mean_year'])); g = lambda k: np.array([float(q[k]) for q in r]); x = g('mean_year')
    a.axhspan(0, .08, color='#eceef0', lw=0, zorder=0); a.set_axisbelow(True); a.grid(axis='y', color='#e8eaed', lw=1); a.axvspan(2019.62, 2019.82, color='#fbf3c4', lw=0, zorder=0)
    a.plot(x, g('slow'), '-', color='#b5babf', lw=2, zorder=1)
    for k, c, m in (('old', BLUE, 's'), ('new', ORANGE, 'o')): a.errorbar(x, g(k), g(k + '_err'), fmt=m + '-', color=c, ms=10, lw=2.2, mec='white', mew=1.5, elinewidth=1.8, zorder=4 if k == 'new' else 3)
    a.set_xlim(2017.4, 2027.1); a.set_ylim(0, .72 if tel == 'ztf' else .56); a.set_yticks([0, .2, .4, .6] if tel == 'ztf' else [0, .2, .4]); a.set_xticks(range(2018, 2028, 2)); a.text(2027.0, .70 if tel == 'ztf' else .545, name, fontsize=20, fontweight='bold', ha='right', va='top')
    if tel == 'ztf':
        a.text(2017.47, .025, 'chance', fontsize=14, color=GREY)
    else: a.text(2019.95, .485, 'both equally strong,\nautumn 2019', fontsize=14.5, va='center')
T = rd('tess.csv'); fig.text(.02, .308, 'TESS: before and after, by itself', fontsize=18, fontweight='bold')
for j, (sec, lab) in enumerate((('17', 'October 2019'), ('57', 'October 2022'), ('84', 'October 2024'))):
    t = np.array([float(q['time']) for q in T if q['sector'] == sec]); y = np.array([float(q['flux']) for q in T if q['sector'] == sec]); t = t - t.mean(); y = y - y.mean(); F = np.arange(2.82, 3.12, .001); A = 2 * abs(np.exp(-2j * np.pi * np.outer(F, t)) @ y) / len(t)
    b = fig.add_axes([.06 + .318 * j, .062, .28, .195]); b.axvline(1 / .33428, color=BLUE, lw=7, alpha=.35); b.axvline(1 / .3400, color=ORANGE, lw=7, alpha=.35); b.plot(F, A, color=INK, lw=2.2); b.set_ylim(0, 2.45); b.set_yticks([]); b.set_xlim(2.82, 3.12); b.set_xticks([2.9, 3.0, 3.1]); b.set_title(lab, fontsize=16, loc='left'); b.spines['left'].set_visible(False)
    b.plot([1 / .33428], [2.32], 's', color=BLUE, ms=10, clip_on=False); b.plot([1 / .3400], [2.32], 'o', color=ORANGE, ms=10, clip_on=False)
    if j == 1: b.set_xlabel('beats per day')
out = sys.argv[1]; fig.savefig(out + '.png', dpi=125); Image.open(out + '.png').convert('RGB').save(out, 'WEBP', quality=88); os.replace(out + '.png', os.path.join(os.path.dirname(out), 'preview.png')); print(os.path.getsize(out))
