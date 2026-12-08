"""Scan of the entrant shift z0 at the baseline parameters (no refit): loss on the 10 targets, loss with the two age
moments added, and the age moments. Dec 8, 2026. Writes young_scan.json.  python3 young_scan.py"""
import json
import os
from multiprocessing import Pool

import young_v11 as Y
import recal_v10 as R
from calibrate_v9 import FIXED

HERE = os.path.dirname(os.path.abspath(__file__))
Z0 = [-3.0, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5]


def one(z0):
    p = dict(R.start_params(), **FIXED, z0=z0)
    L, mo = R.fit(p, {})
    La, _ = R.fit(p, Y.VARIANTS["Y_z0_age"])
    return dict(z0=z0, loss=L, loss_with_age=La, **{k: mo[k] for k in ("share_age_0_4", "rel_size_age_0_4", "exit_rate", "avg_size", "users")})


if __name__ == "__main__":
    with Pool(int(os.environ.get("NPROC", 6))) as pool:
        rows = pool.map(one, Z0)
    json.dump(rows, open(os.path.join(HERE, "young_scan.json"), "w"), indent=1)
    for r in rows:
        print(r)
