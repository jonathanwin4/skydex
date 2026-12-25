"""TESS light of AT 2023ljj from public full-frame images (TESScut), sector 66, with errors from empty places.
Usage: python3 extract_tess.py WORKDIR     (needs numpy and astropy; downloads about 300 MB, keeps 10 MB of hourly means)
Writes tess_halfday.csv, tess_2hour.csv and empty_places.csv into WORKDIR.

Each time bin minus the mean image of the quiet days BTJD 3098.5 to 3104 is fitted, inside a small box around the supernova, with
  the shape of a star at the place of the new light + a curved background + the pattern of scattered light from the later half
  of the sector + shifts and scaling of the quiet image (these take out the drift of the pointing).
The same fit at 181 places without a source gives the errors."""
import io, sys, os, csv, zipfile, urllib.request
import numpy as np
from astropy.io import fits

RA, DEC, N = 302.81555, -80.95707, 35
X0, Y0 = 17.55, 17.90                              # place of the new light in the cutout, pixels from 0
PSF = (0.687, 0.844, 2.588, 1.788, 0.201)          # star shape fitted to 25 field stars: two widths, angle, halo width, halo share
ZP = 20.51                                         # TESS magnitude of 1 electron per second, median of the field stars, about 0.1 mag
# box half-size, degree of the background, brightest quiet pixel used (e-/s above the sky), scattered-light pattern used
MAIN = (6, 2, 100, 1)
OTHERS = [(6, 2, 150, 1), (6, 3, 150, 1), (7, 2, 150, 1), (6, 3, 100, 1), (5, 2, 60, 1), (6, 2, 60, 1), (5, 2, 100, 1), (7, 3, 150, 1), (5, 2, 150, 1)]


def hourly(work, sector=66):
    f = os.path.join(work, f's{sector}_1h.npz')
    if not os.path.exists(f):
        u = f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DEC}&x={N}&y={N}&units=px&sector={sector}'
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'light-curve-script/1.0'}), timeout=900).read()))
        d = fits.open(io.BytesIO(z.read(z.namelist()[0])), memmap=False)[1].data
        t, q, F = np.array(d['TIME'], float), np.array(d['QUALITY']), np.array(d['FLUX'], np.float32)
        ok = np.isfinite(t) & np.isfinite(F).all((1, 2)); t, q, F = t[ok], q[ok], F[ok]
        b = np.floor(t * 24).astype(int); T, B, M = [], [], []
        for x in np.unique(b):
            s = b == x; g = s & (q == 0); g = g if g.sum() >= 4 else s; y = np.sort(F[g], 0)
            T.append(t[g].mean()); B.append((y[1:-1] if len(y) >= 6 else y).mean(0)); M.append(len(y))
        np.savez_compressed(f, t=np.array(T), F=np.array(B, np.float32), n=np.array(M))
    z = np.load(f); g = z['n'] >= 6
    return z['t'][g], z['F'][g].astype(float), z['n'][g]


yy, xx = np.mgrid[0:N, 0:N].astype(float)


def star(cx, cy):
    a, b, th, h, w = PSF; g = (np.arange(5) + .5) / 5 - .5; out = 0
    for i in g:
        for j in g:
            u, v = xx + i - cx, yy + j - cy; U, V = u * np.cos(th) + v * np.sin(th), -u * np.sin(th) + v * np.cos(th)
            out = out + (1 - w) * np.exp(-.5 * (U / a) ** 2 - .5 * (V / b) ** 2) / (2 * np.pi * a * b) + w * np.exp(-.5 * (u * u + v * v) / h ** 2) / (2 * np.pi * h * h)
    return out / 25


def main(work):
    t, F, n = hourly(work)
    q = (t > 3098.5) & (t < 3104); ref = np.average(F[q], axis=0, weights=n[q]); base = np.percentile(ref, 10); gy, gx = np.gradient(ref)

    def bins(w):
        T, D, M = [], [], []
        for a in np.arange(3097.5, 3126.6, w):
            k = (t >= a) & (t < a + w)
            if k.sum() < min(4, 24 * w * .9): continue
            T.append(np.average(t[k], weights=n[k])); D.append(np.average(F[k], axis=0, weights=n[k]) - ref); M.append(int(n[k].sum()))
        return np.array(T), np.array(D), M
    T, D, M = bins(.5); sky = np.median(D.reshape(len(D), -1), 1)
    hi, lo = (T > 3122.4) & (T < 3124), (T > 3120.2) & (T < 3121.4); pat = (D[hi].mean(0) - D[lo].mean(0)) / (sky[hi].mean() - sky[lo].mean())
    S0 = star(X0, Y0)
    places = [(i, j) for j in range(7, 28) for i in range(7, 28) if np.hypot(i - 18, j - 18) >= 5.5 and (ref[j - 2:j + 3, i - 2:i + 3] - base).max() < 60]

    def fit(i, j, d, kw):
        h, deg, cap, p = kw; s = (slice(j - h, j + h + 1), slice(i - h, i + h + 1)); u, v = (xx[s] - i) / h, (yy[s] - j) / h; m = (ref[s] - base) < cap
        P = S0[18 - h:18 + h + 1, 18 - h:18 + h + 1]
        c = [P] + [u ** a * v ** b for a in range(deg + 1) for b in range(deg + 1 - a)] + [gx[s] / 100, gy[s] / 100, (ref[s] - base) / 100] + ([pat[s]] if p else [])
        return np.linalg.lstsq(np.array([x[m] for x in c]).T, d[:, s[0], s[1]][:, m].T, rcond=None)[0][0]

    def run(d, kw):
        E = np.array([fit(i, j, d, kw) for i, j in places]); E -= np.median(E, 0)
        return fit(18, 18, d, kw), E, 1.4826 * np.median(abs(E), 0)

    def mag(f, e): return (f'{ZP - 2.5 * np.log10(f):.2f}', f'{1.086 * e / f:.2f}') if f > 3 * e else ('', '')
    f, E, sd = run(D, MAIN); alt = [run(D, k)[0] for k in OTHERS]
    with open(os.path.join(work, 'tess_halfday.csv'), 'w') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow(['btjd', 'flux_e_s', 'err_e_s', 'tmag', 'tmag_err', 'brightest_of_181_empty_places', 'sky_above_quiet_e_s_px', 'n_images'] + ['flux_variant%d' % (i + 1) for i in range(len(alt))])
        for i in range(len(T)): w.writerow([f'{T[i]:.4f}', f'{f[i]:.2f}', f'{np.hypot(sd[i], .4):.2f}', *mag(f[i], np.hypot(sd[i], .4)), f'{E[:, i].max():.2f}', f'{sky[i]:.1f}', M[i]] + [f'{a[i]:.2f}' for a in alt])
    with open(os.path.join(work, 'empty_places.csv'), 'w') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow(['btjd'] + [f'x{i}y{j}' for i, j in places])
        for i in range(len(T)): w.writerow([f'{T[i]:.4f}'] + [f'{v:.2f}' for v in E[:, i]])
    T2, D2, M2 = bins(1 / 12); f2, E2, s2 = run(D2, MAIN)
    with open(os.path.join(work, 'tess_2hour.csv'), 'w') as o:
        w = csv.writer(o, lineterminator='\n'); w.writerow(['btjd', 'flux_e_s', 'err_e_s', 'tmag', 'tmag_err', 'n_images'])
        for i in range(len(T2)): e = np.hypot(s2[i], .4); w.writerow([f'{T2[i]:.4f}', f'{f2[i]:.2f}', f'{e:.2f}', *mag(f2[i], e), M2[i]])
    sc = (T > 3105) & (T < 3111.6); print(len(T), 'half days,', len(T2), 'two-hour bins,', len(places), 'empty places; mean error quiet %.2f, scattered light %.2f, peak flux %.1f' % (sd[T < 3104.5].mean(), sd[sc].mean(), f[(T > 3121) & (T < 3124.3)].mean()))


if __name__ == '__main__':
    main(sys.argv[1])
