"""Multistart check of the baseline calibration (the 10 targets and 9 free parameters of targets_v9.json).
400 random points over the parameter box, then a local search from the best five, independent of v9_best.json.
A diagnostic only: it never writes v9_best.json. Output: multistart_check.json.

  python3 multistart_check.py [DRAWS STARTS ROUNDS]
(The multistart of calibrate_v9.py, saved in multistart.json, was run on the trial that also targeted plant age.)"""
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

from calibrate_v9 import BOUNDS, FIXED, FREE, TARGETS, local_search, safe, start_params
from recal_v10 import experiments

HERE = os.path.dirname(os.path.abspath(__file__))
POS = {"cm", "psi", "lamA", "cfA", "lamB", "cfB", "ce", "sigma_s"}

if __name__ == "__main__":
    draws, starts, rounds = (int(x) for x in (sys.argv[1:4] or (400, 5, 60)))
    say = lambda s: print(s, flush=True)
    rng = np.random.default_rng(2026)
    base = dict(start_params(), **FIXED)
    out = dict(free=FREE, fixed=FIXED, targets=[t["name"] for t in TARGETS], draws=draws, rounds=rounds, starts=[])

    def save():
        for p in (os.path.expanduser("~/multistart_check_backup.json"), os.path.join(HERE, "multistart_check.json")):
            try:
                json.dump(out, open(p, "w"), indent=1, default=float)
            except OSError as e:
                say(f"save failed ({e})")

    with Pool(8) as pool:
        pts = []
        for _ in range(draws):
            c = dict(base)
            for k in FREE:
                lo, hi = BOUNDS[k]
                c[k] = float(np.exp(rng.uniform(np.log(lo), np.log(hi)))) if k in POS else float(rng.uniform(lo, hi))
            pts.append(c)
        Ls = np.array([L for L, _ in pool.map(safe, pts)])
        out.update(solved=int((Ls < 50).sum()), best_draw_losses=np.sort(Ls)[:10].tolist())
        say(f"[multistart] {out['solved']} of {draws} solved; best five {np.sort(Ls)[:5].round(3).tolist()}")
        for i in np.argsort(Ls)[:starts]:
            b, L = local_search(dict(pts[i]), float(Ls[i]), rounds, pool, rng, say, f"draw{int(i)}")
            ex = experiments(b, {})
            out["starts"].append(dict(tag=f"draw{int(i)}", start_loss=float(Ls[i]), loss=float(L), **{k: b[k] for k in FREE}, **ex))
            say(f"[multistart] draw{int(i)} DONE loss {Ls[i]:.3f} -> {L:.4f} | price {100 * ex['price']:+.3f}% equal {100 * ex['equal']:+.4f}%")
            save()
    say("MULTISTART DONE")
