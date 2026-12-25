"""Draws the figure from the tables in this folder (matplotlib, numpy, Pillow).  python3 make_figure.py out.webp"""
import csv, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
import verify as v
HERE = os.path.dirname(os.path.abspath(__file__)); B, O, G = '#1f5fa8', '#cc5216', '#6b6b6b'
plt.rcParams.update({'font.size': 17, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 1.2})
rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n)))); f = lambda r, k: float(r[k])
fig = plt.figure(figsize=(9, 12.2)); gs = fig.add_gridspec(2, 1, height_ratios=(1, 1.25), hspace=.24, left=.115, right=.975, top=.895, bottom=.068); top = gs[0].subgridspec(1, 2, wspace=.08); low = gs[1].subgridspec(1, 2, wspace=.05, width_ratios=(1, 1.75))
fig.suptitle('LINEAR 3791103: one beat fades, another takes over', fontsize=19.5, fontweight='bold', x=.53, y=.985)
ax0 = None
for i, (name, a, b, fl, least, P, h, col, ti) in enumerate((('harvard.csv', 1925, 1955, .15, 5, v.SLOW, 3, B, 'Harvard plates, 1925-1955\nslow beat, every 10.7 hours'), ('catalina.csv', 2012, 2018, .03, 1, v.FAST, 4, O, 'Catalina, 2012-2016\nfast beat, every 7.9 hours'))):
    ax = fig.add_subplot(top[i], sharey=ax0); ax0 = ax0 or ax; t, y, w, _ = v.season(name, a, b, fl, least=least); F = [1 / P + (i - 60) * .03 / (max(t) - min(t)) for i in range(121)]; q = v.search(t, y, w, F, v.waves(t, [])); P = 1 / F[q.index(max(q))]; print(name, 'folded at %.5f d' % P); X = v.waves(t, [(1 / P, h)]); c = v.lsq(X, y, w); g = np.linspace(0, P, 200); m = np.array(v.model(v.waves(list(g), [(1 / P, h)]), c)); p0 = g[m.argmin()]; ph = ((np.array(t) - p0) / P + .3) % 1; y = np.array(y) - c[0]
    for k in (0, 1): ax.plot(ph + k, y, 'o', ms=4.2, color=col, alpha=.45, mew=0)
    q = np.linspace(0, 2, 400); ax.plot(q, np.array(v.model(v.waves(list((q - .3) * P + p0), [(1 / P, h)]), c)) - c[0], color='k', lw=2); ax.set_title(ti, fontsize=16, color=col, fontweight='bold'); ax.set_xlim(0, 2); ax.set_ylim(1.05, -1.05); ax.set_xticks((0, 1, 2)); ax.set_xlabel('beats')
    if i: ax.tick_params(labelleft=False)
    else: ax.set_ylabel('magnitude (brighter is up)')
S = rd('swings.csv'); T = rd('pulses_tess.csv'); pts = []
for r in S:
    if r['years'] == '1925-1955': continue
    for k, col in (('slow', B), ('fast', O)): pts.append((f(r, 'year'), f(r, k), f(r, k + '_err'), f(r, k) > f(r, k + '_noise95'), col))
for r in T: pts.append((f(r, 'year'), f(r, 'fast_swing'), .005, True, O)); pts.append((f(r, 'year'), f(r, 'slow_swing'), f(r, 'ratio_err') * f(r, 'fast_swing'), f(r, 'sector') > 23, B))
al, ar = fig.add_subplot(low[0]), fig.add_subplot(low[1])
for ax, lim, tk in ((al, (1922, 1989), (1930, 1950, 1970)), (ar, (2004, 2027), (2005, 2010, 2015, 2020, 2025))):
    for x, y, e, ok, col in pts:
        if lim[0] < x < lim[1]: ax.errorbar(x + (.12 if col == O and x > 2000 else .8 if col == O else 0), y, e, fmt='o', ms=11, color=col, mfc=col if ok else 'white', mew=2, lw=2.2, zorder=3)
    ax.set_xlim(*lim); ax.set_xticks(tk); ax.set_ylim(-.03, 1.18); ax.grid(axis='y', color='#dddddd', lw=1); ax.set_axisbelow(True)
al.set_ylabel('swing of each beat (magnitudes)'); ar.tick_params(labelleft=False, left=False); ar.spines['left'].set_visible(False)
al.errorbar(1976.5, .58, xerr=[[11], [9]], color=B, lw=2.4); al.annotate('', (1976.5, .43), (1976.5, .585), arrowprops=dict(arrowstyle='-|>', color=B, lw=2.4)); al.text(1976, .605, 'at most\n0.6', ha='center', va='bottom', color=B, fontsize=14.5)
al.text(1955, 1.1, 'Harvard plates\n(blue light)', ha='center', va='center', color=G, fontsize=15)
ar.text(.5, .985, 'Catalina, PTF, Gaia, ZTF, TESS,\nASAS-3 (green to red light)', transform=ar.transAxes, ha='center', va='top', color=G, fontsize=15)
ar.text(2016.2, .47, 'fast beat', color=O, fontsize=20, fontweight='bold'); ar.text(2015.2, .1, 'slow beat', color=B, fontsize=20, fontweight='bold')
ar.plot([2013.3], [.80], 'o', ms=11, color=G); ar.text(2014.1, .80, 'measured', va='center', fontsize=15, color=G); ar.plot([2013.3], [.72], 'o', ms=11, mfc='white', mec=G, mew=2); ar.text(2014.1, .72, 'not above the noise', va='center', fontsize=15, color=G)
fig.text(.54, .014, 'year', ha='center', fontsize=17)
out = sys.argv[1]; tmp = os.path.splitext(out)[0] + '_tmp.png'; fig.savefig(tmp, dpi=135); Image.open(tmp).convert('RGB').save(out, 'WEBP', quality=88, method=6); print(os.path.getsize(out) // 1000, 'kB')
