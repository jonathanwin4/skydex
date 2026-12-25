"""Refit the supplied photometry. Requires Python 3, NumPy, SciPy and Astropy.
Does not extract new photometry. Each row identifies a public calibrated image.
"""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.signal import find_peaks
from astropy.timeseries import LombScargle

def fit(t, y, freq):
    z = t * (2 * np.pi * freq)
    design = np.column_stack([np.ones(len(z)), np.sin(z), np.cos(z)])
    a, b, c = np.linalg.lstsq(design, y, rcond=None)[0]
    model = design @ [a, b, c]
    return 1 / freq, 200 * np.hypot(b, c) / a, 1 - np.var(y - model) / np.var(y), model

def single(t, y, aperture):
    model = LombScargle(t, y)
    freq = np.arange(.1, 5., .0005)
    f = freq[np.argmax(model.power(freq))]
    def refine(values, window):
        def objective(x):
            return -fit(t, values, x)[2]
        return fit(t, values, minimize_scalar(objective, bounds=(f - window, f + window),
                                              method='bounded').x)
    p, swing, power, signal = refine(y, .001)
    print(f"{aperture}: N={len(y)}, period={p:.5f} h, peak-to-peak={swing:.2f}%, R2={power:.4f}")
    if aperture == 'relative_scene_flux':
        # Conditional intervals only. Resample residual signs in 15-minute time blocks.
        rng = np.random.default_rng(2718)
        blk = (t * 4).astype(int)
        trials = []
        for _ in range(500):
            fake = signal + (y-signal)*rng.choice([-1, 1], blk.max()+1)[blk]
            trials.append(refine(fake, .045)[:2])
        print("    Local 16th and 84th percentiles for period (h), swing (%):")
        print(np.round(np.percentile(trials, [16, 84], axis=0), 4))

def run():
    rows = list(csv.DictReader((Path(__file__).parent/'candidate.csv').open()))
    assert len(rows) == len(set(r['roman_product'] for r in rows)) == 864
    for tag in ('nov17', 'nov30'):
        print(tag)
        for field in ('relative_scene_flux', 'relative_small_aperture', 'relative_control_aperture'):
            use = [r for r in rows if r['visit'] == tag and r[field]]
            if field == 'relative_scene_flux':
                assert all(int(r['invalid_core_pixels']) == 0 for r in use)
            t = np.array([float(r['hour_since_visit_start']) for r in use])
            y = np.array([float(r[field]) for r in use])
            single(t, y, field)
    use = [r for r in rows if r['relative_scene_flux']]
    utc = np.array([float(r['mid_mjd_utc']) for r in use])
    t = (utc-utc.min()) * 24
    y = np.array([float(r['relative_scene_flux']) for r in use])
    f = np.arange(.26, .34, .000002)
    ls = LombScargle(t, y)
    candidates = find_peaks(ls.power(f))[0]
    print('Top nearby joint solutions (period in hours, swing in percent, R2)')
    for score in sorted([fit(t, y, f[j])[:3] for j in candidates], key=lambda v: -v[2])[:4]:
        print(np.round(score, 5))

if __name__ == '__main__':
    run()
