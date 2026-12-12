"""Survival of new plants: model against Statistics Korea (Dec 12, 2026). An untargeted check of the young-plant gap.

For the baseline (v9_best.json) and the version without the age targets (v9_best_noage.json), follows each entry cohort
through the stationary 2024 economy and reports the share still alive after 1-7 years and the full age profile.
Data benchmark: a stationary economy with Statistics Korea's survival rates for new manufacturing firms and the
manufacturing exit rate (= entry rate in a steady state) has a share exit * sum_{a=0..4} S_a of plants aged 0-4.
Output: survival_v11.json.   python3 survival_v11.py
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)
sys.argv = sys.argv[:1]
import young_v11  # noqa: F401  (sets recal_v10.make so that z0 is used)
import recal_v10 as R

D = json.load(open(os.path.join(HERE, "../../bunching/survival_kostat.json")))
CA = json.load(open(os.path.join(HERE, "../../bunching/census_age.json")))


def profile(path, A=600):
    p = dict(json.load(open(path)))
    mod = R.make(p, R.cap_2024, R.M, {})
    out = mod.solve("current")["out"]
    W = sum(B["mu"].sum() for B in out["blocks"])
    n = np.zeros(A)
    for B in out["blocks"]:
        g = out["Me"] * B["share"] * mod.nu
        for a in range(A):
            n[a] += g.sum()
            g = (1 - mod.delta) * (mod.P.T @ (B["stay"] * g))
    return dict(survival={str(a): float(n[a] / n[0]) for a in range(1, 8)},
                share_by_age_0_10=[float(x / W) for x in n[:11]], share_age_0_4=float(n[:5].sum() / W))


S = D["manufacturing_survival_2024"]
bench = D["manufacturing_exit_rate_2024p"] * (1 + sum(S[str(a)] for a in range(1, 5)))
res = dict(data=dict(survival=S, stationary_share_age_0_4=bench, census_share_age_0_4=CA["2024"]["share_age_0_4"],
                     plants_2019=CA["2019"]["plants"], plants_2024=CA["2024"]["plants"],
                     plant_growth_2019_2024=CA["2024"]["plants"] / CA["2019"]["plants"] - 1),
           baseline=profile("v9_best.json"), noage=profile("v9_best_noage.json"))
json.dump(res, open("survival_v11.json", "w"), indent=1)
print(json.dumps({k: (v if k == "data" else {"survival": {a: round(s, 3) for a, s in v["survival"].items()}, "share_age_0_4": round(v["share_age_0_4"], 3)}) for k, v in res.items()}, indent=1))
