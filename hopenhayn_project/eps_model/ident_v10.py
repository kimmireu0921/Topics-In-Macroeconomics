"""Identification and numerical checks at the calibrated parameters (v9_best.json).

  python3 ident_v10.py jacobian    # elasticity of every target moment to every free parameter, and the sensitivity of
                                   # the permit-price gain to each target (Andrews, Gentzkow and Shapiro 2017, QJE)
  python3 ident_v10.py grid        # baseline results on a finer productivity grid (numerical accuracy)
Writes ident_v10.json.

Jacobian: two-sided differences, each free parameter moved by +/-2% (persistence rho_s by +/-0.005 in levels).
G[i, k] = d (m_i / data_i) / d log theta_k, the change in target i in percent of its data value. With the identity
weights of the calibration, Lambda = -(G'G)^-1 G' maps percent deviations of the data targets into the
estimated parameters, and d(price gain)/d(data_i) = (d price / d log theta) . Lambda[:, i].
"""
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

from calibrate_v9 import FREE, FIXED, M, M19, TARGETS, get, moments, start_params
from eps_model import cap_2024
from run_v8 import build, summary

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "ident_v10.json")
H = 0.02
H_RHO = 0.005


def point(p):
    """Target moments and the two policy results at parameters p."""
    p = dict(p, **FIXED)
    mo = moments(p)
    m = {t["name"]: float(get(mo[t["caps"]], t["moment"])) for t in TARGETS}
    mod = build(p, M)
    r0 = mod.solve("current")
    e0 = float(r0["out"]["x"])
    rp = build(p, M).solve("neutral")
    rf = build(p, M, e0=e0).solve("flat")
    s0, sp, sf = summary(r0), summary(rp), summary(rf)
    return dict(m=m, price=float(sp["net_Y"] / s0["net_Y"] - 1), equal=float(sf["net_Y"] / s0["net_Y"] - 1))


def shifted(p, k, sgn):
    q = dict(p)
    if k == "rho_s":
        q[k] = p[k] + sgn * H_RHO
    else:
        q[k] = p[k] * np.exp(sgn * H)
    return q


if __name__ == "__main__":
    p = dict(start_params(), **FIXED)
    res = json.load(open(OUT)) if os.path.exists(OUT) else {}
    if sys.argv[1] == "jacobian":
        pts = [p] + [shifted(p, k, s) for k in FREE for s in (+1, -1)]
        with Pool(8) as pool:
            R = pool.map(point, pts)
        base, names = R[0], [t["name"] for t in TARGETS]
        data = np.array([t["value"] for t in TARGETS])
        G = np.zeros((len(names), len(FREE)))
        dP, dE = np.zeros(len(FREE)), np.zeros(len(FREE))
        for j, k in enumerate(FREE):
            up, dn = R[1 + 2 * j], R[2 + 2 * j]
            step = (np.log(p[k] + H_RHO) - np.log(p[k] - H_RHO)) if k == "rho_s" else 2 * H
            G[:, j] = (np.array([up["m"][n] for n in names]) - np.array([dn["m"][n] for n in names])) / data / step
            dP[j] = (up["price"] - dn["price"]) / step
            dE[j] = (up["equal"] - dn["equal"]) / step
        Lam = -np.linalg.solve(G.T @ G, G.T)
        sens_price = -(dP @ Lam)          # change in the price gain per 1 (=100%) rise in each data target
        sens_equal = -(dE @ Lam)
        res["jacobian"] = dict(params=FREE, targets=names, G=G.tolist(), cond=float(np.linalg.cond(G)),
                               rank=int(np.linalg.matrix_rank(G, tol=1e-6)), base=base,
                               d_price_dlogtheta=dict(zip(FREE, dP.tolist())),
                               price_sensitivity_per_10pct_target=dict(zip(names, (0.1 * sens_price).tolist())),
                               equal_sensitivity_per_10pct_target=dict(zip(names, (0.1 * sens_equal).tolist())),
                               main_target_for_param={k: names[int(np.argmax(np.abs(G[:, j])))] for j, k in enumerate(FREE)})
        print("cond", res["jacobian"]["cond"], "rank", res["jacobian"]["rank"], "of", len(FREE))
        for i, n in enumerate(names):
            print(f"{n:<20}" + " ".join(f"{G[i, j]:+7.2f}" for j in range(len(FREE))))
        print("params:", FREE)
        print("price gain per +10% in each target (pp):",
              {n: round(100 * v, 3) for n, v in res["jacobian"]["price_sensitivity_per_10pct_target"].items()})
    elif sys.argv[1] == "grid":
        def run(grid):
            q = dict(p)
            mod = build(q, M, **grid)
            r0 = mod.solve("current")
            e0 = float(r0["out"]["x"])
            sp = summary(build(q, M, **grid).solve("neutral"))
            sf = summary(build(q, M, e0=e0, **grid).solve("flat"))
            s0 = summary(r0)
            return dict(grid=grid, price=float(sp["net_Y"] / s0["net_Y"] - 1), equal=float(sf["net_Y"] / s0["net_Y"] - 1))
        res["grid"] = [run({}), run(dict(nx=36, nz=15))]
        print(res["grid"])
    json.dump(res, open(OUT, "w"), indent=1, default=float)
