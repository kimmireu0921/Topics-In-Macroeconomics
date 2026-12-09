"""Trial after Prof. Hur's Dec 8 comment that the targeted moments should sit closer to zero.
Refits the nine free parameters from v9_best.json with the two largest gaps (workers at EPS firms, E-9 share at
EPS firms) weighted more, then reports every target's gap and the main experiments. A diagnostic only: it never
writes v9_best.json. Output: fit_trial.json (+ ~/fit_trial_backup.json)."""
import json
import os
import sys
from multiprocessing import Pool

from recal_v10 import FREE, HERE, CFG, experiments, recalibrate

W = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
# v11 (Dec 9): the two largest gaps of the baseline, given as the second argument (default: the v10 pair)
PAIR = sys.argv[2].split(",") if len(sys.argv) > 2 else ["users_size", "eps_share_users"]
if __name__ == "__main__":
    best = json.load(open(os.path.join(HERE, "v9_best.json")))
    say = lambda s: print(s, flush=True)
    v = {"weights": {k: W for k in PAIR}}
    with Pool(8) as pool:
        p, L, L0, mo = recalibrate(f"fit_trial_w{W:g}", v, pool, say, {k: best[k] for k in FREE})
    ex = experiments(p, {})
    gaps = {t["name"]: mo[t["name"]] / t["value"] - 1 for t in CFG["targets"] if t.get("weight", 0) > 0 and t["name"] in mo}
    out = dict(weight=W, weighted=PAIR, loss_weighted=L, loss_weighted_start=L0, loss_equal=sum(g ** 2 for g in gaps.values()), gaps=gaps,
               max_gap=max(abs(g) for g in gaps.values()), fit=mo, params={k: p[k] for k in FREE}, **ex)
    json.dump(out, open(os.path.expanduser("~/fit_trial_backup.json"), "w"), indent=1, default=float)
    json.dump(out, open(os.path.join(HERE, "fit_trial.json"), "w"), indent=1, default=float)
    say(f"[fit_trial] DONE max gap {100 * out['max_gap']:.1f}% | equal-weight loss {out['loss_equal']:.4f}  | "
        f"price {100 * ex['price']:+.3f}% equal {100 * ex['equal']:+.4f}%")
    say("TRIAL DONE")
