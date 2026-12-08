"""Dec 8 figures from data only (Ministry reply of Nov 30, 2026, and the KDI-World Bank EPS survey 2019 aggregates).
Nothing here uses model output. Run from this folder: python3 figs_data.py.

  fig_e9_trend.png     E-9 workers in manufacturing, 2015-2025                 (Ministry reply, item 2)
  fig_caps.png         the three legal cap schedules, 2015-2025               (Ministry reply, annex 1)
  fig_cap_rise.png     2023 cap increase and E-9 workers per workplace, levels (Ministry reply, item 2 and annex 1)
  fig_quota_fill.png   manufacturing quota against permits issued             (Ministry reply, items 4 and 5)
  fig_map.png          E-9 workplaces by region, 2025                         (Ministry reply, annex 2)
  fig_hiring_bars.png  unfilled planned Korean hires by firm size             (survey Q4, bunching/premium_evidence.json)
  fig_wage_ratio.png   Korean / EPS monthly wage by firm size                 (survey Q13, same file)
Map outline: southkorea-maps, KOSTAT 2013 provinces (geo/korea_provinces_2013.json).
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import PatchCollection
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Polygon

MIN = json.load(open("../../data_requests/ministry_response_2026-11-30.json"))
REG = json.load(open("../../data_requests/ministry_annex2_regions.json"))
PE = json.load(open("../../bunching/premium_evidence.json"))["by_korean_workers"]
GEO = json.load(open("geo/korea_provinces_2013.json"))
BLUE, ORANGE, AQUA, INK, MUTED, GRID = "#2a78d6", "#eb6834", "#1baf7a", "#1F2A3C", "#5F6876", "#D8DEE8"
plt.rcParams.update({"font.family": "Arial", "font.size": 16, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "axes.axisbelow": True, "legend.frameon": False,
                     "savefig.dpi": 200, "savefig.facecolor": "white"})
COVID = dict(color="#d9e0ea", zorder=0)


def covid(ax, x0, x1, y):
    ax.axvspan(x0, x1, **COVID)
    ax.text((x0 + x1) / 2, y, "COVID\nentry stop", ha="center", va="top", fontsize=13, color=MUTED)


# 1. E-9 workers in manufacturing, 2015-2025
wk = MIN["e9_workers_mfg"]
ys = sorted(wk)
x, v = np.array([int(y) for y in ys]), np.array([wk[y] / 1000 for y in ys])
fig, ax = plt.subplots(figsize=(8.6, 6.2))
covid(ax, 2019.5, 2021.5, 262)
ax.plot(x, v, color=BLUE, lw=3, marker="o", ms=8, zorder=3)
for y in (2015, 2019, 2021, 2025):
    i = list(x).index(y)
    ax.annotate(f"{v[i]:.0f}k", (y, v[i]), textcoords="offset points", xytext=(0, 12 if y != 2021 else -26), ha="center", fontsize=15)
ax.set_ylim(0, 270); ax.set_xticks(x[::2]); ax.grid(axis="x", visible=False)
ax.set_title("E-9 workers in manufacturing (thousands, year-end)", loc="left", fontsize=17)
fig.tight_layout(); fig.savefig("fig_e9_trend.png"); plt.close(fig)

# 2. The legal cap schedules (base caps by insured Korean workers n), annex 1
n = np.arange(1, 300)
old = np.select([n <= 5, n <= 10, n <= 30, n <= 50, n <= 100, n <= 150, n <= 200], [5, 7, 10, 12, 15, 20, 25], 30)
mid = np.select([n <= 10, n <= 50, n <= 100, n <= 150, n <= 200], [np.minimum(n + 5, 9), np.minimum(15, n), 17, 20, 25], 30)
new = np.select([n <= 10, n <= 50, n <= 100, n <= 150, n <= 200], [n + 10, np.minimum(30, 2 * n), 35, 40, 50], 60)
fig, ax = plt.subplots(figsize=(16, 5.6))
ax.step(n, old, where="post", color=ORANGE, lw=3, label="2015 to Sept 2022 (our 2019 survey firms)")
ax.step(n, mid, where="post", color=MUTED, lw=2, ls="--", label="Sept 2022 to Sept 2023")
ax.step(n, new, where="post", color=BLUE, lw=3, label="From Sept 2023 (2024 in our model)")
for xx, c, t, off in [(5, BLUE, "5 Koreans: up to 15\n(3 per Korean)", (40, 70)), (200, BLUE, "200 Koreans: up to 50\n(1 per 4 Koreans)", (14, 8))]:
    ax.plot(xx, new[xx - 1], "o", color=c, ms=9, zorder=4)
    ax.annotate(t, (xx, new[xx - 1]), textcoords="data" if xx == 5 else "offset points", xytext=(18, 44) if xx == 5 else off,
                fontsize=14, color=INK,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=1) if xx == 5 else None)
ax.set_xlabel("Insured Korean workers at the plant"); ax.set_ylabel("Most E-9 workers allowed")
ax.set_xlim(0, 300); ax.set_ylim(0, 66); ax.legend(loc="lower right", fontsize=14); ax.grid(axis="x", visible=False)
fig.tight_layout(); fig.savefig("fig_caps.png"); plt.close(fig)

# 3. The 2023 cap rise against E-9 workers per workplace, in levels (Dec 8, 2026: Prof. Hur found the 2019 = 100 index
#    misleading, since it made the +18% rise look flat). Two panels, each on its own scale, both in workers.
YS = [str(y) for y in range(2019, 2026)]
per = np.array([MIN["e9_workers_mfg"][y] / MIN["e9_workplaces_mfg"][y] for y in YS])
sched = {y: old for y in ("2019", "2020", "2021")} | {"2022": mid} | {y: new for y in ("2023", "2024", "2025")}
xs = np.array([int(y) for y in YS])
fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 5.6), gridspec_kw=dict(width_ratios=[1, 1], wspace=0.28))
for a in (a1, a2):
    a.axvspan(2019.6, 2021.4, **COVID); a.grid(axis="x", visible=False); a.set_xlim(2018.7, 2025.5)
for size, ls in ((20, "-"), (10, "--"), (5, ":")):
    lev = np.array([sched[y][size - 1] for y in YS])
    a1.step(xs, lev, where="post", color=BLUE, lw=3, ls=ls)
    a1.text(2025.45, lev[-1], f"{size} Koreans: {lev[0]} → {lev[-1]}", ha="right", va="bottom", fontsize=14, color=INK)
a1.text(2020.5, 1.5, "COVID\nentry stop", ha="center", fontsize=13, color=MUTED)
a1.set_title("Legal cap for a plant with 5, 10 or 20 Korean workers", loc="left", fontsize=16)
a1.set_ylabel("Most E-9 workers allowed"); a1.set_ylim(0, 34)
a2.plot(xs, per, color=ORANGE, lw=3, marker="o", ms=8)
for x, v in zip(xs, per):
    a2.annotate(f"{v:.2f}", (x, v), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=13, color=INK)
i19, i24 = YS.index("2019"), YS.index("2024")
a2.text(2023.0, 1.2, f"2019 to 2024: +{100 * (per[i24] / per[i19] - 1):.0f}%", fontsize=15, color=INK)
a2.text(2020.5, 0.3, "COVID\nentry stop", ha="center", fontsize=13, color=MUTED)
a2.set_title("E-9 workers per manufacturing workplace", loc="left", fontsize=16)
a2.set_ylabel("E-9 workers per workplace"); a2.set_ylim(0, 6.5)
fig.tight_layout(); fig.savefig("fig_cap_rise.png"); plt.close(fig)

# 4. Manufacturing quota against permits issued
QY = sorted(MIN["mfg_quota"])
q = np.array([MIN["mfg_quota"][y] / 1000 for y in QY]); iss = np.array([MIN["mfg_new_permits_issued"][y] / 1000 for y in QY])
xq = np.arange(len(QY))
fig, ax = plt.subplots(figsize=(16, 5.4))
covid(ax, xq[QY.index("2020")] - 0.5, xq[QY.index("2021")] + 0.5, 88)
ax.bar(xq - 0.2, q, 0.38, color="#c9d6e8", label="Manufacturing quota", zorder=2)
ax.bar(xq + 0.2, iss, 0.38, color=BLUE, label="New permits issued", zorder=2)
for i, y in enumerate(QY):
    f = MIN["mfg_new_permits_issued"][y] / MIN["mfg_quota"][y]
    ax.text(i, max(q[i], iss[i]) + 1.5, f"{100 * f:.0f}%", ha="center", fontsize=14, fontweight="bold" if y in ("2024", "2025") else None,
            color=ORANGE if y in ("2024", "2025") else INK)
ax.set_xticks(xq, QY); ax.set_ylim(0, 90); ax.set_ylabel("Thousands"); ax.grid(axis="x", visible=False)
ax.legend(loc="upper left", fontsize=14)
ax.text(0.995, 0.97, "% = issued ÷ quota", transform=ax.transAxes, ha="right", va="top", fontsize=14, color=MUTED)
fig.tight_layout(); fig.savefig("fig_quota_fill.png"); plt.close(fig)

# 5. Map: E-9 workplaces by region, 2025 (all industries; Gwangju and Jeollanam-do reported together)
KO = {"Jeju-do": "제주", "Gyeongsangnam-do": "경남", "Gyeongsangbuk-do": "경북", "Jeollanam-do": "전남광주", "Gwangju": "전남광주",
      "Jeollabuk-do": "전북", "Chungcheongnam-do": "충남", "Chungcheongbuk-do": "충북", "Gangwon-do": "강원", "Gyeonggi-do": "경기",
      "Sejongsi": "세종", "Ulsan": "울산", "Daejeon": "대전", "Incheon": "인천", "Daegu": "대구", "Busan": "부산", "Seoul": "서울"}
EN = {"경기": "Gyeonggi", "경남": "Gyeongnam", "전남광주": "Jeonnam + Gwangju", "충남": "Chungnam", "경북": "Gyeongbuk", "충북": "Chungbuk",
      "인천": "Incheon", "전북": "Jeonbuk"}
wp = {k: v["2025"] for k, v in REG["workplaces"].items()}
tot = REG["workplaces_total"]["2025"]
cmap = LinearSegmentedColormap.from_list("b", ["#e9f0fa", "#9cbbe6", BLUE, "#123f7a"])
norm = Normalize(0, np.sqrt(max(wp.values())))
fig, ax = plt.subplots(figsize=(7.2, 8.4))
cent = {}
for f in GEO["features"]:
    key = KO[f["properties"]["name_eng"]]
    g = f["geometry"]
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    patches = [Polygon(np.array(p[0]), closed=True) for p in polys]
    ax.add_collection(PatchCollection(patches, facecolor=cmap(norm(np.sqrt(wp[key]))), edgecolor="white", lw=0.8))
    big = max(polys, key=lambda p: len(p[0]))
    cent.setdefault(key, []).append(np.array(big[0]).mean(0))
LABEL_AT = {"경기": (127.2, 37.3), "경남": (128.25, 35.3), "전남광주": (126.9, 34.85), "충남": (126.85, 36.5), "경북": (128.75, 36.3),
            "충북": (127.9, 36.95), "인천": (126.1, 37.55), "전북": (127.1, 35.75)}
for key, (lx, ly) in LABEL_AT.items():
    dark = norm(np.sqrt(wp[key])) > 0.55
    ax.text(lx, ly, f"{EN[key]}\n{wp[key]:,} ({100 * wp[key] / tot:.0f}%)", ha="center", va="center", fontsize=11.5,
            color="white" if dark else INK, fontweight="bold" if key == "경기" else None)
ax.set_xlim(124.5, 130.0); ax.set_ylim(33.0, 38.7); ax.set_aspect(1.2); ax.axis("off")
ax.set_title(f"Workplaces with E-9 workers, end of 2025\n(all industries; total {tot:,})", loc="left", fontsize=15)
fig.tight_layout(); fig.savefig("fig_map.png"); plt.close(fig)

# 6. Unfilled planned Korean hires by firm size, manual and core jobs
BANDS = [("1-5", "1–5"), ("6-10", "6–10"), ("11-30", "11–30"), ("31-50", "31–50"), ("51-plus", "51+")]
man = [100 * PE[k]["unfilled_manual_aggregate"] for k, _ in BANDS]
core = [100 * PE[k]["unfilled_core_aggregate"] for k, _ in BANDS]
xb = np.arange(len(BANDS))
fig, ax = plt.subplots(figsize=(16, 5.6))
b1 = ax.bar(xb - 0.2, man, 0.38, color=BLUE, label="Manual jobs (production, elementary)")
b2 = ax.bar(xb + 0.2, core, 0.38, color="#9cbbe6", label="Core jobs (managers, professionals, clerical)")
for bars, vals in ((b1, man), (b2, core)):
    for r_, val in zip(bars, vals):
        ax.text(r_.get_x() + r_.get_width() / 2, val + 1, f"{val:.0f}%", ha="center", fontsize=14)
ax.set_xticks(xb, [b for _, b in BANDS]); ax.set_xlabel("Korean workers at the firm")
ax.set_ylabel("% of planned hires left unfilled"); ax.set_ylim(0, 65); ax.grid(axis="x", visible=False)
ax.set_title("Each bar: of the Korean workers that firms of this size planned to hire for these jobs, the share they could not hire\n(each bar is a separate share; bars do not add up to 100%)", loc="left", fontsize=14)
ax.legend(loc="upper right", fontsize=14)
fig.tight_layout(); fig.savefig("fig_hiring_bars.png"); plt.close(fig)

# 7. Korean / EPS monthly wage (median ratio) by firm size
wr = [PE[k]["wage_ratio_korean_to_eps_median"] for k, _ in BANDS]
fig, ax = plt.subplots(figsize=(16, 5.2))
ax.axhline(1.0, color=MUTED, lw=1.2)
ax.text(4.35, 1.0, "equal pay", va="bottom", ha="right", fontsize=13, color=MUTED)
ax.plot(xb, wr, color=BLUE, lw=3, marker="o", ms=11)
for i, val in enumerate(wr):
    ax.annotate(f"{val:.2f}", (i, val), textcoords="offset points", xytext=(0, 14), ha="center", fontsize=15)
ax.set_xticks(xb, [b for _, b in BANDS]); ax.set_xlabel("Korean workers at the firm")
ax.set_ylabel("Korean wage ÷ EPS wage (median)"); ax.set_ylim(0.8, 1.4); ax.set_xlim(-0.4, 4.4); ax.grid(axis="x", visible=False)
fig.tight_layout(); fig.savefig("fig_wage_ratio.png"); plt.close(fig)
print("done")
