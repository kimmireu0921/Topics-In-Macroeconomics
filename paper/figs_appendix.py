"""Appendix figures. Run from any folder after hopenhayn_project/eps_model/baseline_v10.py:  python3 figs_appendix.py
  figA_policy.png   hiring by productivity of manual-intensive plants, with and without EPS access   baseline_v10.json"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "../hopenhayn_project/eps_model/baseline_v10.json")))
BLUE, ORANGE, AQUA, GRID = "#2a78d6", "#eb6834", "#1baf7a", "#D8DEE8"
plt.rcParams.update({"font.family": "Times New Roman", "font.size": 13, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "legend.frameon": False, "savefig.dpi": 200})
s = np.array(D["s"])
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
i = (s >= 1.2) & (s <= 8)
for a, key, title in ((ax[0], "manual_eligible", "With access to EPS"), (ax[1], "manual_not", "Without access")):
    P = {v: np.array(D["policies"][key][v]) for v in "hkm"}
    for v, c, lab in (("h", BLUE, "Core Korean workers"), ("k", AQUA, "Korean manual workers"), ("m", ORANGE, "E-9 workers")):
        if v == "m" and key == "manual_not":
            continue
        a.plot(s[i], np.where(P[v][i] > 0.04, P[v][i], np.nan), color=c, lw=2, marker="o", ms=3, label=lab)
    a.set_xscale("log"); a.set_yscale("log"); a.set_title(title, loc="left", fontsize=14)
    a.set_xlabel("Productivity s (log scale)"); a.set_xticks([1.5, 2, 3, 4, 6, 8], ["1.5", "2", "3", "4", "6", "8"]); a.minorticks_off(); a.set_ylim(0.04, 1000)
ax[0].set_ylabel("Workers (log scale)"); ax[0].legend(loc="upper left", fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "figA_policy.png")); print("figA_policy.png")
