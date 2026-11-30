"""Data tests of the model's assumptions: KDI-World Bank EPS survey 2019 (Dong, Lee and Yang 2024
replication file, kept outside the repository in ~/EPS_data; aggregates only), the 2024 census size
histogram (~/MDIS_data, aggregates only) and public releases. Writes tests_data.json.
  python3 tests_data.py"""
import csv
import json
import os

import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
df = pd.read_stata(os.path.expanduser("~/EPS_data/eps.dta"), convert_categoricals=False)
num = lambda c: pd.to_numeric(df[c], errors="coerce")
PE = json.load(open(os.path.join(HERE, "..", "..", "bunching", "premium_evidence.json")))
items = []

# ---- D1 premium is a cost, not pay
rows = PE["by_korean_workers"]
tab = "| Korean workers | " + " | ".join(rows) + " |\n|---|" + "---|" * len(rows)
tab += "\n| Planned Korean manual hires not filled | " + " | ".join(f"{100 * r['unfilled_manual_aggregate']:.0f}%" for r in rows.values()) + " |"
tab += "\n| Korean ÷ EPS monthly wage (median) | " + " | ".join(f"{r['wage_ratio_korean_to_eps_median']:.2f}" for r in rows.values()) + " |"
items.append(dict(
    title="D1. The extra cost of Korean manual workers is a real cost, not higher pay (survey Q4, Q6, Q13)",
    text=(f"If small plants paid Korean workers more, the premium would be a transfer and the permit-price gain would mostly vanish "
          f"(+0.02% when the premium is treated as pay). The survey shows the opposite pattern: the unfilled share falls steeply with "
          f"size while the Korean-to-EPS wage ratio is flat. {100 * PE['share_with_difficulty']:.0f}% of firms that tried to hire Koreans had "
          f"difficulty; the main reason was no applicants ({100 * PE['reason_no_applicants']:.0f}%), not cost ({100 * PE['reason_labor_cost']:.0f}%)."),
    table=tab,
    verdict="Supported. The difficulty shows up as empty jobs, not wages, so treating the premium as a resource cost is consistent with the data. "
            "Its money size (ψ) is not measured directly and stays calibrated."))

# ---- D2 the premium falls with size: xi
items.append(dict(
    title="D2. How fast the premium falls with size, ξ (survey Q4)",
    text=(f"Slope of log unfilled share on log(1 + Korean workers): {PE['slope_log_unfilled_on_log_1_plus_n']['aggregate']:.2f} "
          f"(totals within each band) and {PE['slope_log_unfilled_on_log_1_plus_n']['firm_mean']:.2f} (each firm counted equally). "
          "The Ministry labour force survey (2026 H1, manufacturing, all occupations) gives shortage rates of 4.0%, 3.0% and 2.0% "
          "for plants with under 5, 10–29 and 100–299 workers, a flatter slope of about 0.18."),
    verdict="ξ is now set to 0.50 from the survey totals (v8 had calibrated 0.59). Test S in the model section reruns everything at 0.22."))

# ---- D3 same jobs: perfect substitutes
ct = pd.crosstab(num("q13_2a"), num("q13_2b"))
prod_both = float(ct.loc[4, 4] / ct.values.sum()) if 4 in ct.index and 4 in ct.columns else float("nan")
eps_prod = float(ct.loc[4].sum() / ct.values.sum())
kor_prod = float(ct[4].sum() / ct.values.sum())
tasks = {31: "Reading", 32: "Writing", 33: "Arithmetic", 34: "Heavy physical work", 35: "Problem solving",
         36: "Presenting, persuading", 37: "Working with colleagues"}
ttab = "| Task done regularly | EPS workers | Korean workers |\n|---|---|---|"
for q, lab in tasks.items():
    a, b = (num(f"q{q}a") == 1).mean(), (num(f"q{q}b") == 1).mean()
    ttab += f"\n| {lab} | {100 * a:.0f}% | {100 * b:.0f}% |"
items.append(dict(
    title="D3. Korean and EPS manual workers do the same work (survey Q13-2, Q31–37)",
    text=(f"Main job at the same firm: EPS workers mainly in production at {100 * eps_prod:.0f}% of firms, Korean workers at {100 * kor_prod:.0f}%, "
          f"both in production at {100 * prod_both:.0f}%. Tasks done regularly are similar; Korean workers do somewhat more reading, "
          "arithmetic and problem solving, which fits the model's split between core (h) and manual (k) Korean workers. "
          "Dong, Lee and Yang (2024) find that more EPS workers at a firm do not lower its Korean wages and read this as imperfect "
          "substitution. In our model Korean wages are set in the market, so a firm's EPS hiring does not move them under perfect "
          "substitutes either; their finding does not separate the two."),
    table=ttab,
    verdict="Supported for the job content: same occupation, similar tasks. Productivity differs (D4), which test A2 builds in; "
            "test A3 relaxes perfect substitution directly."))

# ---- D4 productivity
q14 = [num(f"q14_{i}") for i in (1, 2, 3)]
items.append(dict(
    title="D4. EPS workers' productivity (survey Q14)",
    text=(f"Productivity of EPS workers with Korean = 100: {q14[0].mean():.1f} (under one year), {q14[1].mean():.1f} (1–2 years), "
          f"{q14[2].mean():.1f} (3–5 years); medians {q14[0].median():.0f}, {q14[1].median():.0f}, {q14[2].median():.0f}. "
          "The model treats an EPS worker as one Korean worker."),
    verdict="Not equal in the data. Test A2 puts the productivity gap and the full cost of an EPS worker into the model."))

# ---- D5 fixed cost
q21 = {c: num(c) for c in ("q21_1", "q21_2", "q21_3", "q21_4")}
items.append(dict(
    title="D5. The fixed cost of using EPS, c_m (survey Q21)",
    text=(f"Medians: one-off entry cost {q21['q21_1'].median():.0f}만원, dorm and meals {q21['q21_2'].median():.0f}만원 a month, "
          f"insurance {q21['q21_3'].median():.0f}만원 a month, culture {q21['q21_4'].median():.0f}만원 a year. "
          "Spread over a 3-year permit, the one-off cost is about 0.3% of a Korean worker's annual wage; the calibrated c_m is far larger. "
          "Setting c_m to the money cost alone puts EPS into the smallest plants (test A6)."),
    verdict="Money costs are a lower bound. c_m stays calibrated (matched mainly by the size of EPS firms) and is read as "
            "mostly non-money: management time, the dorm obligation and paperwork. Stated as an assumption."))

# ---- D6 external parameters
rows_ = {int(r[0]): r for r in csv.reader(open(os.path.expanduser("~/MDIS_data/agg_mfg_size_hist.csv"))) if r[0] != "year"}
r = rows_[2024]
c = np.array([int(x) for x in r[4:]], float)
big = int(r[1]) - int(r[3]) - c.sum()
N = np.arange(1, 1001)
w_, x_ = c[N >= 50], N[N >= 50]
nll = lambda z: -(w_ @ np.log(((x_ - 0.5) / 49.5) ** -z - ((x_ + 0.5) / 49.5) ** -z) + big * (-z * np.log(1000.5 / 49.5)))
zeta = minimize_scalar(nll, bounds=(0.5, 4), method="bounded").x
items.append(dict(
    title="D6. Parameters now set from outside the model",
    text=("| Parameter | Value | Source |\n|---|---|---|\n"
          "| ρ (core vs manual) | 0.333 | Elasticity of substitution 1.5 between more and less educated workers, Ciccone and Peri (2005) |\n"
          "| ξ (premium falls with size) | 0.50 | Survey Q4 slope (D2) |\n"
          "| δ (exit floor) | 0.6% | Statistics Korea 기업생멸행정통계 (Oct 22, 2026), table 1.3: enterprises with 50+ workers, 210 exits in 2024 out of 35,676 |\n"
          f"| γ (productivity tail) | 4.52 | Census 2024 size tail of plants with 50+ workers, ζ = {zeta:.2f} (censored maximum likelihood); γ = ζ / (1 − α) |"),
    verdict=f"Each is now pinned by a source. Free parameters fall from 13 to 9, against 8 targets now and 13 once the Ministry data arrive. "
            "The v8 calibration had chosen γ = 4.56 by itself, close to the census tail, which supports the earlier fit."))

# ---- D7 rationing and the quota
items.append(dict(
    title="D7. Is EPS rationed, and is the quota used? (public sources)",
    text=("The model's quota is the actual E-9 stock in manufacturing at the end of 2024 (219,507 workers), so it is used by construction. "
          "The real assumption is excess demand: more plants want EPS workers than get them (model: 22% of plants are eligible; "
          "the model's allocation rate, users over plants that would use EPS, is in `results_v9.json`). Public evidence is mixed: "
          "allocation rounds in 2025–26 report manufacturing as the most oversubscribed sector, while a union statement says only "
          "70,460 permits (47%) were issued against the 2024 plan of 165,000."),
    verdict="Plausible but not yet tested with numbers. Ministry item 4 (applications against allocations) decides it."))

pending = [
    dict(what="Do caps bind in 2024?", item="Ministry item 3 (cap use by size)", why="The model says 1–2% of users are at their 2024 cap; test A4 shows what changes if more are."),
    dict(what="How rationed is access?", item="Ministry item 4 (applications and allocations)", why="Pins the eligible share e separately from the manual-intensive share."),
    dict(what="Do EPS users close less often?", item="Ministry item 7 (exits by E-9 status)", why="The model's users exit much less than non-users."),
    dict(what="What share of plants is manual-intensive?", item="Ministry item 10 (KSCO 7–9 shares)", why="The public labour force survey report has no manufacturing-by-occupation table."),
    dict(what="Premium by size", item="Ministry item 11 (Korean recruitment before applying)", why="A direct check of ξ on the whole population."),
    dict(what="Wages by size", item="Ministry item 12", why="Repeats D1 on the whole population."),
]
json.dump(dict(items=items, pending=pending, zeta_census=float(zeta)), open(os.path.join(HERE, "tests_data.json"), "w"), indent=1, ensure_ascii=False)
print("zeta", zeta, "eps prod", eps_prod, "kor prod", kor_prod, "both", prod_both)
