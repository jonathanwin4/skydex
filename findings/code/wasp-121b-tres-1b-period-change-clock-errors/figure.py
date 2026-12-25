"""Draws the four-panel figure from the csv files next to this script."""
import csv, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D = os.path.dirname(os.path.abspath(__file__)) + '/'; DAY = 86400.
rd = lambda f: list(csv.DictReader(open(D + f)))
INK, INK2, GRID, BLUE, ORANGE, GREY = '#191919', '#666666', '#e6e6e6', '#257de0', '#f47230', '#a9a9a9'
def off(jd): return (32 if jd < 2453736.5 else 33 if jd < 2454832.5 else 34) + 32.184
def qfit(E, y, s, d):
    A = np.vander(E / 1000, d + 1, increasing=True); w = 1 / s ** 2; return np.linalg.solve((A * w[:, None]).T @ A, (A * w[:, None]).T @ y)
yr = lambda jd: 2000 + (jd - 2451544.5) / 365.25
plt.rcParams['font.family'] = 'DejaVu Sans'; fig, ax = plt.subplots(4, 1, figsize=(8.4, 12.7), dpi=130)
def dress(a, title, note, ylim):
    a.set_ylim(*ylim); a.set_title(title, loc='left', fontsize=11.5, color=INK, fontweight='bold', pad=20); a.text(0, 1.025, note, transform=a.transAxes, fontsize=9.6, color=INK2)
    a.set_ylabel('Transit early (−) or late (+), seconds', fontsize=8.8, color=INK2); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True); a.tick_params(colors=INK2, labelsize=9)
    for k in ('top', 'right'): a.spines[k].set_visible(False)
    for k in ('left', 'bottom'): a.spines[k].set_color('#cfcfcf')
def panel(a, E, y, s, bad, y_fix, P, T0, title, note, ylim, other=None):
    ref = qfit(E, y_fix, s, 1); L = lambda e: ref[0] + ref[1] * e / 1000; X = yr(T0 + P * E); g = ~bad
    a.axhline(0, color=INK2, lw=.8)
    a.errorbar(X[g], y[g] - L(E[g]), s[g], fmt='o', ms=3.6, color=GREY, ecolor='#d4d4d4', elinewidth=.8, mec='white', mew=.4, zorder=2, label='Other published times')
    e = np.linspace(E.min(), E.max(), 300); c = np.vander(e / 1000, 3, increasing=True)
    a.plot(yr(T0 + P * e), c @ qfit(E, y, s, 2) - L(e), color=ORANGE, lw=2, zorder=3); a.plot(yr(T0 + P * e), c @ qfit(E, y_fix, s, 2) - L(e), color=BLUE, lw=2, zorder=3)
    a.errorbar(X[bad], y[bad] - L(E[bad]), s[bad], fmt='o', ms=7, color=ORANGE, mec='white', mew=1, elinewidth=1.4, zorder=5, label='Suspect time, as used')
    a.errorbar(X[bad], y_fix[bad] - L(E[bad]), s[bad], fmt='s', ms=6.5, color=BLUE, mec='white', mew=1, elinewidth=1.4, zorder=6, label='Same time, clock corrected')
    if other: a.errorbar(yr(T0 + P * other[0]), other[1] - L(other[0]), other[2], fmt='D', ms=11, color=INK, mfc='none', mew=1.6, elinewidth=1.4, zorder=7, label='Same transits, measured by other teams')
    dress(a, title, note, ylim)
# top panel: HST/WFC3, TESS and JWST only, fitted with a period that may change and run back to the 2013 epoch (error treatment as in analyze.py section 7)
q = rd('independent_checks.csv'); pick = lambda k: (np.array([float(r['bjd_tdb']) for r in q if r['set'] == k]), np.array([(float(r['err_plus_d']) + float(r['err_minus_d'])) / 2 for r in q if r['set'] == k]) * DAY)
P, T0 = 1.274924762, 2458661.563783; t = rd('tess_sector_times.csv'); (Th, sh), (Tj, sj) = pick('HST WFC3'), pick('JWST'); Tt = np.array([float(r['bjd_tdb']) for r in t]); st = np.array([float(r['err_d']) for r in t]) * DAY
T = np.r_[Tt, Th, Tj]; s = np.r_[st * 1.26, np.hypot(sh, 5), np.hypot(sj, 5)]; E = np.round((T - T0) / P); y = (T - T0 - P * E) * DAY; ref = qfit(E, y, s, 1); L = lambda e: ref[0] + ref[1] * e / 1000; a = ax[0]
e13 = round((2456635.70832 - T0) / P); e = np.linspace(e13 - 25, E.max(), 300); c = np.vander(e / 1000, 3, increasing=True); A = np.vander(E / 1000, 3, increasing=True); C = np.linalg.inv((A / s[:, None] ** 2).T @ A); best = c @ qfit(E, y, s, 2) - L(e); sd = np.einsum('ij,jk,ik->i', c, C, c) ** .5
kq = 13.9 / (2 / 1e6 / P * 365.25 * DAY * 1e3) * DAY; n = len(Tt); lin = qfit(E[:n], y[:n] - kq * (E[:n] / 1000) ** 2, st, 1)
a.axhline(0, color=INK2, lw=.8); a.fill_between(yr(T0 + P * e), best - sd, best + sd, color=BLUE, alpha=.16, lw=0, zorder=1); a.plot(yr(T0 + P * e), best, color=BLUE, lw=2, zorder=3); a.plot(yr(T0 + P * e), c @ np.r_[lin, kq] - L(e), color=ORANGE, lw=2, zorder=3)
for i, w_, mk, ms in ((slice(0, n), 'TESS', 'o', 6), (slice(n, n + len(Th)), 'Hubble', '^', 7.5), (slice(n + len(Th), None), 'JWST', '*', 11)): a.errorbar(yr(T[i]), (y - L(E))[i], s[i], fmt=mk, ms=ms, color=INK, mec='white', mew=.8, elinewidth=1.2, zorder=4, label=w_)
a.legend(loc='upper right', ncol=3, frameon=False, fontsize=10, labelcolor=INK, columnspacing=1.6, handletextpad=.3)
for tt, col, mk in ((2456635.70909, ORANGE, 'o'), (2456635.70832, BLUE, 's')): a.errorbar(yr(tt), (tt - T0 - P * e13) * DAY - L(e13), 9.5, fmt=mk, ms=7, color=col, mec='white', mew=1, elinewidth=1.4, zorder=6)
a.text(2016.5, 77, 'Published growth of 13.9 ms/yr, tied to the TESS times', fontsize=9.4, color=INK); dress(a, 'WASP-121 b, fit to Hubble, TESS and JWST only', 'Period change −0.3 ± 1.9 ms/yr, using neither the 2013 time nor any ground-based clock', (-45, 168))
r = [q for q in rd('adams2024_table5_rows.csv') if q['planet'] == 'WASP-121b']; P, T0 = 1.27492474, 2459223.80556
E = np.array([int(q['epoch']) for q in r]) * 1.; y = (np.array([float(q['t_mid']) for q in r]) - T0 - P * E) * DAY; s = np.array([float(q['err_d']) for q in r]) * DAY
bad = E == E.min(); f = y.copy(); f[bad] += (2456635.70832 - 2456635.70909) * DAY
# nine 2013-14 transits re-fitted by Maciejewski 2022, drawn as their weighted mean; JWST transit re-measured by Wu et al. 2026
q = rd('independent_checks.csv'); T9 = np.array([float(r['bjd_tdb']) for r in q if r['set'] == '2013-14 transits']); w9 = np.array([2 / (float(r['err_plus_d']) + float(r['err_minus_d'])) for r in q if r['set'] == '2013-14 transits']) ** 2
E9 = np.round((T9 - T0) / P); mean = lambda v: (v * w9).sum() / w9.sum(); nine = (mean(E9), mean(T9 - T0 - P * E9) * DAY, w9.sum() ** -.5 * DAY)
panel(ax[1], E, y, s, bad, f, P, T0, 'WASP-121 b, times used by Adams et al. 2024', 'Period change +13.9 ± 3.3 ms/yr as used, +3.7 ± 3.1 with the 2013 time as first printed', (-190, 190), nine)
k = rd('kutluay2026_fig7_wasp121_digitised.csv'); P, T0 = 1.274924994, 2458119.720610
E = np.array([int(q['epoch']) for q in k]) * 1.; y = np.array([float(q['o_minus_c_s']) for q in k]); s = np.array([float(q['err_s']) for q in k]); bad = np.array([q['kind'] == 'literature' for q in k]) & (E == 1667); f = y.copy(); f[bad] -= 89.7
wu = float([r for r in q if r['set'] == 'JWST'][1]['bjd_tdb']); wu = (1667., (wu - T0 - P * 1667) * DAY, 1.2)
panel(ax[2], E, y, s, bad, f, P, T0, 'WASP-121 b, times plotted by Kutluay et al. 2026', 'Period change +18.3 ± 4.1 ms/yr as plotted (15.1 printed), +4.3 ± 1.6 with two JWST times as first printed', (-125, 145), wu)
r = [q for q in rd('adams2024_table5_rows.csv') if q['planet'] == 'TrES-1b']; P, T0 = 3.03006986, 2457868.26528
E = np.array([int(q['epoch']) for q in r]) * 1.; T = np.array([float(q['t_mid']) for q in r]); y = (T - T0 - P * E) * DAY; s = np.array([float(q['err_d']) for q in r]) * DAY
bad = np.array([any(z in q['source'] for z in ('2004ApJ', '2005ApJ', '2007ApJ...657', '2007PASJ')) for q in r]); f = y.copy(); f[bad] += np.array([off(t) for t in T[bad]])
panel(ax[3], E, y, s, bad, f, P, T0, 'TrES-1 b, times used by Adams et al. 2024', 'Period change −16.5 ± 4.9 ms/yr as used, −8.0 ± 4.5 with 21 early times moved from UTC to TDB', (-330, 330))
ax[3].set_xticks(range(2004, 2024, 3)); ax[0].set_xticks(range(2014, 2028, 2)); h, l = ax[1].get_legend_handles_labels(); fig.legend(h, l, loc='upper center', ncol=2, columnspacing=3, frameon=False, fontsize=10, labelcolor=INK, bbox_to_anchor=(.5, .998))
fig.text(.5, .006, 'Zero line: best constant period, from the corrected times. Curves: best-fitting changing period, orange as used, blue corrected.\nTop panel: only the black points are fitted. The blue band is the 1σ range of that fit, run back to 2013.', ha='center', fontsize=8.8, color=INK2, linespacing=1.5)
fig.tight_layout(rect=(0, .03, 1, .958), h_pad=1.6); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'figure.png')
