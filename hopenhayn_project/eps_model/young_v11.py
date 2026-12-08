"""Young plants that grow (Dec 8, 2026; Prof. Hur's suggestion at the final talk). A robustness check, not a new baseline.

Baseline: entrants draw the persistent shock z from its stationary distribution, so young plants do not grow on
average. Here entrants draw log z from a normal with the stationary s.d. but mean z0 * s.d., discretized on the
same Tauchen nodes; x (permanent, Pareto) is drawn as before. With z0 < 0 (the suggestion), z reverts upward over the
first years (half-life ln 0.5 / ln rho_s = 6.4 years at rho_s = 0.8975), so surviving young plants grow. A check at
the baseline parameters (Dec 8) found that z0 < 0 moves both age moments away from the data (fewer and relatively
smaller young plants) and z0 > 0 toward it, so the sign is left free: z0 in [-3, 2].

Two refits from the baseline solution: a broad search (150 rounds, recal_v10's rule from step 0.10), then the
run-until-settled rule from the broad-search result:
  Y_z0_same   z0 free, the same 10 targets          (does the extra freedom tighten the fit?)
  Y_z0_age    z0 free, plus the share of plants aged 0-4 and their relative size as targets
Then the allocation experiments at the new parameters. Never writes v9_best.json. Output: young_v11.json
(a local backup is written to ~/young_v11_backup.json first).

  python3 young_v11.py [Y_z0_same,Y_z0_age]
"""
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.stats import norm

import recal_v10 as R
from calibrate_v9 import FREE, FIXED, BOUNDS
from eps_model import tauchen

HERE = os.path.dirname(os.path.abspath(__file__))
BOUNDS["z0"] = (-3.0, 2.0)
NZ = 11                                                     # Tauchen nodes in the baseline grid (EPSModelV5 default)

_make = R.make


def make(p, cap, Mx, v, e0=None):
    mod = _make(p, cap, Mx, v, e0=e0)
    z0 = p.get("z0")
    if z0 is not None and z0 != 0:
        z, _ = tauchen(p["rho_s"], p["sigma_s"], NZ)
        y = np.log(z)
        sd = p["sigma_s"] / np.sqrt(1 - p["rho_s"] ** 2)
        mid = np.concatenate([[-np.inf], (y[1:] + y[:-1]) / 2, [np.inf]])
        pz = np.diff(norm.cdf((mid - z0 * sd) / sd))
        nx = len(mod.nu) // NZ
        px = mod.nu.reshape(nx, NZ).sum(1)
        mod.nu = np.kron(px, pz / pz.sum())
    return mod


R.make = make                                               # fit() and experiments() in recal_v10 now use it

VARIANTS = {
    "Y_z0_same": dict(free_extra=["z0"], params=dict(z0=0.25), rounds=150),
    "Y_z0_age": dict(free_extra=["z0"], params=dict(z0=1.0), rounds=150, add=["share_age_0_4", "rel_size_age_0_4"]),
}


if __name__ == "__main__":
    names = sys.argv[1].split(",") if len(sys.argv) > 1 else list(VARIANTS)
    path = os.path.join(HERE, "young_v11.json")
    out = json.load(open(path)) if os.path.exists(path) else {}
    log = open(os.path.join(HERE, "young_v11.log"), "a")

    def say(s):
        s = time.strftime("%m-%d %H:%M ") + s
        print(s, flush=True)
        try:
            log.write(s + "\n"); log.flush()
        except OSError:
            pass

    def save():
        json.dump(out, open(os.path.expanduser("~/young_v11_backup.json"), "w"), indent=1, default=float)
        for _ in range(60):
            try:
                json.dump(out, open(path + ".tmp", "w"), indent=1, default=float)
                os.replace(path + ".tmp", path)
                return
            except OSError as e:
                say(f"save failed ({e}); retrying in 60 s")
                time.sleep(60)

    base = dict(R.start_params(), **FIXED)
    L_base, mo_base = R.fit(base, {})
    say(f"baseline loss {L_base:.4f}")
    with Pool(8) as pool:
        for name in names:
            v = VARIANTS[name]
            p1, L1, L0, _ = R.recalibrate(name + "_broad", v, pool, say)          # broad search from the baseline
            out[name + "_broad"] = dict(loss=L1, params={k: p1[k] for k in FREE + ["z0"]})
            save()
            # saved != None switches recalibrate to the run-until-settled rule (MAX_ROUNDS 200, CONVERGE 15)
            p, L, _, mo = R.recalibrate(name, dict(v, params={}), pool, say, {k: p1[k] for k in FREE + ["z0"]})
            ex = R.experiments(p, v)
            out[name] = dict(variant=v, loss=L, loss_start=L0, baseline_loss=L_base, fit=mo, baseline_fit=mo_base,
                             params={k: p[k] for k in FREE + ["z0"]}, **ex)
            say(f"[{name}] DONE loss {L0:.4f} -> {L:.4f} (baseline {L_base:.4f}) | z0 {p['z0']:.3f} | "
                f"price {100 * ex['price']:+.3f}% equal {100 * ex['equal']:+.4f}%")
            save()
    say("ALL DONE")
