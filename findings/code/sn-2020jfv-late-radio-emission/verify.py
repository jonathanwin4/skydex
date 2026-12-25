#!/usr/bin/env python3
"""Recompute the numbers in sn-2020jfv-late-radio-emission.md from the tables in this folder (standard library only).
Exit code 0 when every number agrees with measurements.json; --write rewrites that file."""
import csv, json, math, sys
from pathlib import Path
from statistics import mean, median, stdev, pstdev
H = Path(__file__).resolve().parent; rows = lambda n: list(csv.DictReader(open(H/n, newline=''))); I = json.load(open(H/'inputs.json')); out = {}
num = lambda s: float(s) if s not in ('', 'nan') else math.nan
wm = lambda v: (sum(f/e**2 for f, e in v)/sum(1/e**2 for f, e in v), sum(1/e**2 for f, e in v)**-.5)
RA, DE = I['supernova']['ra_deg'], I['supernova']['dec_deg']; CD = math.cos(math.radians(DE))

# 1. VLASS 3 GHz: 2017 and 2020 against 2023 and 2025
V = {r['epoch']: r for r in rows('vlass_light_curve.csv') if r['image'] == 'Quick Look'}; f = lambda e: (num(V[e]['flux_mjy']), num(V[e]['err_mjy'])); B = rows('vlass_blank_fits.csv')
for e in V: out[f'vlass_{e}_mjy'], out[f'vlass_{e}_err'] = f(e); out[f'vlass_{e}_day'] = num(V[e]['day'])
def comb(es, get): v = [(get(e), f(e)[1]) for e in es]; return wm(v)
b, a = comb(('1.1', '2.1'), lambda e: f(e)[0]), comb(('3.1', '4.1'), lambda e: f(e)[0]); out['vlass_before_mjy'], out['vlass_before_err'], out['vlass_after_mjy'], out['vlass_after_err'] = *b, *a; out['vlass_after_sigma'] = a[0]/a[1]
out['vlass_rise_mjy'], out['vlass_rise_err'] = a[0]-b[0], math.hypot(a[1], b[1]); out['vlass_rise_sigma'] = out['vlass_rise_mjy']/out['vlass_rise_err']
bl = [(comb(('3.1', '4.1'), lambda e: num(r[e.replace('.', '_')+'_ql']))[0], comb(('1.1', '2.1'), lambda e: num(r[e.replace('.', '_')+'_ql']))[0]) for r in B]; out['vlass_blank_positions'] = len(bl); out['vlass_blank_after_sd'], out['vlass_blank_after_max'] = pstdev(x for x, y in bl), max(x for x, y in bl); out['vlass_blank_rise_max'] = max(x-y for x, y in bl)
out['vlass_nucleus_after_mjy'] = comb(('3.1', '4.1'), lambda e: num(V[e]['nucleus_flux_mjy']))[0]
s = next(r for r in rows('vlass_light_curve.csv') if r['image'] == 'Single Epoch' and r['epoch'] == '3.1'); out['vlass_3.1_single_epoch_mjy'], out['vlass_3.1_single_epoch_err'] = num(s['flux_mjy']), num(s['err_mjy'])
T = [r for r in rows('vlass_field_sources.csv') if num(r['nearest_arcsec']) > 12 and num(r['residual_4.1'])/num(r['flux_4.1']) < .12]; out['vlass_field_sources'] = len(T)
for e in V: out[f'vlass_scale_{e}'] = median(num(r['flux_'+e])/median(num(r['flux_'+k]) for k in V) for r in T)
t = I['vlass_tile']; out['vlass_tile_chance_per_position'] = t['pixels_reaching_supernova_level']/t['pixels_searched']; out['vlass_tile_chance_all_supernovae'] = out['vlass_tile_chance_per_position']*t['supernovae_searched']; out['vlass_tile_chance_any_split'] = t['pixels_any_split']/t['pixels_searched']*t['supernovae_searched']

# 2. ASKAP: averages with the scatter of the same averages at 400 empty positions
A = rows('askap_light_curve.csv'); E = rows('askap_blank_fits.csv'); g = lambda r: (num(r['flux_mjy']), num(r['err_mjy'])); low, mid = [r for r in A if num(r['mhz']) < 1000], [r for r in A if r['mhz'] == '1367']; out['askap_images'], out['askap_low_images'] = len(A), len(low); out['askap_blank_positions'] = len(E); SPLIT = '2024-03-01'
def avg(S): return wm([g(r) for r in S])[0]
def bavg(S): w = [1/g(r)[1]**2 for r in S]; W = sum(w); return [sum(num(p['c'+r['cube']])*q for r, q in zip(S, w))/W for p in E]
lo = {'low_early': [r for r in low if r['date'] < SPLIT], 'low_late': [r for r in low if r['date'] > SPLIT], 'low_all': low, 'mid_early': [r for r in mid if r['date'] < SPLIT], 'mid_late': [r for r in mid if r['date'] > SPLIT], 'mid_2025aug': [r for r in mid if r['cube'] == '525030'], 'mid_winter': [r for r in mid if r['cube'] in ('555861', '558965')], 'low_late_without_2026mar': [r for r in low if r['date'] > SPLIT and r['date'] != '2026-03-31']}; Z = {}
for k, S in lo.items(): Z[k] = bavg(S); out[f'askap_{k}_images'] = len(S); out[f'askap_{k}_mjy'], out[f'askap_{k}_err'], out[f'askap_{k}_blank_max'] = avg(S), pstdev(Z[k]), max(Z[k])
out['askap_mid_2025aug_sigma'] = out['askap_mid_2025aug_mjy']/out['askap_mid_2025aug_err']; out['askap_low_late_sigma'] = out['askap_low_late_mjy']/out['askap_low_late_err']; out['askap_mid_late_sigma'] = out['askap_mid_late_mjy']/out['askap_mid_late_err']
h = I['vla_stripe82_1p4ghz']; out['vla_2007_2009_1p4ghz_mjy'], out['vla_2007_2009_1p4ghz_err'] = h['flux_mjy'], h['err_mjy']; out['askap_2025aug_minus_vla_sigma'] = (out['askap_mid_2025aug_mjy']-h['flux_mjy'])/math.hypot(out['askap_mid_2025aug_err'], h['err_mjy']); w = {r['cube']: num(r['flux_scale']) for r in mid}; out['askap_mid_flux_scale_min'], out['askap_mid_flux_scale_max'] = min(w.values()), max(w.values())
# common step of all bands at a given date, each band with its own level: weighted mean of the differences per band
BANDS = [low, mid]
def step(cut, get):
    d = []
    for S in BANDS:
        x, y = [r for r in S if r['date'] < cut], [r for r in S if r['date'] >= cut]
        if x and y: p, q = wm([(get(r), g(r)[1]) for r in x]), wm([(get(r), g(r)[1]) for r in y]); d.append((q[0]-p[0], math.hypot(q[1], p[1])))
    return wm(d) if d else (0., 1.)
own = lambda r: g(r)[0]; s = step(SPLIT, own); out['askap_step_mjy'], out['askap_step_err'] = s; out['askap_step_sigma'] = s[0]/s[1]
for n, S in (('low', low), ('mid', mid)): BANDS = [S]; out[f'askap_{n}_step_mjy'], out[f'askap_{n}_step_err'] = step(SPLIT, own)
BANDS = [low, mid]; dates = sorted(r['date'] for r in A)[3:-3]; best = lambda get: max((lambda q: q[0]/q[1])(step(c, get)) for c in dates); o = best(own); bb = [best(lambda r, p=p: num(p['c'+r['cube']])) for p in E]; out['askap_best_step_sigma_any_date'] = o; out['askap_blanks_reaching_it'] = sum(x >= o for x in bb)
BANDS = [[r for r in low if r['date'] != '2026-03-31'], mid]; s = step(SPLIT, own); out['askap_step_sigma_without_2026mar'] = s[0]/s[1]
L = lo['low_late']; m = avg(L); out['askap_low_late_chi2'], out['askap_low_late_dof'] = sum(((g(r)[0]-m)/g(r)[1])**2 for r in L), len(L)-1; x = next(r for r in low if r['date'] == '2026-03-31'); out['askap_2026mar_mjy'], out['askap_2026mar_err'] = g(x)
N = [r for r in rows('askap_neighbours.csv') if num(r['mhz']) < 1000]
for k in 'BCDFG': v = [num(r[k]) for r in N if num(r[k]) == num(r[k])]; out[f'field_source_{k}_mjy'], out[f'field_source_{k}_scatter'] = mean(v), stdev(v)/mean(v)

# 3. positions, arcsec east and north of the supernova
hc = [((p[0]-RA)*3600*CD, (p[1]-DE)*3600) for p in I['galaxy']['centre_positions'].values()]; he, hn = mean(p[0] for p in hc), mean(p[1] for p in hc); out['nucleus_e'], out['nucleus_n'] = he, hn; out['supernova_to_nucleus_arcsec'] = math.hypot(he, hn); X = []; TIE = .1
for e in ('3.1', '4.1'):
    q = [r for r in rows('vlass_field_sources.csv') if r['gaia_dr3']]; out['gaia_tie_sources'] = len(q); te, tn = [median(num(r[f'gaia_minus_radio_{k}_{e}']) for r in q) for k in 'en']; out[f'vlass_{e}_tie_e'], out[f'vlass_{e}_tie_n'] = te, tn; X.append((num(V[e]['free_e_arcsec'])+te, num(V[e]['centroid_err_e']), num(V[e]['free_n_arcsec'])+tn, num(V[e]['centroid_err_n'])))
ve, vn = wm([(x[0], x[1]) for x in X]), wm([(x[2], x[3]) for x in X]); SN = I['supernova']['error_arcsec']
P = [(num(r['e_arcsec']), num(r['n_arcsec']), num(r['mjy_per_beam'])) for r in rows('askap_1367_cutout.csv')]
def inv(maj, mn, pa, add=0.):
    s1, s2, t = (maj/2.35482)**2, (mn/2.35482)**2, math.radians(pa); a, b, c = s1*math.sin(t)**2+s2*math.cos(t)**2+add, (s1-s2)*math.sin(t)*math.cos(t), s1*math.cos(t)**2+s2*math.sin(t)**2+add; d = a*c-b*b; return c/d, -b/d, a/d, d
bm = I['askap_1367_beam']; J = inv(*bm); G = lambda J, e, n: math.exp(-.5*(J[0]*e*e+2*J[1]*e*n+J[2]*n*n)); U = [p for p in P if J[0]*p[0]**2+2*J[1]*p[0]*p[1]+J[2]*p[1]**2 < 2.35482**2]
def loss(e, n): g_ = [G(J, p[0]-e, p[1]-n) for p in U]; am = sum(x*p[2] for x, p in zip(g_, U))/sum(x*x for x in g_); return sum((p[2]-am*x)**2 for x, p in zip(g_, U)), am
c, st = (0., 0.), 1.
while st > .004: c, st = min(((c[0]+i*st, c[1]+j*st) for i in range(-3, 4) for j in range(-3, 4)), key=lambda q: loss(*q)[0]), st/2.2
ce = I['askap_1367_centroid_err']; out['askap_free_mjy'] = loss(*c)[1]
def D(e, n, se, sn, x, y, sx): d = math.hypot(e-x, n-y); s = math.sqrt(((e-x)**2*(se**2+sx**2)+(n-y)**2*(sn**2+sx**2)))/d; return d, s, math.sqrt((e-x)**2/(se**2+sx**2)+(n-y)**2/(sn**2+sx**2))
for k, e, se, n, sn in (('vlass', ve[0], math.hypot(ve[1], TIE), vn[0], math.hypot(vn[1], TIE)), ('askap', c[0], math.hypot(ce[0], TIE), c[1], math.hypot(ce[1], .18))):
    out[f'{k}_e'], out[f'{k}_e_err'], out[f'{k}_n'], out[f'{k}_n_err'] = e, se, n, sn; out[f'{k}_to_supernova_arcsec'], out[f'{k}_to_supernova_err'], out[f'{k}_to_supernova_sigma'] = D(e, n, se, sn, 0, 0, SN); out[f'{k}_to_nucleus_arcsec'], out[f'{k}_to_nucleus_err'], out[f'{k}_to_nucleus_sigma'] = D(e, n, se, sn, he, hn, .15)
K = rows('askap_1367_two_component_blanks.csv'); W_ = [p for p in P if math.hypot(p[0], p[1]) < 15.5]
for lab, fw in (('point', 0.), ('disc8', 8.)):             # supernova and galaxy fitted together
    J2 = inv(*bm, add=(fw/2.35482)**2); k = math.sqrt(J[3]/J2[3]); A1 = [(G(J, p[0], p[1]), k*G(J2, p[0]-he, p[1]-hn), p[2]) for p in W_]; aa, ab, bb_, az, bz = [sum(f_(q) for q in A1) for f_ in (lambda q: q[0]**2, lambda q: q[0]*q[1], lambda q: q[1]**2, lambda q: q[0]*q[2], lambda q: q[1]*q[2])]; d = aa*bb_-ab*ab
    out[f'askap_two_{lab}_supernova_mjy'], out[f'askap_two_{lab}_galaxy_mjy'] = (az*bb_-bz*ab)/d, (bz*aa-az*ab)/d; out[f'askap_two_{lab}_supernova_err'], out[f'askap_two_{lab}_galaxy_err'] = pstdev(num(r['sn_'+lab]) for r in K), pstdev(num(r['galaxy_'+lab]) for r in K)

F = rows('askap_joint_fits.csv'); q, F = F[0], F[1:]; jx, jy = num(q['late_e_arcsec']), num(q['late_n_arcsec']); U_ = [(num(r['late_e_arcsec']), num(r['late_n_arcsec'])) for r in F]; sx, sy = pstdev(u[0] for u in U_), pstdev(u[1] for u in U_)      # the 15 later 0.9 GHz images fitted together; errors from the same source added at empty positions
out['askap_low_late_e'], out['askap_low_late_e_err'], out['askap_low_late_n'], out['askap_low_late_n_err'] = jx, sx, jy, sy; out['askap_low_late_to_supernova_arcsec'], out['askap_low_late_to_supernova_err'], out['askap_low_late_to_supernova_sigma'] = D(jx, jy, math.hypot(sx, TIE), math.hypot(sy, .18), 0, 0, SN); out['askap_low_late_to_nucleus_arcsec'], out['askap_low_late_to_nucleus_err'], out['askap_low_late_to_nucleus_sigma'] = D(jx, jy, math.hypot(sx, TIE), math.hypot(sy, .18), he, hn, .15); far = math.hypot((jx-he)/sx, (jy-hn)/sy); out['askap_low_late_trials'], out['askap_low_late_trials_as_far_as_nucleus'] = len(U_), sum(math.hypot(u[0]/sx, u[1]/sy) >= far for u in U_)
for k in ('8', '12'): out[f'askap_low_early_galaxy{k}_mjy'], out[f'askap_low_early_galaxy{k}_err'] = num(q[f'early_galaxy{k}_mjy']), pstdev(num(r[f'early_galaxy{k}_mjy']) for r in F)

# 4. spectrum, luminosity, galaxy
p, q = g(lo['mid_2025aug'][0]), f('4.1'); out['alpha_1p4_to_3'], out['alpha_err'] = math.log(q[0]/p[0])/math.log(3/1.3675), math.hypot(p[1]/p[0], q[1]/q[0])/math.log(3/1.3675); out['days_between_the_two'] = num(V['4.1']['mjd'])-num(lo['mid_2025aug'][0]['mjd'])
DM = I['galaxy']['distance_mpc']; Lf = lambda s: 4*math.pi*(DM*3.0856776e24)**2*s*1e-26; out['L_3ghz_2025'], out['L_3ghz_2025_err'] = Lf(q[0]), Lf(q[1]); out['kpc_per_arcsec'] = DM*1e3/206264.806; out['supernova_to_nucleus_kpc'] = out['supernova_to_nucleus_arcsec']*out['kpc_per_arcsec']; out['L_over_mean_IIn_peak_10^26.5'] = out['L_3ghz_2025']/10**26.5
sf = 10**I['galaxy']['log_sfr_msun_yr']; out['sfr_msun_yr'] = sf; out['expected_sf_1p4ghz_mjy'] = sf*10**I['sfr_calibration']['log_L1p4_per_msun_yr']/Lf(1.); out['expected_sf_0p9ghz_mjy'] = out['expected_sf_1p4ghz_mjy']*(.8875/1.4)**-.8; out['askap_low_early_below_expected_sf_sigma'] = (out['expected_sf_0p9ghz_mjy']-out['askap_low_early_galaxy8_mjy'])/out['askap_low_early_galaxy8_err']

# 5. infrared and optical light curves
Q = rows('optical_infrared.csv'); T0 = I['explosion_mjd']['value']
for lab, src in (('w1', 'NEOWISE W1'), ('w2', 'NEOWISE W2')):
    v = [(num(r['mjd']), num(r['flux_mjy'])) for r in Q if r['source'] == src]; base = mean(y for x, y in v if x < T0); pk = max(v, key=lambda x: x[1]); out[f'{lab}_before_mjy'], out[f'{lab}_peak_excess_mjy'], out[f'{lab}_peak_mjd'], out[f'{lab}_peak_day'] = base, pk[1]-base, pk[0], pk[0]-T0
v = [(num(r['mjd']), num(r['mag'])) for r in Q if r['source'].startswith('ZTF')]; mn = max((x for x in v if x[0] < 59300), key=lambda x: x[1]); pk = min((x for x in v if x[0] > 59600), key=lambda x: x[1]); out['r_first_minimum_mag'], out['r_first_minimum_day'], out['r_second_peak_mag'], out['r_second_peak_day'], out['r_last_mag'], out['r_last_day'] = mn[1], mn[0]-T0, pk[1], pk[0]-T0, v[-1][1], v[-1][0]-T0

out = {k: (float(f'{x:.4g}') if isinstance(x, float) else x) for k, x in out.items()}
if '--write' in sys.argv: json.dump(out, open(H/'measurements.json', 'w'), indent=1)
ref = json.load(open(H/'measurements.json')); bad = [k for k in out if k not in ref or abs(out[k]-ref[k]) > 2e-3*max(abs(ref[k]), 1e-6)]
for k, x in out.items(): print(f'{k:42s} {x}')
print('MISMATCH' if bad else 'ALL NUMBERS AGREE WITH measurements.json', bad or ''); sys.exit(bool(bad))
