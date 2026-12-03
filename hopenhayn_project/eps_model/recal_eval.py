"""Re-run the experiments (permit price, equal limit) at the saved parameters of every refit in recal_v10.json, with the
exact clearing of the E-9 market in eps_model_v8.py. No refitting: parameters, loss and fit are unchanged.

  python3 recal_eval.py [PROCESSES]"""
import json
import os
import sys
from multiprocessing import Pool

from calibrate_v9 import FIXED, start_params
from recal_v10 import HERE, VARIANTS, experiments


def job(item):
    k, r = item
    v = VARIANTS[k]
    return k, experiments(dict(start_params(), **FIXED, **{}) | v.get("params", {}) | r["params"], v)


if __name__ == "__main__":
    path = os.path.join(HERE, "recal_v10.json")
    out = json.load(open(path))
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as pool:
        for k, ex in pool.imap_unordered(job, list(out.items()), chunksize=1):
            print(f"[{k}] price {100 * out[k]['price']:+.3f}% -> {100 * ex['price']:+.3f}% | equal {100 * out[k]['equal']:+.4f}% -> {100 * ex['equal']:+.4f}%", flush=True)
            out[k].update(ex)
    for p in (os.path.expanduser("~/recal_v10_exact_backup.json"), path):
        json.dump(out, open(p, "w"), indent=1, default=float)
    print("RECAL EVAL DONE")
