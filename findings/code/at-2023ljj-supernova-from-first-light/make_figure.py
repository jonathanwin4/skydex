"""Draws the figure from the tables in this folder (needs numpy, matplotlib, pillow). Usage: python3 make_figure.py OUT.webp"""
import csv, os, sys
from datetime import datetime, timedelta
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.dates as md
import matplotlib.pyplot as plt

D = os.path.dirname(os.path.abspath(__file__))
def tab(n): return list(csv.DictReader(open(os.path.join(D, n))))
def col(r, *k): return [np.array([float(x[c]) for x in r]) for c in k]
def day(b): return [datetime(2023, 6, 15) + timedelta(days=float(x) - 3110.5) for x in np.atleast_1d(b)]


UJY = 3631e6 * 10 ** (-.4 * (20.51 + .36))                 # microjansky for 1 electron per second in TESS (magnitude 20.51, Vega to AB 0.36)
ink, soft = '#191919', '#666666'; blue, orange, aqua = '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.size': 15, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#bbbbbb', 'xtick.color': soft, 'ytick.color': soft, 'axes.spines.top': False, 'axes.spines.right': False})
fig, (a, b) = plt.subplots(2, 1, figsize=(8.6, 11.2), height_ratios=[1.12, 1], constrained_layout=True)

h, s7, n, m = tab('tess_halfday.csv'), tab('tess_sector67.csv'), tab('atlas_nights.csv'), tab('template_curves.csv')
t, f, e = col(h, 'btjd', 'flux_e_s', 'err_e_s'); t7, f7, e7, sky = col(s7, 'btjd', 'flux_joined_e_s', 'err_e_s', 'sky_above_quiet_e_s_px')
tm, mt, mo, mc = col(m, 'btjd', 'normal_Ia_TESS_e_s', 'normal_Ia_ATLAS_o_uJy', 'normal_Ia_ATLAS_c_uJy')
for y, c in ((mt * UJY, blue), (mo, orange), (mc, aqua)): a.plot(day(tm), y, color=c, lw=2, alpha=.45, zorder=1)
g = sky < 30
a.errorbar(day(np.r_[t, t7[g]]), np.r_[f, f7[g]] * UJY, np.r_[e, e7[g]] * UJY, fmt='o', ms=6.5, color=blue, mec='white', mew=.7, elinewidth=1, label='TESS, red', zorder=3)
for k, c, mk, l in (('o', orange, 's', 'ATLAS, orange'), ('c', aqua, '^', 'ATLAS, blue-green')):
    r = [x for x in n if x['filter'] == k and float(x['err_uJy']) < 60]; q, y, z = col(r, 'mjd_utc', 'flux_uJy', 'err_uJy'); a.errorbar(day(q - 56999.5), y, z, fmt=mk, ms=9, color=c, mec='white', mew=.9, elinewidth=1.4, label=l, zorder=4)
a.axhline(0, color='#cccccc', lw=1, zorder=0); a.axvline(day(3117.55)[0], color=ink, lw=1.4, ls='--', zorder=2)
a.text(day(3116.7)[0], 1010, 'discovery,\n22 June', ha='right', va='top', color=ink, fontsize=14)
a.annotate('level for a week', xy=(day(3144.3)[0], 640), xytext=(day(3150)[0], 800), color=ink, fontsize=14, ha='left', arrowprops=dict(arrowstyle='-', color=soft, lw=1))
a.set_xlim(day(3096.5)[0], day(3182)[0]); a.set_ylim(-60, 1080); a.set_ylabel('brightness (microjansky)', color=soft); a.xaxis.set_major_locator(md.MonthLocator()); a.xaxis.set_major_formatter(lambda x, p: md.num2date(x).strftime('%-d %B'))
a.xaxis.set_minor_locator(md.DayLocator(bymonthday=(8, 15, 22))); a.legend(frameon=False, loc='upper right', labelcolor=ink, fontsize=14, handletextpad=.3, borderaxespad=0)
a.set_title('The whole supernova; lines: a normal Type Ia', loc='left', fontsize=17, fontweight='bold', color=ink)

pk = 58.3; T0, N = 3107.5, 2.1; k = (t > 3100) & (t < 3115.1); x = np.clip(t - T0, 0, None) ** N; A = (x[k] * f[k] / e[k] ** 2).sum() / (x[k] ** 2 / e[k] ** 2).sum(); u = np.linspace(3102, 3114, 300)
b.axvspan(*[day(v)[0] for v in (3104.7, 3111.9)], color='#f1f1f1', lw=0, zorder=0); b.axvspan(*[day(v)[0] for v in (3106.3, 3108.4)], ymin=0, ymax=1, color='#ffd9c4', lw=0, zorder=1)
b.plot(day(u), 100 / pk * A * np.clip(u - T0, 0, None) ** N, color=ink, lw=2, zorder=2)
b.errorbar(day(t), 100 * f / pk, 100 * e / pk, fmt='o', ms=8, color=blue, mec='white', mew=.9, elinewidth=1.6, zorder=3)
b.axhline(0, color='#cccccc', lw=1, zorder=0); b.set_xlim(day(3101.6)[0], day(3113.9)[0]); b.set_ylim(-7, 40); b.set_ylabel('TESS, % of the peak', color=soft)
b.text(day(3107.35)[0], 38.6, 'first light:\n12 June,\n± 1.2 days', ha='center', va='top', color=ink, fontsize=14); b.text(day(3111.8)[0], -5.6, 'grey: strong stray light', ha='right', color=soft, fontsize=13)
b.annotate('from 15 June on brighter\nthan all 181 empty places', xy=(day(3110.72)[0], 9.8), xytext=(day(3108.5)[0], 30), color=ink, fontsize=13, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=soft, lw=1))
b.xaxis.set_major_locator(md.DayLocator(interval=2)); b.xaxis.set_major_formatter(lambda x, p: md.num2date(x).strftime('%-d June')); b.set_title('The first days, as TESS saw them', loc='left', fontsize=17, fontweight='bold', color=ink)
for q in (a, b): q.grid(axis='y', color='#ececec', lw=.9); q.set_axisbelow(True)
png = sys.argv[1] + '.png'; fig.savefig(png, dpi=115, facecolor='white')
from PIL import Image
Image.open(png).convert('RGB').save(sys.argv[1], 'WEBP', quality=84, method=6)
