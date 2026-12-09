"""Robustness with recalibration (v10). For each alternative assumption, the free parameters are estimated again
on the same targets (random local search from the baseline solution), and the policy experiments are rerun at the
new parameters. This is the standard way to report sensitivity to an externally set parameter: the model is asked
to fit the same data under the alternative value, so the result reflects the assumption, not a worse fit.

  python3 recal_v10.py [NAME,NAME,...]     # all variants by default; writes recal_v10.json, recal_v10.log
Reads v9_best.json (the baseline solution) and targets_v9.json. Uses the variant builder of tests_v9.py.
"""
import json
import os, time
import sys
from multiprocessing import Pool

import numpy as np

from calibrate_v9 import CFG, FREE, FIXED, BOUNDS, M, M19, TARGETS, get, start_params
from eps_model import cap_2024
from moments_v9 import book
from run_eps import cap_2019
from run_v8 import lpy_design, summary
import tests_v9 as T

HERE = os.path.dirname(os.path.abspath(__file__))
ROUNDS = int(os.environ.get("ROUNDS", 30))
# RESUME=1: start each variant from its saved solution in recal_v10.json and search until it settles (CONVERGE
# consecutive rounds with no improvement at the smallest step), up to MAX_ROUNDS. The 30-round results are kept in
# recal_v10_r30.json.
RESUME = os.environ.get("RESUME") == "1"
CONVERGE, MAX_ROUNDS, MIN_STEP = 15, 200, 0.015
ZETA_CCDF = 1.556          # census 2024 CCDF slope above 50 workers (tests_data.py, D6), the alternative tail estimate

VARIANTS = {
    "R_xi_0.22": dict(params=dict(xi=0.22)),
    "R_sigma_1.4": dict(params=dict(rho=round(1 - 1 / 1.4, 4))),
    "R_sigma_2.0": dict(params=dict(rho=0.5)),
    "R_delta_0.003": dict(params=dict(delta=0.003)),
    "R_gamma_ccdf": dict(params=dict(gamma=round(ZETA_CCDF / (1 - FIXED["alpha"]), 3))),
    "R_productivity_mid": dict(pi=T.PI_MID, phi0=T.PHI0),
    "R_productivity_low": dict(pi=T.PI_LOW, phi0=T.PHI0),
    "R_sig_e_0.05": dict(sig_e=0.05),
    # returns to scale +/- 0.05 around AHKR's 0.67; the productivity tail moves with it (gamma = zeta / (1 - alpha))
    "R_alpha_0.62": dict(params=dict(alpha=0.62, gamma=round(1.3929 / 0.38, 3))),
    "R_alpha_0.72": dict(params=dict(alpha=0.72, gamma=round(1.3929 / 0.28, 3))),
    "R_no_ministry_targets":dict(drop=["eps_per_user", "eps_per_user_2019"]),
    # persistence of the transitory shock, held at 0.8975 in the baseline, refit at other values
    "R_rho_s_0.80": dict(params=dict(rho_s=0.80)),
    "R_rho_s_0.95": dict(params=dict(rho_s=0.95)),
    # the census age distribution as an extra target, persistence free: the v10 multistart fit (loss 0.298), not refit here
    "R_age_target": dict(add=["share_age_0_4"], free_extra=["rho_s"], start_file="v10_agetarget_best.json", rounds=0),
}


def make(p, cap, Mx, v, e0=None):
    mod = T.make(p, cap, Mx, v, e0=e0)
    if "sig_e" in v:
        mod.sig_e = v["sig_e"]
    return mod


def targets(v):
    extra = [dict(t, weight=1) for t in CFG["targets"] if t["name"] in v.get("add", [])]
    out = [t for t in TARGETS if t["name"] not in v.get("drop", [])] + extra
    w = v.get("weights", {})                   # optional per-target weights (fit trial after Dec 8)
    return [dict(t, weight=w.get(t["name"], t["weight"])) for t in out]


def fit(p, v):
    """Loss and moments of variant v at parameters p (same moments and weights as calibrate_v9)."""
    try:
        m24 = make(p, cap_2024, M, v)
        r24 = m24.solve("current")
        m19 = make(p, cap_2019, M19, v)
        r19 = m19.solve("current")
        if max(r24["eq_error"], r19["eq_error"]) > 0.05:
            return 50.0, None
        b24, b19 = book(m24, r24), book(m19, r19)
        b19["lpy"] = lpy_design(m19, r19)
        mo = {2024: b24, 2019: b19}
        L = sum(t["weight"] * ((get(mo[t["caps"]], t["moment"]) - t["value"]) / t["value"]) ** 2 for t in targets(v))
        return float(L), {t["name"]: float(get(mo[t["caps"]], t["moment"])) for t in CFG["targets"] if t.get("value") is not None}
    except Exception:
        return 50.0, None


def _fit_item(args):
    return fit(*args)


def experiments(p, v):
    m24 = make(p, cap_2024, M, v)
    r24 = m24.solve("current")
    e0 = float(r24["out"]["x"])
    rp = make(p, cap_2024, M, v).solve("neutral")
    rf = make(p, cap_2024, M, v, e0=e0).solve("flat")
    s0, sp, sf = summary(r24), summary(rp), summary(rf)
    b24 = book(m24, r24)
    return dict(price=float(sp["net_Y"] / s0["net_Y"] - 1), equal=float(sf["net_Y"] / s0["net_Y"] - 1),
                price_as_pay=float((sp["net_Y"] + sp["cost_premium"]) / (s0["net_Y"] + s0["cost_premium"]) - 1),
                e=e0, at_cap_2024=b24.get("at_or_above_cap"), permit_price=float(rp["out"]["x"]))


def recalibrate(name, v, pool, say, saved=None):
    base = dict(start_params(), **FIXED)
    if "start_file" in v:
        base = dict(base, **{k: x for k, x in json.load(open(os.path.join(HERE, v["start_file"]))).items() if k != "loss"})
    if saved:
        base = dict(base, **saved)
    base = dict(base, **v.get("params", {}))
    free = [k for k in FREE if k not in v.get("fix", [])] + v.get("free_extra", [])
    rng = np.random.default_rng(sum(map(ord, name)) + (7919 if saved else 0))
    best = dict(base)
    best_L, mo = fit(best, v)
    say(f"[{name}] start loss {best_L:.4f}")
    start_L, step, stall = best_L, (0.03 if saved else 0.10), 0
    flat = 0                                   # rounds in a row without improvement at the smallest step
    for i in range(MAX_ROUNDS if saved else v.get("rounds", ROUNDS)):
        if saved and flat >= CONVERGE:
            say(f"[{name}] settled after {i} rounds")
            break
        cands = []
        for _ in range(8):
            c = dict(best)
            for k in free:
                lo, hi = BOUNDS[k]
                val = best[k] * np.exp(rng.normal(0, step)) if best[k] > 0 else best[k] + rng.normal(0, step / 2)
                c[k] = float(min(max(val, lo), hi))
            cands.append(c)
        res = pool.map(_fit_item, [(c, v) for c in cands])
        j = int(np.argmin([L for L, _ in res]))
        if res[j][0] < best_L:
            best_L, best, mo, stall, flat = res[j][0], cands[j], res[j][1], 0, 0
            say(f"[{name}] round {i} (step {step:.3f}): loss {best_L:.4f}")
        else:
            stall += 1
            flat += step <= MIN_STEP
            if stall >= 5:
                step, stall = max(step / 2, 0.015), 0
    return best, best_L, start_L, mo


if __name__ == "__main__":
    names = sys.argv[1].split(",") if len(sys.argv) > 1 else list(VARIANTS)
    path = os.path.join(HERE, "recal_v10.json")
    out = json.load(open(path)) if os.path.exists(path) else {}
    log = open(os.path.join(HERE, "recal_v10.log"), "a")
    def say(s):
        print(s, flush=True)
        try:
            log.write(s + "\n"); log.flush()
        except OSError:
            pass                                          # shared folder unreachable: stdout still has it
    def save(out):
        # The repo sits on a shared folder that can time out when the connection drops.
        # Keep a local copy first, then retry the shared-folder write for up to an hour.
        json.dump(out, open(os.path.expanduser(os.environ.get("RECAL_BACKUP", "~/recal_v10_backup.json")), "w"),
                  indent=1, default=float)
        for _ in range(60):
            try:
                json.dump(out, open(path + ".tmp", "w"), indent=1, default=float)
                os.replace(path + ".tmp", path)
                return
            except OSError as e:
                print(f"save failed ({e}); retrying in 60 s", flush=True)
                time.sleep(60)
    with Pool(8) as pool:
        for name in names:
            v = VARIANTS[name]
            saved = out.get(name, {}).get("params") if RESUME else None
            p, L, L0, mo = recalibrate(name, v, pool, say, saved)
            ex = experiments(p, v)
            if saved:
                L0 = out[name].get("loss_before_recal", L0)      # keep the loss before any refit
            out[name] = dict(variant={k: val for k, val in v.items()}, loss=L, loss_before_recal=L0, fit=mo,
                             params={k: p[k] for k in FREE + v.get("free_extra", [])}, **ex)
            say(f"[{name}] DONE loss {L0:.3f} -> {L:.3f} | price {100 * ex['price']:+.3f}% equal {100 * ex['equal']:+.4f}%")
            save(out)
    say("ALL DONE")
