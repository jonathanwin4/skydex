"""Draws the figure from seasons.csv, trio.csv and ztf.csv.   python3 make_figure.py out.webp   (numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); BLUE, ORANGE, INK, GREY = '#2a78d6', '#eb6834', '#191919', '#5f6368'
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(8, 11.6)); S = rd('seasons.csv')
fig.text(.02, .972, 'Quiet, loud, quiet, loud: 21 years of one star', fontsize=20, fontweight='bold')
fig.text(.02, .946, 'Strength of the two beats (full height of the wave, in mag)', fontsize=16, color=GREY)
a = fig.add_axes([.095, .585, .88, .305]); a.set_axisbelow(True); a.grid(axis='y', color='#e8eaed', lw=1)
for x, c, n in ((2005.2, ORANGE, 'loud beat, 0.5228 days'), (2014.9, BLUE, 'quiet beat, 0.5197 days')): a.plot([x], [1.26], 'o', color=c, ms=12, clip_on=False); a.text(x + .45, 1.26, n, fontsize=16.5, va='center')
M = {'catalina': 'o', 'ptf': 'P', 'ps1': 'D', 'gaia_dr4': 'v', 'atlas': '^', 'ztf': 's'}; N = {'catalina': 'Catalina', 'ptf': 'PTF', 'ps1': 'Pan-STARRS', 'gaia_dr4': 'Gaia', 'atlas': 'ATLAS', 'ztf': 'ZTF'}
for k, c in (('quiet', BLUE), ('loud', ORANGE)):
    for r in S: a.errorbar(float(r['mean_year']), float(r[k]), float(r[k + '_err']), fmt=M[r['telescope']], color=c, ms=10 if r['telescope'] != 'ztf' else 9, mec='white', mew=1.2, elinewidth=1.8, zorder=3 if k == 'quiet' else 4)
    r = sorted((float(r['mean_year']), float(r[k])) for r in S if r['telescope'] == 'atlas'); a.plot(*zip(*r), color=c, lw=1.6, alpha=.45, zorder=1)
for x0, x1, t in ((2005, 2008.55, 'quiet'), (2008.65, 2013.85, 'loud'), (2015.6, 2019.1, 'quiet'), (2019.2, 2027, 'loud')): a.axvspan(x0, x1, color='#dfeaf8' if t == 'quiet' else '#fdeee6', lw=0, zorder=0); a.text((x0 + x1) / 2, 1.115, t, ha='center', va='center', fontsize=17, fontweight='bold', color=BLUE if t == 'quiet' else ORANGE)
a.set_xlim(2005, 2027); a.set_ylim(0, 1.17); a.set_yticks([0, .2, .4, .6, .8, 1]); a.set_xticks(range(2006, 2027, 4))
L = fig.add_axes([.0, .52, 1, .03]); L.axis('off'); L.set_xlim(0, 1); L.set_ylim(0, 1); x = .03
for t, w in (('catalina', .165), ('ptf', .105), ('ps1', .215), ('gaia_dr4', .12), ('atlas', .14), ('ztf', .1)): L.plot([x], [.5], M[t], color=GREY, ms=10); L.text(x + .02, .5, N[t], fontsize=15, va='center', color=GREY); x += w
fig.text(.02, .484, 'The pulse in each state (ZTF, green light)', fontsize=18, fontweight='bold')
Z = rd('ztf.csv'); g = [(float(r['time']), float(r['mag'])) for r in Z if r['series'] == 'zg544']; year = lambda t: 2000 + (t - 51544.5) / 365.25; T = {(r['telescope'], r['start']): r for r in S}
for j, (s, lab, k, c) in enumerate((('2018.15', '2018, quiet', 'quiet_period', BLUE), ('2020.15', '2020, loud', 'loud_period', ORANGE))):
    P = float(T['ztf', s][k]); q = np.array([v for v in g if float(s) <= year(v[0]) < float(s) + 1]); b = fig.add_axes([.095 + .455 * j, .305, .425, .148]); ph = q[:, 0] / P % 1; u = np.linspace(0, 1, 200); X = lambda z: np.stack([np.ones(len(z))] + [f(2 * np.pi * i * z) for i in (1, 2, 3) for f in (np.cos, np.sin)], 1); m = X(u) @ np.linalg.lstsq(X(ph), q[:, 1], rcond=None)[0]; ph = (ph - u[np.argmin(m)] + .35) % 1
    b.plot(np.r_[ph, ph + 1], np.r_[q[:, 1], q[:, 1]], 'o', color=c, ms=6.5, alpha=.6, mec='none'); b.set_ylim(17.95, 16.1); b.set_xlim(0, 2); b.set_yticks([16.5, 17, 17.5]); b.set_xticks([0, 1, 2]); b.set_title(lab, fontsize=16, loc='left', fontweight='bold', color=c, pad=3); b.set_xlabel('beats', labelpad=1)
    if j: b.set_yticklabels([])
fig.text(.02, .222, 'Waves near two per day in each state', fontsize=18, fontweight='bold'); R = {(r['telescopes'], r['start']): r for r in rd('trio.csv')}
for j, (key, lab) in enumerate(((('atlas', '2016.15'), '2016 to 2018, quiet'), (('atlas+ztf', '2020.15'), '2020, loud'))):
    r = R[key]; b = fig.add_axes([.095 + .455 * j, .055, .425, .13])
    for k, c in (('third', '#8a8f98'), ('loud', ORANGE), ('quiet', BLUE)): f, h = float(r[k + '_freq']), float(r[k]); noise = h < 3 * float(r[k + '_err']); b.bar(f, h, .0009, color='white' if noise else c, edgecolor=c, lw=1.5); b.text(f, h + .04, 'noise' if noise else '%.2f' % h, ha='center', fontsize=15)
    b.set_ylim(0, 1.2); b.set_xlim(1.897, 1.931); b.set_yticks([0, .5, 1]); b.set_xticks([1.90, 1.91, 1.92, 1.93]); b.set_xlabel('beats per day', labelpad=2); b.set_title(lab, fontsize=16, loc='left', fontweight='bold', color=(BLUE, ORANGE)[j], pad=3)
    if j: b.set_yticklabels([])
out = sys.argv[1]; fig.savefig(out + '.png', dpi=125); Image.open(out + '.png').convert('RGB').save(out, 'WEBP', quality=88); os.replace(out + '.png', os.path.join(os.path.dirname(out), 'preview.png')); print(os.path.getsize(out))
