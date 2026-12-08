"""Dec 8 figures from the v9 results and the data facts. Run from this folder: python3 figs_v9.py."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

E = "../../hopenhayn_project/eps_model/"
R = json.load(open(E + "results_v9.json"))
PE = json.load(open("../../bunching/premium_evidence.json"))
ML = json.load(open("mlfs_2026h1.json"))
BLUE, ORANGE, AQUA, INK, MUTED, GRID = "#2a78d6", "#eb6834", "#1baf7a", "#1F2A3C", "#5F6876", "#D8DEE8"
plt.rcParams.update({"font.family": "Arial", "font.size": 15, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "legend.frameon": False,
                     "savefig.dpi": 200, "savefig.facecolor": "white"})
C = R["changes"]

# 1. Hiring difficulty by size: survey unfilled Korean manual hires, MLFS shortage rate
fig, (a, b) = plt.subplots(1, 2, figsize=(16, 5.2))
lab = ["1-5", "6-10", "11-30", "31-50", "51+"]
v = [100 * PE["by_korean_workers"][k]["unfilled_manual_aggregate"] for k in ["1-5", "6-10", "11-30", "31-50", "51-plus"]]
bars = a.bar(lab, v, color=BLUE, width=0.6)
for r_, x in zip(bars, v):
    a.text(r_.get_x() + r_.get_width() / 2, x + 1, f"{x:.0f}%", ha="center", fontsize=14)
a.set_title("Planned Korean manual hires left unfilled\n(EPS survey 2019)", loc="left", fontsize=16)
a.set_ylim(0, 70); a.grid(axis="x", visible=False)
a.set_xlabel("Korean workers at the firm"); a.set_ylabel("Planned hires left unfilled (%)")
ms = ML["manufacturing_by_size"]
labs = list(ms)
v2 = [ms[k]["shortage_rate"] for k in labs]
bars = b.bar(labs, v2, color=ORANGE, width=0.6)
for r_, x in zip(bars, v2):
    b.text(r_.get_x() + r_.get_width() / 2, x + 0.1, f"{x:.1f}%", ha="center", fontsize=14)
b.set_title("Labor shortage rate, all manufacturing plants\n(Ministry establishment survey 2026)", loc="left", fontsize=16)
b.set_ylim(0, 5); b.grid(axis="x", visible=False)
b.set_xlabel("Regular workers at the plant"); b.set_ylabel("Labor shortage rate (%)")
fig.tight_layout(w_pad=3); fig.savefig("fig_hiring.png"); plt.close(fig)

# 2. Why caps rarely bind: EPS workers a plant wants (all manual work) vs its legal cap
p = R["params"]
r = p["lamB"] ** (1 / (1 - p["rho"]))
h = np.arange(1, 151)
want = r * h
cap24 = np.select([h <= 10, h <= 50, h <= 100, h <= 150], [h + 10, np.minimum(30, 2 * h), 35, 40], 50)
cap19 = np.select([h <= 5, h <= 10, h <= 30, h <= 50, h <= 100, h <= 150], [5, 7, 10, 12, 15, 20], 25)
fig, ax = plt.subplots(figsize=(15, 5.4))
ax.plot(h, want, color=INK, lw=2.5, label=f"EPS workers a manual-intensive plant wants (≈ {r:.2f} × core Koreans)")
ax.step(h, cap24, where="post", color=BLUE, lw=2.5, label="2024 legal cap")
ax.step(h, cap19, where="post", color=ORANGE, lw=2.5, label="2019 legal cap")
def first_bind(cap):
    hit = want > cap
    return int(h[np.argmax(hit)]) if hit.any() else None
x24, x19 = first_bind(cap24), first_bind(cap19)
for x, c, t in [(x24, BLUE, "2024 cap binds\nfrom about %s" % x24), (x19, ORANGE, "2019 cap binds\nfrom about %s" % x19)]:
    if x is None:
        continue
    ax.axvline(x, color=c, ls=":", lw=1.5)
    ax.text(x + 2, 72 if c == BLUE else 55, t, color=c, fontsize=13)
ax.set_xlabel("Core Korean workers (no Korean manual workers)", fontsize=15)
ax.set_ylabel("EPS workers", fontsize=15)
ax.set_ylim(0, 85); ax.legend(loc="upper left", fontsize=14, frameon=True, facecolor="white", edgecolor="none", framealpha=1)
fig.tight_layout(); fig.savefig("fig_why_caps.png"); plt.close(fig)

# 3. Quota size and welfare
qs = sorted(C["quota"], key=float)
x = np.arange(len(qs) + 1)
labels = [f"×{q}" for q in qs[:2]] + ["today"] + [f"×{q}" for q in qs[2:]]
net = [100 * C["quota"][q]["net_Y"] for q in qs[:2]] + [0] + [100 * C["quota"][q]["net_Y"] for q in qs[2:]]
kw = [100 * C["quota"][q]["welfare_korean"] for q in qs[:2]] + [0] + [100 * C["quota"][q]["welfare_korean"] for q in qs[2:]]
fig, ax = plt.subplots(figsize=(15, 5.4))
W = 0.38
for vals, off, c, l in [(net, -W / 2, BLUE, "Net output (everyone)"), (kw, W / 2, AQUA, "Korean households' consumption")]:
    bars = ax.bar(x + off, vals, W - 0.04, color=c, label=l)
    for r_, vv in zip(bars, vals):
        if abs(vv) > 0.01:
            ax.text(r_.get_x() + r_.get_width() / 2, vv + (0.15 if vv > 0 else -0.45), f"{vv:+.1f}%".replace("-", "−"), ha="center", fontsize=13)
ax.axhline(0, color=INK, lw=1)
ax.set_xticks(x, labels, fontsize=15); ax.set_xlabel("E-9 workers relative to today (same rules; the eligible share adjusts)", fontsize=15)
ax.set_ylabel("Change vs today (%)", fontsize=15); ax.grid(axis="x", visible=False)
ax.legend(loc="upper left", fontsize=14)
fig.tight_layout(); fig.savefig("fig_quota.png"); plt.close(fig)

# 4. Summary: what each change is worth
items = [("Equal limit\n(no size link)", C["equal_vs_2024"]["net_Y"], C["equal_vs_2024"]["welfare_korean"]),
         ("Best cap tilt" + ("" if max(v["net_Y"] for v in C["tilt"].values()) > 0 else "\n(none beats today)"), max(v["net_Y"] for v in C["tilt"].values()), max(v["welfare_korean"] for v in C["tilt"].values())),
         ("Permit price\n(open access)", C["price_vs_2024"]["net_Y"], C["price_vs_2024"]["welfare_korean"]),
         ("25% more\nEPS workers", C["quota"]["1.25"]["net_Y"], C["quota"]["1.25"]["welfare_korean"])]
fig, ax = plt.subplots(figsize=(15, 5.4))
x = np.arange(len(items))
for vals, off, c, l in [([100 * i[1] for i in items], -W / 2, BLUE, "Net output (everyone)"), ([100 * i[2] for i in items], W / 2, AQUA, "Korean households' consumption")]:
    bars = ax.bar(x + off, vals, W - 0.04, color=c, label=l)
    for r_, vv in zip(bars, vals):
        ax.text(r_.get_x() + r_.get_width() / 2, vv + (0.03 if vv >= 0 else -0.03), "0.00%" if round(vv, 2) == 0 else f"{vv:+.2f}%".replace("-", "−"),
                ha="center", va="bottom" if vv >= 0 else "top", fontsize=13)
ax.axhline(0, color=INK, lw=1)
lo_s = min(0, 100 * min(min(i[1], i[2]) for i in items))
ax.set_ylim(lo_s - 0.22, 100 * max(max(i[1], i[2]) for i in items) + 0.15)
ax.set_xticks(x, [i[0] for i in items], fontsize=15); ax.set_ylabel("Change vs today (%)", fontsize=15)
ax.grid(axis="x", visible=False); ax.legend(loc="upper left", fontsize=14)
fig.tight_layout(); fig.savefig("fig_summary.png"); plt.close(fig)

# 5. Cap use, EPS firms, 2019 caps: survey against the model
H = json.load(open("../../bunching/cap_use_hist.json"))
D8 = [d for d in json.load(open(E + "tests_data.json"))["items"] if d.get("numbers")][0]["numbers"]
hist = R["runs"]["hist_2019"]
survey = 100 * np.array(list(H["bins"].values()))
model = 100 * np.array(hist["share"])
short = ["0–10%", "10–20%", "20–30%", "30–40%", "40–50%", "50–60%", "60–70%", "70–80%", "80–90%", "90–99%", "100%\n(at cap)", "over\n100%"]
xx = np.arange(len(short))
fig, ax = plt.subplots(figsize=(16.0, 5.6))
YMAX = max(52, 1.15 * max(model.max(), survey.max()))
ax.set_ylim(0, YMAX); ax.set_xlim(-0.6, len(short) - 0.4)
ax.axvspan(-0.5, 2.5, color="#d9e0ea", zorder=0); ax.axvspan(9.5, 11.5, color="#d9e0ea", zorder=0)
W2 = 0.4
for vals, off, c, lab in [(survey, -W2 / 2, ORANGE, "Survey: EPS firms in 2019 (772)"), (model, W2 / 2, BLUE, "Our model")]:
    bars = ax.bar(xx + off, vals, W2 - 0.05, color=c, label=lab, zorder=2)
    for r_, v in zip(bars, vals):
        if v >= 0.5:
            ax.text(r_.get_x() + r_.get_width() / 2, v + 0.6, f"{v:.0f}%", ha="center", fontsize=13, color=INK, zorder=3)
ax.text(1.0, YMAX - 1.5, f"Below 30% of the cap\nsurvey {survey[:3].sum():.0f}%, model {model[:3].sum():.0f}%", ha="center", va="top", fontsize=14, color=INK, fontweight="bold")
ax.text(10.5, YMAX - 1.5, f"At or above the cap\nsurvey {survey[10:].sum():.0f}%, model {model[10:].sum():.0f}%", ha="center", va="top", fontsize=14, color=INK, fontweight="bold")
ax.text(10.5, YMAX * 0.55, f"{100 * D8['over_within_1_44']:.0f}% of survey firms\nover 100% are within\nlegal uplifts (×1.2–1.44)", ha="center", va="top", fontsize=12.5, color="#b4491d")
ax.set_xticks(xx, short, fontsize=14)
ax.set_xlabel("Share of its base legal cap a firm uses  (EPS workers ÷ 2019 base cap)", fontsize=15)
ax.set_ylabel("% of firms with at least\none EPS worker", fontsize=15)
ax.grid(axis="x", visible=False); ax.legend(loc="upper center", bbox_to_anchor=(0.55, 1.0), fontsize=15, ncol=2)
fig.tight_layout(); fig.savefig("fig_capuse.png"); plt.close(fig)

# 6. EPS users by total workers (2019 caps): where they are, and their EPS share
S = json.load(open(E + "baseline/survey_binding.json"))
keys = [("0-10", "Under 10"), ("10-20", "10–19"), ("20-50", "20–49"), ("50-100", "50–99"), ("100-200", "100–199"), ("200-300", "200–299")]
ubt, sbt = hist["size"], S["by_total_workers"]
mf = [100 * ubt[k]["share_of_users"] for k, _ in keys]; sf = [100 * sbt[k]["share_of_firms"] for k, _ in keys]
ms = [100 * ubt[k]["eps_share"] for k, _ in keys]; ss = [100 * sbt[k]["eps_share"] for k, _ in keys]
xx = np.arange(len(keys))
fig, (a, b) = plt.subplots(1, 2, figsize=(16.0, 5.4))
for vals, off, c, lab in [(mf, -W2 / 2, BLUE, "Model"), (sf, W2 / 2, ORANGE, "Survey, 2019")]:
    bars = a.bar(xx + off, vals, W2 - 0.05, color=c, label=lab)
    for r_, v in zip(bars, vals):
        a.text(r_.get_x() + r_.get_width() / 2, v + 1.0, f"{v:.0f}", ha="center", fontsize=14, color=INK)
a.set_title("Where EPS firms are (% of EPS firms)", fontsize=18, loc="left"); a.set_ylim(0, max(max(mf), max(sf)) * 1.2); a.grid(axis="x", visible=False)
for vals, c, lab in [(ms, BLUE, "Model"), (ss, ORANGE, "Survey, 2019")]:
    b.plot(xx, vals, color=c, lw=2.2, marker="o", ms=8, label=lab, markeredgecolor="white", markeredgewidth=1.5)
for i in range(len(keys)):
    for v, other, c in ((ms[i], ss[i], BLUE), (ss[i], ms[i], ORANGE)):
        above = v >= other
        b.text(i, v + (2.0 if above else -2.2), f"{v:.0f}", ha="center", va="bottom" if above else "top", fontsize=14, color=c)
b.set_title("EPS share of workers at those firms (%)", fontsize=18, loc="left"); b.set_ylim(0, max(max(ms), max(ss)) * 1.25)
for axx in (a, b):
    axx.set_xticks(xx, [l for _, l in keys], fontsize=15); axx.set_xlabel("Total workers", fontsize=15)
a.legend(loc="upper right", fontsize=16)
fig.tight_layout(w_pad=3); fig.savefig("fig_size.png"); plt.close(fig)

# 7. Cap tilt: change in net output against the tilt S (cap = A * n^S), same eligible plants and E-9 workforce
T8 = json.load(open(E + "v8_tilt.json"))                    # the fit of today's schedule depends on the law only
tl = sorted(((float(k), v["net_Y"]) for k, v in C["tilt"].items()), key=lambda t: t[0])
St, net_t = np.array([t[0] for t in tl]), 100 * np.array([t[1] for t in tl])
pr = 100 * C["price_vs_2024"]["net_Y"]
fig, ax = plt.subplots(figsize=(14, 5.6))
ax.axhline(0, color=INK, lw=1)
ax.axhline(pr, color=ORANGE, ls="--", lw=2)
ax.text(St.min(), pr + 0.012, f"For comparison: a permit price (open access), {pr:+.2f}%", color="#b4491d", fontsize=14)
ax.plot(St, net_t, color=BLUE, lw=2.5, marker="o", ms=8, markeredgecolor="white", markeredgewidth=1.5, zorder=3)
lo = min(net_t.min(), 0) - 0.12
for sv, lab in [(0.0, "Equal limit\n(S = 0)"), (T8["fit_today"]["S"], f"Today's schedule\n(S ≈ {T8['fit_today']['S']:.2f})")]:
    ax.axvline(sv, color=MUTED, ls=":", lw=1.5)
    ax.text(sv + 0.03, lo + 0.02, lab, fontsize=13, color=MUTED, va="bottom")
ax.text(St.min(), max(net_t.max(), 0) + 0.03, "← small plants get bigger caps", fontsize=13, color=MUTED)
ax.text(St.max(), max(net_t.max(), 0) + 0.03, "large plants get bigger caps →", fontsize=13, color=MUTED, ha="right")
ax.set_ylim(lo, max(pr, net_t.max()) + 0.08)
ax.set_xlabel("Tilt S of the cap schedule  (cap = A × Korean workers^S;  A keeps total EPS at today's level)", fontsize=14)
ax.set_ylabel("Change in net output vs today (%)", fontsize=14); ax.grid(axis="x", visible=False)
fig.tight_layout(); fig.savefig("fig_tilt.png"); plt.close(fig)

json.dump(dict(bind_from_2024=x24, bind_from_2019=x19, eps_per_core=float(r), tilt_today_S=T8["fit_today"]["S"],
               tilt_today_A=T8["fit_today"].get("A")), open("figs_v9_facts.json", "w"), indent=1)
print("figures written; caps bind from", x24, "(2024) and", x19, "(2019) core Koreans")
