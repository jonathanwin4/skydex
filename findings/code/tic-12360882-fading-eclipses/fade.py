"""TIC 12360882: eclipse depths over time from Gaia DR4 (2014-2020), ZTF (2018-2025) and TESS (2019-2024).
Reads the CSV files in this folder; writes results.json, depths.csv, fig1_depths.png, fig2_ztf_folded.png.
python fade.py   (needs numpy, scipy, pandas, matplotlib)"""
import json, numpy as np, pandas as pd
from scipy.optimize import least_squares
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

P = 4.97319158922736                      # Gaia DR4 eclipsing-binary period (d)
T = pd.read_csv('tess_sector_fits.csv')
fast = T[T.cadence_min < 4]               # 200-s sectors: eclipse shape least smeared
C1, C2 = T.c1.mean(), T.c2.mean()         # eclipse phases (of BTJD / P), constant in TESS
W1, W2 = fast.w1.mean(), fast.w2.mean()   # Gaussian widths in phase
year = lambda btjd: 2000 + (btjd + 2457000 - 2451545.0) / 365.25


def season_depths(t, mag, label, bins):
    """Depth of each eclipse in each time bin: Gaussian of fixed phase and width (from TESS) fitted
    to flux relative to the bin's out-of-eclipse median. Error from the scatter of the residuals."""
    rows = []
    for lo, hi in bins:
        s = (t >= lo) & (t < hi)
        for ecl, c, w in (('primary', C1, W1), ('secondary', C2, W2)):
            dph = ((t / P - c + 0.5) % 1) - 0.5
            out = s & (np.abs(dph) > 3 * w); A = s & (np.abs(dph) < 2.5 * w)
            if out.sum() < 10 or A.sum() < 3: continue
            base = np.median(mag[out]); f = 1 - 10 ** (-0.4 * (mag[A] - base)); g = np.exp(-0.5 * (dph[A] / w) ** 2)
            D = np.sum(f * g) / np.sum(g * g)
            # error: residual scatter, but not below the out-of-eclipse scatter
            sc = max(np.std(f - D * g, ddof=1) if A.sum() > 1 else 0, 1.4826 * np.median(np.abs(mag[out] - base)) * 0.921)
            rows.append(dict(source=label, eclipse=ecl, year=round(float(year(np.mean(t[A]))), 3), n_in=int(A.sum()), n_out=int(out.sum()),
                             depth=round(float(D), 4), err=round(float(sc / np.sqrt(np.sum(g * g))), 4)))
    return rows


# --- Gaia DR4 G-band epoch photometry (g_obs_time: days since 2010.0 TCB; BTJD = g_obs_time - 1802.5)
G = pd.read_csv('gaia_epoch_photometry.csv').dropna(subset=['g_mag'])
tg = G.g_obs_time.values - 1802.5; mg = G.g_mag.values
ok = np.abs(mg - np.median(mg)) < 1.0; tg, mg = tg[ok], mg[ok]
y2018 = 2458119.5 - 2457000
R = season_depths(tg, mg, 'Gaia G', [(y2018, tg.max() + 1)])          # 2018-2020: points near mid-eclipse
# 2014-2017: Gaia caught the eclipses only on their wings, so no depth is fitted; instead each point's
# dimming is compared with what the 2019 and 2024 TESS eclipse shapes predict at that phase
base = np.median(mg); GP = []
s19, s24 = T.iloc[:2], T.iloc[-2:]
for i in np.where(tg < y2018)[0]:
    for ecl, k, c, w in (('primary', '1', C1, W1), ('secondary', '2', C2, W2)):
        d = ((tg[i] / P - c + 0.5) % 1) - 0.5
        if abs(d) < 3 * w:
            pred = lambda S_: float(np.mean([r['D' + k] * np.exp(-0.5 * (d / r['w' + k]) ** 2) for _, r in S_.iterrows()]))
            GP.append(dict(year=round(float(year(tg[i])), 2), eclipse=ecl, distance_from_mid_in_widths=round(float(d / w), 2),
                           hours_from_mid=round(float(d * P * 24), 2), dimming=round(float(1 - 10 ** (-0.4 * (mg[i] - base))), 3),
                           tess_2019_shape=round(pred(s19), 3), tess_2024_shape=round(pred(s24), 3)))
pd.DataFrame(GP).to_csv('gaia_2014_2017_eclipse_points.csv', index=False)
# --- ZTF g and r, one bin per observing season (seasons split in January)
for band in ('g', 'r'):
    Z = pd.read_csv(f'ztf_{band}.csv'); Z = Z[Z.catflags == 0]
    tz = Z.hjd.values - 2457000; mz = Z.mag.values
    edges = [2458119.5 + 365.25 * k - 2457000 for k in range(0, 9)]      # 1 January 2018 ... 2026
    R += season_depths(tz, mz, f'ZTF {band}', list(zip(edges[:-1], edges[1:])))
D = pd.DataFrame(R)
for _, r in T.iterrows():
    for ecl, k in (('primary', '1'), ('secondary', '2')):
        D.loc[len(D)] = dict(source='TESS (QLP)', eclipse=ecl, year=round(year(r.t_mid), 3), n_in=int(r['n']), n_out=0,
                             depth=round(r['D' + k], 4), err=round(r['eD' + k], 4))
D.to_csv('depths.csv', index=False)

# --- trends: linear fit of depth against year (ZTF only: not TESS: TESS depths depend on the pipeline's
# correction for other stars' light). Errors scaled by sqrt(chi2/dof) when above 1.
res = dict(period_d=P, phase_primary=round(C1, 4), phase_secondary=round(C2, 4),
           phase_separation_by_sector=[round(x, 4) for x in (T.c2 - T.c1)], width_phase_primary=round(W1, 5), width_phase_secondary=round(W2, 5))
indep = D[D.source.str.startswith('ZTF')]
for ecl in ('primary', 'secondary'):
    d = indep[(indep.eclipse == ecl) & (indep.n_in >= 3)]
    x, y, e = d.year.values, d.depth.values, np.hypot(d.err.values, 0.005)
    A = np.column_stack([np.ones_like(x), x - 2022]); Wt = 1 / e
    q, *_ = np.linalg.lstsq(A * Wt[:, None], y * Wt, rcond=None)
    chi = float(np.sum(((y - A @ q) / e) ** 2)); dof = len(y) - 2; sc = max(1, np.sqrt(chi / dof))
    cov = np.linalg.inv((A * Wt[:, None]).T @ (A * Wt[:, None])) * sc ** 2
    # constant-depth alternative
    m0 = np.sum(y / e ** 2) / np.sum(1 / e ** 2); chi0 = float(np.sum(((y - m0) / e) ** 2))
    # when would the eclipse vanish? Two shapes for the end: depth falling linearly (p = 1) or as
    # (t_end - t)^1.5 (p = 1.5, the shape expected near grazing for two spheres moving apart steadily)
    ends = {}
    for p in (1.0, 1.5):
        f = lambda v: (v[0] * np.clip(v[1] - x, 0, None) ** p - y) / e
        best = None
        for t0 in (2025.0, 2027.0, 2030.0, 2035.0, 2045.0):
            r_ = least_squares(f, [y.max() / max(t0 - x.min(), 1) ** p, t0])
            if best is None or r_.cost < best.cost: best = r_
        J = best.jac; cv = np.linalg.inv(J.T @ J) * max(1, 2 * best.cost / (len(y) - 2))
        ends[f'p{p}'] = dict(t_end=round(float(best.x[1]), 2), err=round(float(np.sqrt(cv[1, 1])), 2), chi2=round(2 * float(best.cost), 1))
    res[ecl] = dict(n_points=int(len(y)), slope_per_year=round(float(q[1]), 4), slope_err=round(float(np.sqrt(cov[1, 1])), 4),
                    depth_2022=round(float(q[0]), 4), chi2_linear=round(chi, 1), dof_linear=dof, chi2_constant=round(chi0, 1),
                    end_of_eclipses=ends)
# fractional change in each source alone (first and last bin)
res['by_source'] = {f'{s} {ecl}': [list(r) for r in g[['year', 'depth', 'err']].values[[0, -1]]]
                    for (s, ecl), g in D[D.n_in >= 3].groupby(['source', 'eclipse']) if len(g) > 1}
json.dump(res, open('results.json', 'w'), indent=1)
print(json.dumps({k: res[k] for k in ('primary', 'secondary')}, indent=1))

# --- figure 1: depth against time
fig, ax = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
sty = {'Gaia G': ('D', '#555555'), 'ZTF g': ('^', '#2e8b57'), 'ZTF r': ('v', '#c0392b'), 'TESS (QLP)': ('o', '#2a6fdb')}
for k, ecl in enumerate(('primary', 'secondary')):
    for s, (mk, col) in sty.items():
        d = D[(D.source == s) & (D.eclipse == ecl) & (D.n_in >= 3)]
        ax[k].errorbar(d.year, d.depth, d.err, fmt=mk, color=col, mfc='none' if s != 'TESS (QLP)' else col, ms=5, label=s)
    xx = np.linspace(2017.5, 2028.5, 200); q0, q1 = res[ecl]['depth_2022'], res[ecl]['slope_per_year']
    ax[k].plot(xx, q0 + q1 * (xx - 2022), ':', color='k', lw=1, label='straight-line fit (ZTF)')
    ax[k].axvline(2026.97, color='#999', lw=.8); ax[k].set_xlim(2017.5, 2028.5); ax[k].set_ylim(0, 0.6)
    ax[k].set_title(f'{ecl.capitalize()} eclipse'); ax[k].set_xlabel('Year'); ax[k].grid(alpha=.3)
ax[0].set_ylabel('Depth (fraction of light lost)'); ax[1].legend(fontsize=7.5)
fig.tight_layout(); fig.savefig('fig1_depths.png', dpi=130); plt.close(fig)

# --- figure 2: ZTF g and r light curves (relative to each band's out-of-eclipse median), early vs late seasons
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
for band, mk in (('g', '^'), ('r', 'v')):
    Z = pd.read_csv(f'ztf_{band}.csv'); Z = Z[Z.catflags == 0]; tz = Z.hjd.values - 2457000; yz = year(tz)
    for k, (c, w, ecl) in enumerate(((C1, W1, 'Primary'), (C2, W2, 'Secondary'))):
        dph = ((tz / P - c + 0.5) % 1) - 0.5; dm = Z.mag.values - np.median(Z.mag.values[np.abs(dph) > 3 * w])
        for lo, hi, col, lab in ((2018, 2020.5, '#2a6fdb', '2018 to mid-2020'), (2023, 2026, '#e07b28', '2023-2025')):
            s_ = (yz >= lo) & (yz < hi)
            ax[k].plot(dph[s_] * P * 24, dm[s_], mk, ms=4, color=col, mfc='none' if band == 'g' else col, label=f'ZTF {band}, {lab}')
        ax[k].set_xlim(-8, 8); ax[k].set_title(f'{ecl} eclipse'); ax[k].set_xlabel('Hours from mid-eclipse'); ax[k].grid(alpha=.3)
ax[0].invert_yaxis(); ax[0].set_ylabel('Dimming (magnitudes)'); ax[1].legend(fontsize=7.5, loc='lower right')
fig.tight_layout(); fig.savefig('fig2_ztf_folded.png', dpi=130); plt.close(fig)

# --- predicted depths for coming TESS sectors (dates approximate, 27.4-day sectors after sector 113)
# from each end-of-eclipse model, with a spread from 2000 draws of its two parameters
rng = np.random.default_rng(20261220); pred = {}
for ecl in ('primary', 'secondary'):
    d = indep[(indep.eclipse == ecl) & (indep.n_in >= 3)]
    x, y, e = d.year.values, d.depth.values, np.hypot(d.err.values, 0.005)
    for p in (1.0, 1.5):
        f = lambda v: (v[0] * np.clip(v[1] - x, 0, None) ** p - y) / e
        best = min((least_squares(f, [y.max() / max(t0 - x.min(), 1) ** p, t0]) for t0 in (2025.0, 2027.0, 2030.0, 2035.0, 2045.0)), key=lambda r: r.cost)
        cv = np.linalg.inv(best.jac.T @ best.jac) * max(1, 2 * best.cost / (len(y) - 2))
        V = rng.multivariate_normal(best.x, cv, 2000)
        for name, yr_ in (('S120-121 (Jul-Sep 2027)', 2027.62), ('S126 (Jan 2028)', 2028.05)):
            dd = V[:, 0] * np.clip(V[:, 1] - yr_, 0, None) ** p
            pred[f'{ecl} p{p} {name}'] = [round(float(np.percentile(dd, q)), 3) for q in (16, 50, 84)]
res['predicted_depth_16_50_84'] = pred
json.dump(res, open('results.json', 'w'), indent=1)
print(json.dumps(pred, indent=1))
