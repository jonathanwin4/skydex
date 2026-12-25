"""Independent check of WALLABY J132506-212109 for the SkyDex follow-up.

Run with Python 3 in a checkout. Optionally append --raw DIR to verify all
72 rows directly against the two original CADC files. No network access.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import median, stdev
import struct

HERE = Path(__file__).resolve().parent
PARENT = HERE.parents[3] / 'code' / 'wallaby-four-isolated-hi-dark-halos'
STEM = 'WALLABY_J132506-212109_NGC_5044_TR1_'
DIGEST = {
    'cube': '06b4f057023760533aee75e3bcdd2f6bfdd46b4056ab5df52ff8153f82b9a972',
    'mask': '71a72e16f40220ec9b9d043b87d985dc357740f5e9bdf38cf817c76dad4a46d6',
}


def fits(directory, kind):
    """Read only these two checksum-pinned, unscaled primary image arrays."""
    data = (directory / (STEM + kind + '.fits')).read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST[kind]:
        raise ValueError('Unexpected CADC input: ' + kind)
    h = {}
    for i in range(0, len(data), 80):
        key = data[i:i+8].decode('ascii').strip()
        if key == 'END':
            break
        if data[i+8:i+10] == b'= ':
            h[key] = data[i+10:i+30].strip()
    start = ((i + 80 + 2879) // 2880) * 2880
    x, y, n = [int(h['NAXIS' + str(k)]) for k in (1, 2, 3)]
    assert (x, y, n) == (35, 37, 72)
    row = struct.Struct('>' + str(x*y) + {-32: 'f', 8: 'B'}[int(h['BITPIX'])])
    return h, [row.unpack_from(data, start + j*row.size) for j in range(n)]


def extract(directory):
    h, cube = fits(directory, 'cube')
    _, mask = fits(directory, 'mask')
    aperture = [j for j, col in enumerate(zip(*mask)) if any(col)]
    assert len(aperture) == 177
    beam = 1.1331 * abs(float(h['BMAJ'])*float(h['BMIN']) /
                        (float(h['CDELT1'])*float(h['CDELT2'])))
    for i, plane in enumerate(cube):
        count = sum(map(math.isfinite, plane))
        assert count == len(plane) or all(map(math.isnan, plane))
        freq = float(h['CRVAL3']) + (i+1-float(h['CRPIX3']))*float(h['CDELT3'])
        vel = 299792.458 * (float(h['RESTFRQ'])/freq - 1)
        flux = math.fsum(plane[j] for j in aperture)*1000/beam if count else None
        yield i, count, int(any(mask[i])), vel, flux


def noise(off):
    center = median(off)
    return 1.4826 * median(abs(x-center) for x in off)


def sn(line, rms):
    return sum(line) / (rms * math.sqrt(len(line)))


def report(label, off, line):
    rms = noise(off)
    scores = tuple(sn(part, rms) for part in (line, line[:25], line[25:]))
    print(f'{label:24} {len(off):3}  {rms:9.6f}', *(f'{x:9.5f}' for x in scores))
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', type=Path, help='directory containing CADC cube and mask')
    args = parser.parse_args()
    with (HERE / 'channels.csv').open(newline='') as f:
        rows = [(int(i), int(n), int(flag), float(v), float(s) if s else None)
                for i, n, flag, v, s in list(csv.reader(f))[1:]]
    if args.raw:
        assert rows == list(extract(args.raw)), 'FITS extraction disagrees with table'
        print('CADC cube and mask verified. All 72 rows agree.')
    sp = json.loads((PARENT / 'spectra.json').read_text())['WALLABY J132506-212109']
    table = sp['flux_mjy']
    assert [r[0] for r in rows] == list(range(72))
    assert [r[2] for r in rows] == sp['in_line']
    assert [round(r[3], 2) for r in rows] == sp['v_kms']
    for i, n, flag, v, s in rows:
        if s is None:
            assert n == 0 and flag == 0 and table[i] == 0
        else:
            assert n == 1295 and round(s, 3) == table[i]
    missing = [i for i, n, *_ in rows if not n]
    print('All-NaN plane indices:', missing)
    on = [i for i, n, flag, *_ in rows if flag]
    off = [i for i, n, flag, *_ in rows if not flag]
    valid = [i for i in off if i not in missing]
    assert (len(on), len(off), len(valid)) == (50, 22, 14)
    print('Source and blank policy   Noff  MAD (mJy)   S/N box     first    second')
    for label, series in [('Public table', table), ('Cube', [r[4] for r in rows])]:
        line = [series[i] for i in on]
        control = [series[i] for i in valid]
        zero = [0.0 if i in missing else series[i] for i in off]
        old = report(label + ' / zero', zero, line)
        new = report(label + ' / exclude', control, line)
    assert [round(x, 2) for x in old] == [27.43, 20.42, 18.38]
    assert [round(x, 2) for x in new] == [12.51, 9.31, 8.38]
    dv = median(abs(a[3]-b[3]) for a, b in zip(rows, rows[1:]))
    print(f'Box flux {sum(line)*dv/1000:.6f} Jy km/s for both cube rows')
    loo = [sn(line, noise(control[:i] + control[i+1:])) for i in range(len(control))]
    print(f'Leave one measured off-line channel out: {min(loo):.2f} to {max(loo):.2f}')
    print(f'Sample standard deviation in place of scaled MAD: {sn(line, stdev(control)):.2f}')


if __name__ == '__main__':
    main()
