"""The fading supernova in TESS sector 67. Usage: python3 extract_tess67.py WORKDIR   (after extract_tess.py, same folder)
A quiet image of sector 67 without the supernova does not exist, so its light is summed within 2 pixels and the light of the
galaxy, measured the same way in sectors 66 (before the supernova), 93 and 94 (2025), is taken off. That zero level is uncertain by about
12 e-/s. The column flux_joined_e_s shifts the whole sector so that it joins the end of sector 66. Writes tess_sector67.csv."""
import csv, itertools, os, sys
import numpy as np
from extract_tess import hourly, star, xx, yy

PLACE = {66: (17.55, 17.90), 93: (17.98, 17.80), 67: (17.48, 17.47), 94: (18.02, 17.69)}   # pixels in each cutout
g = (np.arange(5) + .5) / 5 - .5


def ring(x, y): return sum((np.hypot(xx + a - x, yy + b - y) < 2) for a in g for b in g) / 25


def sky(I, x, y):
    r = np.hypot(xx - x, yy - y); m = (r > 3.2) & (r < 8.5); lo = I[m] < np.percentile(I[m], 35)
    c = np.linalg.lstsq(np.c_[np.ones(lo.sum()), xx[m][lo] - x, yy[m][lo] - y], I[m][lo], rcond=None)[0]
    return c[0] + c[1] * (xx - x) + c[2] * (yy - y)


def light(I, p): return ((I - sky(I, *p)) * ring(*p)).sum() / share(p)
def share(p): s = star(*p); return ((s - sky(s, *p)) * ring(*p)).sum()


work = sys.argv[1]; host = []
for s in (66, 93, 94):
    t, F, n = hourly(work, s); b = np.median(F.reshape(len(F), -1), 1)
    q = (t > 3098.5) & (t < 3104) if s == 66 else (b > 90) & (b < np.percentile(b[b > 90], 35))
    host.append(light(np.median(F[q], 0), PLACE[s]))
print('galaxy light in three sectors', np.round(host, 1), 'e-/s')
t, F, n = hourly(work, 67); b = np.median(F.reshape(len(F), -1), 1); quiet = np.percentile(b, 5); R, I = [], []
for a in np.arange(3126.5, 3154.5, .5):
    k = (t >= a) & (t < a + .5)
    if k.sum() < 4: continue
    I.append(np.average(F[k], axis=0, weights=n[k])); R.append((np.average(t[k], weights=n[k]), light(I[-1], PLACE[67]) - np.mean(host), np.median(b[k]) - quiet, int(n[k].sum())))
R = np.array(R); ref = np.median(F[b < np.percentile(b, 40)], 0); base = np.percentile(ref, 10); E = []
for j, i in itertools.product(range(9, 27), range(9, 27)):          # the same sum at places without a source gives the errors
    if np.hypot(i - 17.5, j - 17.5) < 5.5 or (ref[j - 2:j + 3, i - 2:i + 3] - base).max() > 60: continue
    y = np.array([light(x, (i + .48, j + .47)) for x in I]); E.append(y - np.median(y[R[:, 2] < 8]))
E = np.array(E); sd = np.hypot(1.4826 * np.median(abs(E - np.median(E, 0)), 0), .4)
h = list(csv.DictReader(open(os.path.join(work, 'tess_halfday.csv'))))[-1]; k = R[:, 0] < 3129.5
shift = float(h['flux_e_s']) - np.polyval(np.polyfit(R[k, 0], R[k, 1], 1), float(h['btjd'])); print(f'shift to join sector 66: {shift:.1f} e-/s;', len(E), 'empty places')
with open(os.path.join(work, 'tess_sector67.csv'), 'w') as o:
    w = csv.writer(o, lineterminator='\n'); w.writerow(['btjd', 'flux_e_s', 'err_e_s', 'flux_joined_e_s', 'sky_above_quiet_e_s_px', 'n_images'])
    for r, s in zip(R, sd): w.writerow([f'{r[0]:.4f}', f'{r[1]:.2f}', f'{s:.2f}', f'{r[1] + shift:.2f}', f'{r[2]:.1f}', int(r[3])])
