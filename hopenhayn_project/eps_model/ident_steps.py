"""Step-size check of the sensitivity of the permit-price gain (Section 7.3): central differences with steps of 1, 5 and 10 percent
in each free parameter. Writes ident_steps.json.   python3 ident_steps.py"""
import json
import os
from multiprocessing import Pool

import numpy as np

from calibrate_v9 import FIXED, FREE, TARGETS, start_params
from ident_v10 import point

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = (0.01, 0.05, 0.10)

if __name__ == "__main__":
    p = dict(start_params(), **FIXED)
    pts = [(k, h, sg, dict(p, **{k: p[k] * np.exp(sg * h)})) for k in FREE for h in STEPS for sg in (1, -1)]
    with Pool(8) as pool:
        R = pool.map(point, [q for *_, q in pts], chunksize=1)
    by = {(k, h, sg): r for (k, h, sg, _), r in zip(pts, R)}
    names = [t["name"] for t in TARGETS]; data = np.array([t["value"] for t in TARGETS])
    out = dict(params=FREE, targets=names, steps={})
    for h in STEPS:
        G = np.array([(np.array([by[k, h, 1]["m"][n] for n in names]) - np.array([by[k, h, -1]["m"][n] for n in names])) / data / (2 * h) for k in FREE]).T
        dP = {k: (by[k, h, 1]["price"] - by[k, h, -1]["price"]) / (2 * h) for k in FREE}
        dE = {k: (by[k, h, 1]["equal"] - by[k, h, -1]["equal"]) / (2 * h) for k in FREE}
        pm = {k: [by[k, h, -1]["price"], by[k, h, 1]["price"]] for k in FREE}
        out["steps"][str(h)] = dict(G=G.tolist(), d_price=dP, d_equal=dE, price_minus_plus=pm)
        keep = [i for i, k in enumerate(FREE) if k != "lamA"]
        G2 = G[:, keep]; d = np.array([dP[FREE[i]] for i in keep])
        s = d @ np.linalg.solve(G2.T @ G2, G2.T) * 0.01
        out["steps"][str(h)]["sens_pp_per_1pct"] = dict(zip(names, (100 * s).tolist())); out["steps"][str(h)]["cond"] = float(np.linalg.cond(G2))
        print(h, "d_price", {k: round(v, 4) for k, v in dP.items()}, "cond", round(np.linalg.cond(G2)))
        print("   sens", {n: round(100 * v, 3) for n, v in zip(names, s)})
    json.dump(out, open(os.path.join(HERE, "ident_steps.json"), "w"), indent=1, default=float)
    print("DONE")
