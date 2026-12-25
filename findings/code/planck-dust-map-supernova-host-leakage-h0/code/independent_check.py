"""Second tool: read the Planck maps at the calibrators with `dustmaps` (Green 2018, healpy) and compare with this pipeline."""
import inspect
import json

import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord
from dustmaps.planck import PlanckQuery

from maps import DATA, HEALPIX, ROOT

out = {"dustmaps_default_component": inspect.signature(PlanckQuery.__init__).parameters["component"].default}
for name, component in (("p13tau", "tau"), ("p13xgal", "extragalactic")):
    t = pd.read_csv(ROOT / f"results/leak_{name}.csv")
    t = t[t.cal].drop_duplicates("CID")
    q = PlanckQuery(map_fname=str(DATA / HEALPIX[name][0]), component=component)
    theirs = q(SkyCoord(t.l.values, t.b.values, unit="deg", frame="galactic"))
    diff = theirs - t.on_position.values
    row = t.CID.values == "2011fe"
    out[name] = dict(n=len(t), median_ratio=np.median(theirs / t.on_position), rms_diff=diff.std(), max_abs_diff=np.abs(diff).max(),
                     correlation=np.corrcoef(theirs, t.on_position)[0, 1], SN2011fe=[theirs[row][0], t.on_position.values[row][0]],
                     mean_of_all=[theirs.mean(), t.on_position.mean()])
(ROOT / "results/independent_check.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, default=lambda v: round(float(v), 4)))
