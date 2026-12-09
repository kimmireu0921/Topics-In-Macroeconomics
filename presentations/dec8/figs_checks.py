"""Dec 8 figures for the fit and the robustness checks. Run from this folder after results_v9.py and recal_v10.py.

  fig_fit.png      model ÷ data − 1 for every target (gray: untargeted, if any)   results_v9.json, targets_v9.json
  fig_robust.png   permit-price gain and equal-limit change under every refitted check  recal_v10.json, tests_v9.json
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

E = "../../hopenhayn_project/eps_model/"
R = json.load(open(E + "results_v9.json"))
CFG = json.load(open(E + "targets_v9.json"))
BLUE, ORANGE, INK, MUTED, GRID = "#2a78d6", "#eb6834", "#1F2A3C", "#5F6876", "#D8DEE8"
plt.rcParams.update({"font.family": "Arial", "font.size": 15, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "legend.frameon": False,
                     "savefig.dpi": 200, "savefig.facecolor": "white"})
B = {2024: R["moments_2024"], 2019: R["moments_2019"]}
LAB = dict(avg_size="Average plant size", share_small="Plants with 1–4 workers", share_50plus="Plants with 50+ workers",
           exit_rate="Exit rate", users="Plants using EPS", eps_share_users="E-9 share at EPS firms",
           users_size="Workers at EPS firms", use_of_cap="Share of the 2019 cap used",
           eps_per_user_2019="E-9 workers per EPS plant, 2019", eps_per_user="E-9 workers per EPS plant, 2024",
           share_age_0_4="Plants aged 0–4", rel_size_age_0_4="Size of plants aged 0–4 ÷ average")


def get(d, key):
    for k in key.split("."):
        d = d[k]
    return d


# 1. Fit: percent gap between model and data
rows = []
for t in CFG["targets"]:
    if t.get("value") is None or t["name"] not in LAB:
        continue
    try:
        m = get(B[t["caps"]], t["moment"])
    except KeyError:
        continue
    rows.append((LAB[t["name"]], m / t["value"] - 1, t.get("weight", 0) > 0))
rows = rows[::-1]
fig, ax = plt.subplots(figsize=(11, 0.46 * len(rows) + 1.1))
ax.axvspan(-10, 10, color="#d9e0ea", zorder=0)
y = np.arange(len(rows))
ax.barh(y, [100 * g for _, g, _ in rows], color=[BLUE if tg else MUTED for _, _, tg in rows], height=0.6)
for yi, (_, g, _) in zip(y, rows):
    ax.text(100 * g + (1 if g >= 0 else -1), yi, ("0%" if round(100 * g) == 0 else f"{100 * g:+.0f}%".replace("-", "−")), va="center",
            ha="left" if g >= 0 else "right", fontsize=15)
ax.set_yticks(y, [r[0] for r in rows]); ax.axvline(0, color=INK, lw=1)
lim = max(45, 100 * max(abs(g) for _, g, _ in rows) + 12)
ax.set_xlim(-lim, lim); ax.set_xlabel("Model ÷ data − 1 (%)   ·   shaded: within ±10%"); ax.grid(axis="y", visible=False)
fig.tight_layout(); fig.savefig("fig_fit.png"); plt.close(fig)

# 2. Robustness: price gain and equal limit under every check
RC = json.load(open(E + "recal_v10.json")) if os.path.exists(E + "recal_v10.json") else {}
TR = json.load(open(E + "tests_v9.json"))["runs"] if os.path.exists(E + "tests_v9.json") else {}
RL = {"R_xi_0.22": "Premium slope ξ = 0.22", "R_sigma_1.4": "Elasticity 1.4", "R_sigma_2.0": "Elasticity 2.0",
      "R_delta_0.003": "Exogenous exit 0.3%", "R_gamma_ccdf": "Pareto tail, other method",
      "R_productivity_mid": "E-9 workers 86% as productive", "R_productivity_low": "E-9 workers 74% as productive",
      "R_sig_e_0.05": "Exit shock 0.05", "R_alpha_0.62": "Returns to scale 0.62", "R_alpha_0.72": "Returns to scale 0.72",
      "R_no_ministry_targets": "Without Ministry targets", "R_rho_s_0.80": "Persistence 0.80", "R_rho_s_0.95": "Persistence 0.95"}
TL = {"A1_redraw_3yr": "Eligibility redrawn", "A3_eta_095": "Imperfect substitutes", "A4_caps_x1.2_uplifts": "Caps × 1.2 (uplifts)",
      "A4_caps_x0.5": "Caps × 0.5", "A5_quota_x0.5": "E-9 workforce × 0.5", "A5_quota_x2": "E-9 workforce × 2"}
pts = [("Baseline", R["changes"]["price_vs_2024"]["net_Y"], R["changes"]["equal_vs_2024"]["net_Y"], "base")]
pts += [(RL.get(k, k), v["price"], v["equal"], "recal") for k, v in RC.items()]
if os.path.exists(E + "results_v9_noage.json"):                     # v10 baseline: z0 = 0, age moments not targeted
    C0 = json.load(open(E + "results_v9_noage.json"))["changes"]
    pts += [("Without age targets", C0["price_vs_2024"]["net_Y"], C0["equal_vs_2024"]["net_Y"], "recal")]
pts += [(lab, TR[k]["price"], TR[k]["equal"], "model") for k, lab in TL.items() if k in TR and "price" in TR[k]]
pts = pts[::-1]
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 0.34 * len(pts) + 1.3), sharey=True, gridspec_kw=dict(width_ratios=[1.5, 1]))
y = np.arange(len(pts))
col = {"base": INK, "recal": BLUE, "model": ORANGE}
for ax, j, title in ((a, 1, "Permit price: net output (%)"), (b, 2, "Equal limit: net output (%)")):
    ax.scatter([100 * p[j] for p in pts], y, c=[col[p[3]] for p in pts], s=70, zorder=3)
    ax.axvline(100 * pts[-1][j] if pts[-1][3] == "base" else 0, color=INK, lw=1, ls=":")
    ax.axvline(0, color=MUTED, lw=1)
    ax.set_title(title, loc="left", fontsize=15.5); ax.grid(axis="y", visible=False)
a.set_yticks(y, [p[0] for p in pts], fontsize=14.5)
b.set_xlim(-0.5, 0.5)
a.scatter([], [], c=BLUE, s=70, label="Parameters refit"); a.scatter([], [], c=ORANGE, s=70, label="Model assumption changed")
fig.legend(loc="lower center", ncol=2, fontsize=14.5, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig("fig_robust.png"); plt.close(fig)
print("figures written;", len(RC), "refit checks,", len([p for p in pts if p[3] == "model"]), "model checks")
