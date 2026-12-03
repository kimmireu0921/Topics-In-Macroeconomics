"""Exact clearing of the E-9 market under the permit price. On the productivity grid many identical plants switch at
the same price, so E-9 demand jumps there and no single price uses exactly the E-9 workforce M. The equilibrium has
the indifferent plants split: this script brackets the jump and mixes the two sides so that E-9 use equals M exactly.
(All aggregates are linear in the plant measure and the wage is the same on both sides, so the mix is exact.)

  python3 price_clear.py            # baseline (2024, 2019 caps), finer grid, every refit in recal_v10.json, model checks
Output: price_clear.json. Nothing else is overwritten."""
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

import tests_v9 as T
from calibrate_v9 import FIXED, M, M19, start_params
from eps_model import cap_2024
from recal_v10 import VARIANTS, make
from run_eps import cap_2019
from run_v8 import build

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ("net_Y", "Y", "firms", "cost_premium", "eps_total", "w")


def exact_price(mod, Mx):
    ev = lambda x: mod.summarize(mod.solve_given_x(x, "neutral"), "neutral")
    lo, hi = 0.0, 1.0
    s_lo, s_hi = ev(lo), ev(hi)
    while s_hi["eps_total"] > Mx:
        lo, s_lo, hi = hi, s_hi, hi * 2
        s_hi = ev(hi)
    for _ in range(45):
        if (hi - lo) / hi < 1e-8 or abs(s_lo["eps_total"] - s_hi["eps_total"]) < 1e-5 * Mx:
            break
        x = 0.5 * (lo + hi)
        s = ev(x)
        if s["eps_total"] > Mx:
            lo, s_lo = x, s
        else:
            hi, s_hi = x, s
    a = (Mx - s_hi["eps_total"]) / (s_lo["eps_total"] - s_hi["eps_total"])
    out = {k: float(a * s_lo[k] + (1 - a) * s_hi[k]) for k in KEYS}
    out.update(p=float(hi), weight_low_side=float(a), jump_low=float(s_lo["eps_total"] / Mx - 1), jump_high=float(s_hi["eps_total"] / Mx - 1))
    return out


def job(j):
    name, p, v, cap, Mx, grid = j
    try:
        mk = (lambda: build(p, Mx, cap=cap, **grid)) if grid else (lambda: make(p, cap, Mx, v))
        s0 = mk().solve("current")
        mod = mk()
        sp = exact_price(mod, mod.M)            # mod.M: in efficiency units when E-9 productivity is below 1
        wk = lambda s, w: s["net_Y"] - w * mod.M * mod.phi
        return name, dict(price_exact=sp["net_Y"] / s0["net_Y"] - 1, Y_exact=sp["Y"] / s0["Y"] - 1, firms_exact=sp["firms"] / s0["firms"] - 1,
                          welfare_korean_exact=wk(sp, sp["w"]) / wk(s0, s0["w"]) - 1,
                          price_as_pay_exact=(sp["net_Y"] + sp["cost_premium"]) / (s0["net_Y"] + s0["cost_premium"]) - 1, **sp)
    except Exception as e:
        return name, dict(error=repr(e))


if __name__ == "__main__":
    P = dict(start_params(), **FIXED)
    jobs = [("base_2024", P, {}, cap_2024, M, None), ("base_2019", P, {}, cap_2019, M19, None),
            ("base_fine", P, {}, cap_2024, M, dict(nx=36, nz=15))]
    RC = json.load(open(os.path.join(HERE, "recal_v10.json")))
    for k, r in RC.items():
        v = VARIANTS[k]
        jobs.append((k, dict(P, **v.get("params", {}), **r["params"]), v, cap_2024, M, None))
    only = sys.argv[2].split(",") if len(sys.argv) > 2 else None     # rerun some rows, keep the rest
    path = os.path.join(HERE, "price_clear.json")
    out = json.load(open(path)) if only and os.path.exists(path) else {}
    jobs = [j for j in jobs if only is None or j[0] in only]
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        for n, d in pool.imap_unordered(job, jobs, chunksize=1):
            out[n] = d
            old = RC.get(n, {}).get("price")
            print(n, "error " + d["error"] if "error" in d else f"exact {100 * d['price_exact']:+.3f}%" + (f" (reported {100 * old:+.3f}%)" if old is not None else "")
                  + f" | jump {100 * d['jump_low']:+.1f}% / {100 * d['jump_high']:+.1f}%", flush=True)
            json.dump(out, open(path, "w"), indent=1, default=float)
    print("PRICE CLEAR DONE")
