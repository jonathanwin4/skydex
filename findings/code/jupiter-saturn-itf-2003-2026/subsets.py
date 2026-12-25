"""Re-evaluate the eight archived partial orbits on the four candidates' ITF data.

Run with the PyRoOrb and DE440 setup in NOTES.md. Every row in subsets.csv
gives one heliocentric equatorial J2000 state (au, au/day) at its JD TDB.
No fitting occurs here. The original search used additional starting states.
"""
import csv
from collections import Counter

import numpy as np

from replay import BASE, directions, geometry, oc, rms, tangent


def read(name):
    with (BASE / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def main():
    observations = read("observations.csv")
    trials = read("subsets.csv")
    expected = {"J-B6419F": 5, "S-1567BD": 2, "S-D9FEAB": 1}
    if Counter(t["candidate"] for t in trials) != expected:
        raise ValueError("Unexpected subset counts")
    print("candidate  fitted labels                 fit RMS    other RMS  (arcsec)")
    for name in expected:
        data = [r for r in observations if r["candidate"] == name and r["source"] == "ITF"]
        planet = "jupiter" if name == "J-B6419F" else "saturn"
        geo = geometry(data, planet)
        basis = tangent(data)
        for t in trials:
            if t["candidate"] != name:
                continue
            labels = set(t["training_labels"].split())
            mask = np.array([r["trkSub"] in labels for r in data])
            if (mask.sum(), (~mask).sum()) != (int(t["n_fit"]), int(t["n_other"])):
                raise ValueError(f"Membership mismatch for {name} {labels}")
            state = np.array([float(t[k]) for k in ("x", "y", "z", "vx", "vy", "vz")])
            pred = directions(float(t["epoch_jd_tdb"]), [state], geo)[:, 0]
            err = oc(pred, *basis)
            values = rms(err[mask]), rms(err[~mask])
            print(f"{name:10} {t['training_labels']:28} {values[0]:9.5f} {values[1]:12.5f}")
            saved = float(t["fit_rms_as"]), float(t["other_rms_as"])
            if not np.allclose(values, saved, rtol=0, atol=0.001):
                raise ValueError(f"Residuals differ for {name} {labels} from {saved}")


if __name__ == "__main__":
    main()
