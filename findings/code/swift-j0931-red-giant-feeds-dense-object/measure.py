"""Cuts the tables of this folder out of the public files (numpy, astropy; a few seconds).   python3 measure.py INPUT_FOLDER
INPUT_FOLDER holds
  vis.fits, nir.fits        ESO archive, products ADP.2021-05-14T07:52:11.289 and ADP.2021-05-14T07:52:10.975 (X-shooter, programme 105.20DA.001)
  irtf/*.txt                the 27 M giants of the IRTF spectral library (Rayner et al. 2009), text files without the ending _ext
  gaia_dr4_light.csv        Gaia DR4 datalink, EPOCH_PHOTOMETRY of 5312946704913979776
  gaia_dr4_velocity.csv     Gaia DR4 datalink, EPOCH_PARAMETERS_RVS_SINGLE of the same star
  2mass.tsv                 VizieR II/246, K < 8.8 within one degree of the star"""
import csv, glob, os, re, sys
import numpy as np
from astropy.io import fits
H = os.path.dirname(os.path.abspath(__file__)); IN = sys.argv[1]; C = 299792.458
V, BARY = 109.76, -10.64          # km/s: velocity of the giant (Gaia DR4) and the Earth's motion towards it on 2 May 2021
SHIFT = 1 + (V - BARY) / C        # observed wavelength = wavelength in the star's frame x SHIFT
def save(name, head, rows):
    with open(os.path.join(H, name), 'w', newline='') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
    print(name, len(rows))
def eso(name):
    d = fits.open(os.path.join(IN, name))[1].data; return np.array(d['WAVE'][0], float) * 10, np.array(d['FLUX'][0], float)   # angstroms in air, erg/s/cm2/A
def to_air(w): s = (1e4 / w) ** 2; return w / (1 + 8.34254e-5 + 2.406147e-2 / (130 - s) + 1.5998e-4 / (38.9 - s))
def smooth(w, f, at, have, want):
    """bring a spectrum of resolving power `have` to `want` near wavelength `at`"""
    s = at * np.sqrt(1 / want ** 2 - 1 / have ** 2) / 2.35482; d = np.median(np.diff(w)); n = int(5 * s / d) + 1; g = np.exp(-.5 * (np.arange(-n, n + 1) * d / s) ** 2); return np.convolve(f, g / g.sum(), 'same')
def library(path):
    head, rows = {}, []
    for l in open(path, encoding='latin-1'):
        if l.startswith('#'):
            m = re.match(r"# (\S+)\s*=\s*'?([^'/]*)", l)
            if m: head[m[1]] = m[2].strip()
        elif l.split(): rows.append([float(x) for x in l.split()[:2]])
    a = np.array(rows); a = a[a[:, 1] > 0]; return head, to_air(a[:, 0] * 1e4), a[:, 1]
wn, fn = eso('nir.fits'); wv, fv = eso('vis.fits')
q = (wn > 10780) & (wn < 10890); save('spectrum_helium.csv', ['wavelength_air_observed', 'flux_1e-14'], [(f'{a:.2f}', f'{b * 1e14:.4f}') for a, b in zip(wn[q], fn[q])])
q = ((wv > 6530) & (wv < 6606)) | ((wv > 8370) & (wv < 8700)); save('spectrum_red.csv', ['wavelength_air_observed', 'flux_1e-15'], [(f'{a:.2f}', f'{b * 1e15:.4f}') for a, b in zip(wv[q], fv[q])])
G = np.arange(10795, 10871.); cols = {'SWIFT_J0931': np.interp(G, wn / SHIFT, smooth(wn, fn, 10830, 5573, 2000)) * 1e14}; types = []
band = lambda w, f, a, b: float(np.median(f[(w > a) & (w < b)])); tio = lambda w, f: 1 - band(w, f, 8450, 8475) / band(w, f, 8395, 8420)
q = (wv > 8300) & (wv < 8600); types.append(('SWIFT_J0931', '', f'{tio(wv[q] / SHIFT, smooth(wv[q], fv[q], 8440, 5040, 2000)):.3f}'))
for p in sorted(glob.glob(os.path.join(IN, 'irtf', '*.txt'))):
    h, w, f = library(p); n = h['OBJECT'].replace(' ', '_'); q = (w > 10700) & (w < 10960); y = np.interp(G, w[q], f[q]); cols[n] = y / np.median(y); types.append((n, h['SPTYPE'], f'{tio(w, f):.3f}'))
save('giants_helium.csv', ['wavelength_air_rest'] + list(cols), [[f'{g:.0f}'] + [f'{cols[c][i]:.4f}' for c in cols] for i, g in enumerate(G)]); save('giants_type.csv', ['star', 'type', 'tio_depth'], types)
R = list(csv.DictReader(open(os.path.join(IN, 'gaia_dr4_light.csv')))); save('gaia_light.csv', ['day_after_2010', 'g_mag', 'g_err'], [(f"{float(r['g_obs_time']):.4f}", f"{float(r['g_mag']):.4f}", f"{1.0857 / float(r['g_flux_over_error']):.4f}") for r in R if r['g_mag']])
R = [r for r in csv.DictReader(open(os.path.join(IN, 'gaia_dr4_velocity.csv'))) if r['rv_validity_flag'].lower() == 'true']; save('gaia_velocity.csv', ['day_after_2010', 'km_s', 'err'], [(f"{float(r['obs_time_rv']):.3f}", f"{float(r['radial_velocity']):.1f}", f"{float(r['radial_velocity_error']):.1f}") for r in R])
L = [l.rstrip('\n').split('\t') for l in open(os.path.join(IN, '2mass.tsv')) if l.strip() and not l.startswith('#')]; k = {n: i for i, n in enumerate(L[0])}; save('bright_stars.csv', ['ra', 'dec', 'j_mag', 'k_mag'], [(r[k['RAJ2000']].strip(), r[k['DEJ2000']].strip(), r[k['Jmag']].strip(), r[k['Kmag']].strip()) for r in L[3:]])
