"""Replay ITF and joint states with PyRoOrb 0.9.4 and DE440. See NOTES.md.

No catalogue lookup, automatic seeding, clipping, or use of archived predictions
as observations. Optional --seasons starts each deletion trial on the joint branch.
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from astropy import units as u
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import iers
from pyroorb import force_assist as fa, planetocentric as pc

iers.conf.auto_download = False
iers.conf.auto_max_age = None
BASE = Path(__file__).resolve().parent
C = 173.144632674
ARC = 3600 * 180 / np.pi
# MPC ObsCodes. East longitude, rho cos(phi'), rho sin(phi').
SITES = {
    '269': (289.30914, .875510, -.482349), '304': (289.30858, .875513, -.482346),
    '568': (204.5278, .94171, .33725), '807': (289.1941, .86560, -.49980),
    'T09': (204.52396, .941711, .337239), 'T14': (204.53109, .941717, .337240),
    'W84': (289.19358, .865572, -.499793),
}


def norm(v):
    return np.linalg.norm(v, axis=-1)


def bary(body, jd):
    eph = fa.get_ephem(False)
    particles = (eph.get_particle(body, float(t) - eph.jd_ref) for t in jd)
    return np.array([(p.x, p.y, p.z, p.vx, p.vy, p.vz) for p in particles])


def geometry(rows, planet):
    utc = Time([r['utc'].rstrip('Z') for r in rows], format='isot', scale='utc')
    t = utc.tdb.jd
    lon, c, s = np.array([SITES[r['stn']] for r in rows]).T
    lon = np.radians(lon)
    site = EarthLocation.from_geocentric(6378.137 * c * np.cos(lon), 6378.137 * c * np.sin(lon),
                                         6378.137 * s, unit='km')
    origin = bary('earth', t)[:, :3] + site.get_gcrs_posvel(utc)[0].xyz.to_value(u.au).T
    ref = t
    for _ in range(2):
        ref = t - norm(bary(planet, ref)[:, :3] - origin) / C
    sun = bary('sun', ref)
    sun[:, :3] -= origin
    return t, ref, sun


def directions(epoch, states, geo):
    t, ref, sun = geo
    order = np.argsort(ref)
    h = fa.helio_states_multi(epoch, states, ref[order], epsilon=1e-8, asteroids=False)
    v = h[np.argsort(order)] + sun[:, None, :]
    d = v[:, :, :3]
    for _ in range(3):
        dt = (t - ref)[:, None] - norm(d) / C
        d = v[:, :, :3] + v[:, :, 3:] * dt[:, :, None]
    if not np.isfinite(d).all() or np.max(abs(dt)) > .01:
        raise ArithmeticError('Trajectory left the local light-time window')
    return d / norm(d)[:, :, None]


def tangent(rows):
    a, d = np.radians([[float(r['fit_RA_deg']), float(r['fit_Dec_deg'])] for r in rows]).T
    ray = np.column_stack([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)])
    east = np.column_stack([-np.sin(a), np.cos(a), np.zeros_like(a)])
    return ray, np.stack([east, np.cross(ray, east)], axis=1)


def oc(v, ray, basis):
    return -ARC * np.arctan2(np.einsum('nij,nj->ni', basis, v), np.sum(ray * v, axis=1)[:, None])


def rms(r):
    return np.sqrt(np.mean(np.sum(r**2, axis=1)))


def fit(epoch, start, rows, geo, mask):
    # Central differences with six free components. Only training rows set the step.
    ray, basis = tangent(rows)
    dt = np.array([2.e-8] * 3 + [2.e-10] * 3)
    groups = np.cumsum(np.r_[False, np.diff(geo[0][mask]) > .5])
    sig = np.array([[float(r[f'input_sigma_{k}_as']) for k in 'EN'] for r in rows])[mask]
    sig *= np.sqrt(np.maximum(1., np.bincount(groups)[groups] / 3.))[:, None]
    x = np.array(start)
    for _ in range(24):
        v = directions(epoch, [x, *(x + np.diag(dt)), *(x - np.diag(dt))], geo)
        z = oc(v[:, 0], ray, basis)
        dv = (v[mask, 1:7] - v[mask, 7:]) / (2 * dt[None, :, None])
        j = ARC * np.einsum('nij,nkj->nik', basis[mask], dv)
        b = (z[mask] / sig).ravel()
        step, _, rank, _ = np.linalg.lstsq((j / sig[:, :, None]).reshape(-1, 6), b, rcond=None)
        if rank < 6:
            raise ArithmeticError('Deficient rank')
        shift = np.max(np.abs(j @ step))
        if shift < .00025:
            return x, z
        for k in range(8):
            trial = x + step / (2**k)
            y = oc(directions(epoch, [trial], geo)[:, 0], ray, basis)
            if np.sum((y[mask] / sig)**2) < b @ b:
                x = trial
                break
        else:
            if shift < .003:
                return x, z
            raise ArithmeticError('No descent')
    raise ArithmeticError('Iteration limit')



def controls(rows, planet, geo, branch):
    # Rotate the entire first or last season and keep its internal geometry.
    # This tests local branch flexibility. No alternative initial orbits are searched.
    from scipy.spatial.transform import Rotation
    sol = branch['joint']
    season = np.cumsum(np.r_[False, np.diff(geo[0]) > 140.])
    rays, _ = tangent(rows)
    for group in (0, season.max()):
        ii = np.flatnonzero(season == group)
        a = rays[ii].mean(axis=0)
        a /= norm(a)
        e = np.cross([0., 0., 1.], a)
        e /= norm(e)
        north = np.cross(a, e)
        for dx, dy in [(60, 0), (0, 60), (-60, 0), (0, -60),
                       (120, 120), (-120, 120), (-120, -120), (120, -120)]:
            rot = Rotation.from_rotvec(np.cross(a, (e * dx + north * dy) / ARC))
            edited = [dict(r) for r in rows]
            for i, v in zip(ii, rot.apply(rays[ii])):
                edited[i]['fit_RA_deg'] = np.degrees(np.arctan2(v[1], v[0])) % 360
                edited[i]['fit_Dec_deg'] = np.degrees(np.arcsin(v[2]))
            try:
                y, z = fit(sol['epoch'], sol['state'], edited, geo, np.ones(len(rows), dtype=bool))
                el = pc.planetocentric_elements(y, sol['epoch'], planet)
                peak = norm(z).max()
                comparable = (el['bound'] and rms(z) <= sol['rms'] + .1
                              and peak <= max(1., sol['maximum'] + .2))
                result = f'{rms(z):.6f} {peak:.6f} {int(el["bound"])} {int(comparable)}'
            except (ArithmeticError, ValueError, np.linalg.LinAlgError) as exc:
                result = f'unresolved {exc}'
            print(f'  Shift {group} {dx} {dy} {result}', flush=True)


def main(seasons, shifted):
    with (BASE / 'observations.csv').open(newline='') as f:
        all_rows = list(csv.DictReader(f))
    for name, branch in json.loads((BASE / 'orbits.json').read_text()).items():
        planet = branch['elements'].split()[0].lower()
        rows = [r for r in all_rows if r['candidate'] == name]
        geo = geometry(rows, planet)
        basis = tangent(rows)
        arc = np.array([r['source'] != 'ITF' for r in rows])
        epoch = branch['joint']['epoch']
        for model, tag in [('itf_only', 'itf_only'), ('joint', 'final')]:
            sol = branch[model]
            if epoch != sol['epoch']:
                raise ValueError('States have different epochs')
            pred = directions(epoch, [np.array(sol['state'])], geo)[:, 0]
            residual = oc(pred, *basis)
            reported = np.array([[float(r[f'{tag}_{k}_as']) for k in 'EN'] for r in rows])
            delta = norm(residual - reported).max()
            el = pc.planetocentric_elements(np.array(sol['state']), epoch, planet)
            if not el['bound'] or delta > .001 or abs(el['i'] - sol['elements']['i']) > .0001:
                raise ValueError((name, model, delta, el['i']))
            print(f"{name} {model}: RMS {rms(residual[~arc] if model=='itf_only' else residual):.6f}, "
                  f"archive RMS {rms(residual[arc]):.6f}, largest replay difference {delta:.7f} arcsec")
        _, fresh = fit(epoch, branch['itf_only']['state'], rows, geo, np.ones(len(rows), dtype=bool))
        print(f'  Joint fit from ITF state: {rms(fresh):.6f} arcsec')
        if norm(fresh - reported).max() > .005:
            raise ValueError('Check joint solution and weights')
        if any(float(r['RA_deg']) != float(r['fit_RA_deg']) or
               float(r['Dec_deg']) != float(r['fit_Dec_deg']) for r in rows):
            raw = [dict(r, fit_RA_deg=r['RA_deg'], fit_Dec_deg=r['Dec_deg']) for r in rows]
            x0, r0 = fit(epoch, branch['itf_only']['state'], raw, geo, ~arc)
            x1, r1 = fit(epoch, x0, raw, geo, np.ones(len(rows), dtype=bool))
            print(f'  Native directions sensitivity: ITF RMS {rms(r0[~arc]):.6f}, '
                  f'archive forecast RMS {rms(r0[arc]):.6f}, joint RMS {rms(r1):.6f} arcsec, '
                  f'bound={pc.planetocentric_elements(x1, epoch, planet)["bound"]}')
        if shifted:
            controls(rows, planet, geo, branch)
        if seasons:
            labels = np.cumsum(np.r_[False, np.diff(geo[0]) > 140.])
            for k in np.unique(labels):
                held = labels == k
                first = rows[np.flatnonzero(held)[0]]['utc'][:10]
                try:
                    x, z = fit(epoch, branch['joint']['state'], rows, geo, ~held)
                    bound = pc.planetocentric_elements(x, epoch, planet)['bound']
                    print(f'  Omit {first}  {held.sum():2} positions  bound={bound}  '
                          f'RMS {rms(z[held]):.6f}  peak {norm(z[held]).max():.6f} arcsec')
                except ArithmeticError as exc:
                    print(f'  Omit {first}  unresolved ({exc})')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seasons', action='store_true')
    parser.add_argument('--shifts', action='store_true')
    args = parser.parse_args()
    main(args.seasons, args.shifts)
