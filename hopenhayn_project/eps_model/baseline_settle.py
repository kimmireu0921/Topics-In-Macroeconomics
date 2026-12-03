"""Convergence check of the baseline: the same RESUME search rule as recal_v10.py, started from v9_best.json.
A diagnostic only: it never writes v9_best.json. Output: baseline_settle.json."""
import json
import os
from multiprocessing import Pool

from recal_v10 import FREE, HERE, experiments, recalibrate

if __name__ == "__main__":
    best = json.load(open(os.path.join(HERE, "v9_best.json")))
    say = lambda s: print(s, flush=True)
    with Pool(8) as pool:
        p, L, L0, mo = recalibrate("baseline_settle", {}, pool, say, {k: best[k] for k in FREE})
    ex = experiments(p, {})
    out = dict(loss=L, loss_start=L0, fit=mo, params={k: p[k] for k in FREE}, **ex)
    json.dump(out, open(os.path.expanduser("~/baseline_settle_backup.json"), "w"), indent=1, default=float)
    json.dump(out, open(os.path.join(HERE, "baseline_settle.json"), "w"), indent=1, default=float)
    say(f"[baseline_settle] DONE loss {L0:.4f} -> {L:.4f} | price {100 * ex['price']:+.3f}% equal {100 * ex['equal']:+.4f}%")
    say("BASELINE DONE")
