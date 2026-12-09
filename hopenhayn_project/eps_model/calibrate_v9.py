"""v9 calibration driven by targets_v9.json. Same model as v8 (eps_model_v8.py); only the targets, their weights
and the split between free and externally set parameters come from the config file.

  python3 calibrate_v9.py check [params.json]      # moments and loss at a parameter file (default v9_best or v8_best)
  python3 calibrate_v9.py calib ROUNDS NM_STEPS    # local search + Nelder-Mead; writes v9_best.json, v9_calib.log

A parameter listed under "external" in the config with a value is held at that value; the rest of
NAMES that appear in "free" are estimated.
"""
import json
import os
import sys

import numpy as np

from moments_v9 import book
from run_eps import cap_2019
from run_eps import FIRM
from run_v8 import build, lpy_design, BOUNDS, NAMES as NAMES8

# alpha (returns to scale) and rho_s (persistence of the transitory productivity shock) were fixed inside the
# model builder up to v9; from v10 they are set in targets_v9.json like every other parameter.
NAMES = list(NAMES8) + ["alpha", "rho_s", "z0"]
# z0 (v11, Dec 9): mean of the entrants' log z in stationary s.d.; free, pinned by the census age moments
BOUNDS = dict(BOUNDS, alpha=(0.5, 0.9), rho_s=(0.3, 0.99), z0=(-3.0, 2.0))

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "targets_v9.json")))
EPS = CFG["quota"]["eps_share_of_workers"]
M = EPS / (1 - EPS)
EPS19 = CFG.get("quota_2019", CFG["quota"])["eps_share_of_workers"]
M19 = EPS19 / (1 - EPS19)                 # the 2019 economy has its own E-9 stock
FREE = [k for k in CFG["free"] if k in NAMES]
FIXED = {k: v["value"] for k, v in CFG["external"].items() if k in NAMES and v.get("value") is not None}
TARGETS = [t for t in CFG["targets"] if t.get("weight", 0) > 0 and t.get("value") is not None]


def start_params():
    for f in ("v9_best.json", "v8_best.json"):
        p = os.path.join(HERE, f)
        if os.path.exists(p):
            d = json.load(open(p))
            return {k: d.get(k, FIRM.get(k)) for k in NAMES}
    raise FileNotFoundError("no starting parameters")


def get(d, key):
    for part in key.split("."):
        d = d[part]
    return d


def moments(p):
    """Books under the 2024 and 2019 caps, plus the Lee-Peri-Yang design under 2019."""
    p = dict(p, **FIXED)
    m24 = build(p, M)
    r24 = m24.solve("current")
    m19 = build(p, M19, cap=cap_2019)
    r19 = m19.solve("current")
    b24, b19 = book(m24, r24), book(m19, r19)
    lp = lpy_design(m19, r19)
    b19["lpy"] = lp
    b19["slope_lpy"] = (lp["slope_bins"] + lp["slope_cubic"]) / 2
    eq = max(r24["eq_error"], r19["eq_error"])
    types = min(min(r24["type_share"]), min(r19["type_share"]))
    return {2024: b24, 2019: b19, "eq_error": eq, "min_type_share": types}


def loss(mo):
    if mo["eq_error"] > 0.05 or mo["min_type_share"] < 0.03:
        return 50.0
    L = 0.0
    for t in TARGETS:
        v = get(mo[t["caps"]], t["moment"])
        L += t["weight"] * ((v - t["value"]) / t["value"]) ** 2
    return float(L)


def safe(p):
    try:
        mo = moments(p)
        return loss(mo), mo
    except Exception:
        return 50.0, None


def show(mo):
    return " ".join(f"{t['name']} {get(mo[t['caps']], t['moment']):.3f}" for t in TARGETS)


if __name__ == "__main__" and sys.argv[1] == "check":
    p = start_params() if len(sys.argv) < 3 else {k: v for k, v in json.load(open(sys.argv[2])).items() if k in NAMES}
    L, mo = safe(p)
    print(f"loss {L:.4f} | free {len(FREE)} params, {len(TARGETS)} targets | fixed {FIXED}")
    for t in CFG["targets"]:
        v = get(mo[t["caps"]], t["moment"])
        tag = "fit" if t in TARGETS else t["status"]
        print(f"  {t['name']:<22} model {v:8.4f}  data {t['value'] if t['value'] is not None else '   -':>8}  [{tag}]")

if __name__ == "__main__" and sys.argv[1] == "calib":
    from multiprocessing import Pool
    from scipy.optimize import minimize
    best = start_params()
    rng = np.random.default_rng(23)
    best_L, mo = safe(best)
    log = open(os.path.join(HERE, "v9_calib.log"), "a")
    say = lambda s: (print(s, flush=True), log.write(s + "\n"), log.flush())
    say(f"start loss {best_L:.4f} | free {FREE} | fixed {FIXED} | {show(mo) if mo else ''}")
    step, stall = 0.15, 0
    with Pool(8) as pool:
        for i in range(int(sys.argv[2])):
            cands = []
            for _ in range(8):
                c = dict(best)
                for k in FREE:
                    lo, hi = BOUNDS[k]
                    v = best[k] * np.exp(rng.normal(0, step)) if best[k] > 0 else best[k] + rng.normal(0, step / 2)
                    c[k] = float(min(max(v, lo), hi))
                cands.append(c)
            res = pool.map(safe, cands)
            j = int(np.argmin([L for L, _ in res]))
            if res[j][0] < best_L:
                best_L, best, stall = res[j][0], cands[j], 0
                say(f"round {i} (step {step:.3f}): loss {best_L:.4f} | {show(res[j][1])}")
                json.dump(dict(loss=best_L, **dict(best, **FIXED)), open(os.path.join(HERE, "v9_best.json"), "w"), indent=1)
            else:
                stall += 1
                if stall >= 6:
                    step, stall = max(step / 2, 0.02), 0

    def obj(x):
        p = dict(best, **dict(zip(FREE, x)))
        if any(not (BOUNDS[k][0] <= p[k] <= BOUNDS[k][1]) for k in FREE):
            return 50.0
        L, mo = safe(p)
        if L < obj.best:
            obj.best = L
            json.dump(dict(loss=L, **dict(p, **FIXED)), open(os.path.join(HERE, "v9_best.json"), "w"), indent=1)
            say(f"nm: loss {L:.4f} | {show(mo)}")
        return L
    obj.best = best_L
    say("== local search done; Nelder-Mead")
    minimize(obj, [best[k] for k in FREE], method="Nelder-Mead",
             options=dict(maxiter=int(sys.argv[3]), adaptive=True, xatol=1e-4, fatol=1e-5))
    say("DONE")


# ---------------------------------------------------------------------------------------------- multistart (v10)
def local_search(best, best_L, rounds, pool, rng, say, tag, step=0.15):
    """Random local search: 8 candidates a round around the current best, step halves after 6 failures."""
    stall = 0
    for i in range(rounds):
        cands = []
        for _ in range(8):
            c = dict(best)
            for k in FREE:
                lo, hi = BOUNDS[k]
                v = best[k] * np.exp(rng.normal(0, step)) if best[k] > 0 else best[k] + rng.normal(0, step / 2)
                c[k] = float(min(max(v, lo), hi))
            cands.append(c)
        res = pool.map(safe, cands)
        j = int(np.argmin([L for L, _ in res]))
        if res[j][0] < best_L:
            best_L, best, stall = res[j][0], cands[j], 0
            say(f"[{tag}] round {i} (step {step:.3f}): loss {best_L:.4f} | {show(res[j][1])}")
        else:
            stall += 1
            if stall >= 6:
                step, stall = max(step / 2, 0.02), 0
    return best, best_L


if __name__ == "__main__" and sys.argv[1] == "multistart":
    # python3 calibrate_v9.py multistart DRAWS STARTS ROUNDS NM_STEPS
    # 1) DRAWS random points over the whole box (log-uniform for scale parameters); 2) local search from the
    # previous solution and from the best STARTS-1 draws; 3) Nelder-Mead from the best. Every start is saved
    # in multistart.json so the paper can show that the starts reach the same parameters.
    from multiprocessing import Pool
    from scipy.optimize import minimize
    draws, starts, rounds, nm = (int(x) for x in sys.argv[2:6])
    rng = np.random.default_rng(2026)
    log = open(os.path.join(HERE, "v10_calib.log"), "a")
    say = lambda s: (print(s, flush=True), log.write(s + "\n"), log.flush())
    POS = {"cm", "psi", "lamA", "cfA", "lamB", "cfB", "ce", "sigma_s"}
    prev = start_params()
    say(f"=== multistart | free {FREE} | fixed {FIXED} | {len(TARGETS)} targets")
    out = dict(free=FREE, fixed=FIXED, draws=[], starts=[])
    with Pool(8) as pool:
        pts = []
        for _ in range(draws):
            c = dict(prev)
            for k in FREE:
                lo, hi = BOUNDS[k]
                c[k] = float(np.exp(rng.uniform(np.log(lo), np.log(hi)))) if k in POS else float(rng.uniform(lo, hi))
            pts.append(c)
        res = pool.map(safe, pts)
        Ls = np.array([L for L, _ in res])
        say(f"draws: {int((Ls < 50).sum())} of {draws} solved; best five {np.sort(Ls)[:5].round(3).tolist()}")
        out["draws"] = [dict(loss=float(L), **{k: pts[i][k] for k in FREE}) for i, L in enumerate(Ls) if L < 50]
        order = list(np.argsort(Ls)[:starts - 1])
        init = [("previous", prev, safe(prev)[0])] + [(f"draw{int(i)}", pts[i], float(Ls[i])) for i in order]
        for tag, p0, L0 in init:
            say(f"--- start {tag}: loss {L0:.4f}")
            b, L = local_search(dict(p0), L0, rounds, pool, rng, say, tag)
            out["starts"].append(dict(tag=tag, start_loss=float(L0), loss=float(L), **{k: b[k] for k in FREE}))
            json.dump(out, open(os.path.join(HERE, "multistart.json"), "w"), indent=1)
    s = min(out["starts"], key=lambda d: d["loss"])
    best = dict(prev, **{k: s[k] for k in FREE})
    best_L = s["loss"]
    say(f"=== best start {s['tag']} loss {best_L:.4f}; Nelder-Mead")
    json.dump(dict(loss=best_L, **dict(best, **FIXED)), open(os.path.join(HERE, "v9_best.json"), "w"), indent=1)

    def obj(x):
        p = dict(best, **dict(zip(FREE, x)))
        if any(not (BOUNDS[k][0] <= p[k] <= BOUNDS[k][1]) for k in FREE):
            return 50.0
        L, mo = safe(p)
        if L < obj.best:
            obj.best = L
            json.dump(dict(loss=L, **dict(p, **FIXED)), open(os.path.join(HERE, "v9_best.json"), "w"), indent=1)
            say(f"nm: loss {L:.4f} | {show(mo)}")
        return L
    obj.best = best_L
    minimize(obj, [best[k] for k in FREE], method="Nelder-Mead",
             options=dict(maxiter=nm, adaptive=True, xatol=1e-4, fatol=1e-5))
    say("DONE")
