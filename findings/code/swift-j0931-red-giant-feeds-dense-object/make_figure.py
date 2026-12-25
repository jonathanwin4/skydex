"""Draws the figure from the tables of this folder.   python3 make_figure.py out.webp   (numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf-8'))); BLUE, ORANGE, INK, GREY, PALE = '#2a78d6', '#eb6834', '#191919', '#5f6368', '#c3c8cd'
plt.rcParams.update({'font.size': 16, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#9aa0a6', 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': GREY, 'ytick.color': GREY})
fig = plt.figure(figsize=(8, 13)); head = lambda y, a, b: (fig.text(.02, y, a, fontsize=20, fontweight='bold'), fig.text(.02, y - .021, b, fontsize=15.5, color=GREY))
# 1. where the X-rays come from
head(.976, 'The X-rays point to the red giant', 'Swift and eROSITA positions; scale in arcseconds, north up, east left')
S = {r['star']: r for r in rd('stars.csv')}; X = rd('xray.csv'); ra, de = float(S['giant']['ra']), float(S['giant']['dec']); xy = lambda r: ((float(r['ra']) - ra) * np.cos(np.radians(de)) * 3600, (float(r['dec']) - de) * 3600)
a = fig.add_axes([.03, .70, .50, .245]); a.set_aspect('equal'); a.set_xlim(6.2, -6.2); a.set_ylim(-4.6, 5.9); a.set_xticks([-5, 0, 5]); a.set_yticks([]); a.spines['left'].set_visible(False)
s = next(r for r in X if r['telescope'] == 'Swift XRT'); e = next(r for r in X if r['telescope'] == 'eROSITA'); n = xy(S['neighbour'])
a.plot(0, 0, 'o', ms=34, color='#f3b9a0', mec=ORANGE, mew=1.5, zorder=1); a.plot(*n, 'o', ms=10, color=PALE, mec=GREY, mew=1.2, zorder=1); a.add_patch(plt.Circle(xy(s), float(s['position_error_arcsec']), fill=False, color=BLUE, lw=2.4, zorder=3)); a.plot(*xy(s), '+', color=BLUE, ms=16, mew=2.6, zorder=4); a.plot(*xy(e), 'x', color=INK, ms=12, mew=2.6, zorder=4)
k = fig.add_axes([.56, .715, .43, .22]); k.axis('off'); k.set_xlim(0, 1); k.set_ylim(0, 1)
for y, m, t in ((.90, dict(marker='o', ms=20, color='#f3b9a0', mec=ORANGE, mew=1.5), 'red giant'), (.66, dict(marker='+', ms=16, color=BLUE, mew=2.6), 'Swift, with circle of\n90 percent certainty'), (.38, dict(marker='x', ms=12, color=INK, mew=2.6), 'eROSITA'), (.14, dict(marker='o', ms=10, color=PALE, mec=GREY, mew=1.2), 'faint star nearby')): k.plot([.07], [y], ls='', **m); k.text(.17, y, t, fontsize=16.5, va='center')
# 2. helium
head(.640, 'Its wind glows in helium', 'VLT, 2 May 2021. Grey: 27 ordinary red giants at the same line')
b = fig.add_axes([.105, .395, .87, .205]); C = 299792.458; HE = 10830.3
def shape(w, f): q = ((w >= 10800) & (w <= 10818)) | ((w >= 10842) & (w <= 10862)); return f / np.polyval(np.polyfit(w[q], f[q], 1), w)
T = rd('giants_helium.csv'); w = np.array([float(r['wavelength_air_rest']) for r in T]); v = (w / HE - 1) * C
for name in T[0]:
    if name not in ('wavelength_air_rest', 'SWIFT_J0931'): b.plot(v, shape(w, np.array([float(r[name]) for r in T])), color=PALE, lw=1.2, zorder=1)
b.plot(v, shape(w, np.array([float(r['SWIFT_J0931']) for r in T])), '--', color=BLUE, lw=2.4, zorder=3)
R = rd('spectrum_helium.csv'); w = np.array([float(r['wavelength_air_observed']) for r in R]) / (1 + (109.76 + 10.64) / C); b.step((w / HE - 1) * C, shape(w, np.array([float(r['flux_1e-14']) for r in R])), where='mid', color=BLUE, lw=2.8, zorder=4)
b.set_xlim(-420, 420); b.set_ylim(.42, 1.8); b.set_yticks([.5, 1, 1.5]); b.set_xlabel('speed against the giant (km/s)'); b.set_ylabel('light / giant alone'); b.text(60, 1.62, 'SWIFT J0931.5-5105', fontsize=16); b.text(60, 1.27, 'the same, blurred like\nthe grey ones (dashed)', fontsize=14.5, color=GREY, va='center'); b.text(-85, .56, 'gas coming\ntowards us', fontsize=15, ha='right', va='center')
# 3. power
head(.312, 'Its X-ray power leaves the companion open', 'Swift BAT, 14 to 195 keV, in units of 10³³ erg per second')
c = fig.add_axes([.30, .035, .675, .24]); power = lambda f, d: 4 * np.pi * (d * 3.0857e21) ** 2 * f * 1e-12 / 1e33; bat = next(r for r in X if r['telescope'] == 'Swift BAT'); p, q = float(S['giant']['parallax_mas']) + .0687, float(S['giant']['parallax_error']); Z = [tuple(power(float(bat[k]) * 1e12, d) for k, d in (('flux', 1 / p), ('flux_low', 1 / (p + q)), ('flux_high', 1 / (p - q)))) + ('SWIFT J0931', 'open')]
Z += [(power(float(r['bat_flux_1e-12']), float(r['distance_kpc'])), power(float(r['flux_low']), float(r['distance_low'])), power(float(r['flux_high']), float(r['distance_high'])), r['name'].replace('IGR J16194-2810', 'IGR J16194'), r['companion']) for r in rd('systems.csv')]; Z.sort()
for i, (m, lo, hi, name, kind) in enumerate(Z): col, mk = {'white dwarf': (BLUE, 'o'), 'neutron star': (ORANGE, 's'), 'open': (INK, 'D')}[kind]; c.plot([lo, hi], [i, i], color=col, lw=2.4); c.plot(m, i, mk, color=col, ms=11, mec='white', mew=1.2); c.text(.052, i, name, ha='right', va='center', fontsize=15.5, fontweight='bold' if kind == 'open' else 'normal')
c.set_xscale('log'); c.set_xlim(.06, 2.5e4); c.set_ylim(-.6, len(Z) - .4); c.set_yticks([]); c.spines['left'].set_visible(False); c.grid(axis='x', color='#e8eaed', lw=1); c.set_axisbelow(True); c.set_xticks([.1, 1, 10, 100, 1000, 10000]); c.set_xticklabels(['0.1', '1', '10', '100', '1,000', '10,000']); c.minorticks_off()
for y, col, mk, t in ((1.9, BLUE, 'o', 'white dwarf'), (.9, ORANGE, 's', 'neutron star')): c.plot([420], [y], mk, color=col, ms=11, mec='white', mew=1.2); c.text(700, y, t, va='center', fontsize=15.5)
out = sys.argv[1]; fig.savefig(out + '.png', dpi=125); Image.open(out + '.png').convert('RGB').save(out, 'WEBP', quality=88); print(os.path.getsize(out), Image.open(out).size)
