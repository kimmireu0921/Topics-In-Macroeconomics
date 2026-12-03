"""The baseline economy for the paper's Appendix C: hiring policies by productivity and who uses EPS, at v9_best.json.
Writes baseline_v10.json. Nothing else is overwritten.   python3 baseline_v10.py"""
import json
import os

import numpy as np

from calibrate_v9 import FIXED, M, start_params
from run_v8 import build

HERE = os.path.dirname(os.path.abspath(__file__))
p = dict(start_params(), **FIXED)
mod = build(p, M)
r = mod.solve("current")
out = r["out"]
o = np.argsort(mod.s)
res = dict(s=mod.s[o].tolist(), policies={}, stay={}, mass={}, value={})
for B in out["blocks"]:
    key = f"{'manual' if B['type'] else 'light'}_{'eligible' if B['eligible'] else 'not'}"
    res["policies"][key] = {v: B[v][o].tolist() for v in ("h", "k", "m", "y", "pi")}
    res["stay"][key] = B["stay"][o].tolist()
    res["mass"][key] = B["mu"][o].tolist()
el, no = (next(B for B in out["blocks"] if B["type"] == 1 and B["eligible"] == e) for e in (True, False))
mu, n, m = el["mu"], el["h"] + el["k"], el["m"]
u = m > 0
res["eligible_manual"] = dict(uses_share=float(mu[u].sum() / mu.sum()), smallest_user_core=float(el["h"][u].min()),
                              smallest_user_m=float(m[u].min()), threshold_s=float(mod.s[u].min()),
                              gain_profit_at_median_user=float(np.median((el["pi"] - no["pi"])[u])))
n_band = [(1, 5), (6, 10), (11, 30), (31, 50), (51, 100), (101, 300)]
json.dump(res, open(os.path.join(HERE, "baseline_v10.json"), "w"), indent=1)
print(res["eligible_manual"], {k: float(np.sum(v)) for k, v in res["mass"].items()})
