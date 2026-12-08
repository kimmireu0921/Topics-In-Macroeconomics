"""Permit price with restricted access (Dec 8, 2026; Prof. Hur's suggestion at the final talk).

A random share a of entrants may buy E-9 permits at price p, with no cap (n < 300 and h >= 1 kept, as in "neutral");
the other plants cannot hire E-9 workers. p clears the E-9 market. a = 1 is the full permit price of results_v9.py
(a check: it must reproduce +0.67%). a = e (today's eligible share) is "the same eligible plants, a price instead
of the caps". If at p = 0 the plants with access want fewer than M E-9 workers, p = 0 and part of M is unused;
that is reported (eq_error > 0) rather than hidden.

  python3 access_price.py            # 2024 caps baseline, a grid of access shares
Writes access_price.json.
"""
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

from calibrate_v9 import M, FIXED, start_params
from eps_model_v8 import EPSModelV8
from run_v8 import build, summary

HERE = os.path.dirname(os.path.abspath(__file__))


class Restricted(EPSModelV8):
    """Adds regime "access": the "neutral" permit market, open only to eligible plants (share self.a of entrants)."""

    def plan(self, w, x, regime, eligible, m_limit=None):
        if regime == "access":
            return super().plan(w, x, "neutral" if eligible else "none", eligible, m_limit)
        return super().plan(w, x, regime, eligible, m_limit)

    def block_share(self, b, regime, x):
        if regime == "access":
            t, el = self.blocks_def[b]
            sh = self.types[t]["share"]
            return sh * (self.a if el else 1 - self.a)
        return super().block_share(b, regime, x)


def model(p, a):
    base = build(p, M)
    mod = Restricted.__new__(Restricted)
    mod.__dict__.update(base.__dict__)
    mod.a = a
    return mod


def job(a):
    p = dict(start_params(), **FIXED)
    if a is None:                                   # today's rules, the baseline
        r = build(p, M).solve("current")
    else:
        r = model(p, a).solve("access")
    s = summary(r)
    s["welfare_korean"] = float(s["net_Y"] - s["w"] * min(r["eps_total"], M) * build(p, M).phi)
    s.update(eq_error=float(r["eq_error"]), eps_total=float(r["eps_total"]), access=a)
    return ("today" if a is None else f"{a:.4f}"), s


if __name__ == "__main__":
    e24 = json.load(open(os.path.join(HERE, "results_v9.json")))["e_2024"]
    extra = [float(v) for v in sys.argv[1:]]
    grid = sorted(set([round(e24, 4), 0.25, 0.3, 0.4, 0.5, 0.75, 1.0] + extra))
    with Pool(8) as pool:
        out = dict(pool.map(job, [None] + grid))
    base = out["today"]
    rows = {}
    for k, s in out.items():
        if k == "today":
            continue
        rows[k] = dict(access=s["access"], p=s["x"], p_over_w=s["x"] / s["w"], eq_error=s["eq_error"],
                       eps_used_share=s["eps_total"] / M, users=s["users"],
                       net_Y=s["net_Y"] / base["net_Y"] - 1, welfare_korean=s["welfare_korean"] / base["welfare_korean"] - 1,
                       w=s["w"] / base["w"] - 1)
    json.dump(dict(e_2024=e24, baseline=dict(net_Y=base["net_Y"], welfare_korean=base["welfare_korean"], w=base["w"]),
                   rows=rows), open(os.path.join(HERE, "access_price.json"), "w"), indent=1, default=float)
    print(f"{'access':>8} {'p/w':>7} {'E-9 used':>9} {'users':>7} {'net Y':>9} {'Korean C':>9} {'wage':>8}")
    for k, r in rows.items():
        print(f"{r['access']:8.4f} {r['p_over_w']:7.3f} {r['eps_used_share']:9.3f} {r['users']:7.3f} "
              f"{100 * r['net_Y']:+8.3f}% {100 * r['welfare_korean']:+8.3f}% {100 * r['w']:+7.3f}%")
