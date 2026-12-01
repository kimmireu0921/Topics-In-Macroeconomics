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
          "The Ministry labor force survey (2026 H1, manufacturing, all occupations) gives shortage rates of 4.0%, 3.0% and 2.0% "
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
          f"| α (returns to scale) | 0.67 | Asturias, Hur, Kehoe and Ruhl (2023), Table 4: one technology for the US, Chile and Korea |\n"
          f"| γ (productivity tail) | {zeta / 0.33:.2f} | Census 2024 size tail of plants with 50+ workers, ζ = {zeta:.2f} (censored maximum likelihood); γ = ζ / (1 − α) |\n"
          "| β (discount factor) | 0.96 | Annual real interest rate of 4% |\n"
          "| σ_ε (exit taste shock) | 0.1 | Smoothing only; 0.05 as robustness |"),
    verdict=("Each is pinned by a source. Ten parameters are calibrated to eleven targets. α and the persistence of the transitory shock "
             "were fixed up to v9 at values from the first model version (0.6916 and 0.8975), which had no source; from v10 α comes from "
             "Asturias, Hur, Kehoe and Ruhl (2023) and the persistence is calibrated to the census age distribution of plants. "
             "The v8 calibration had chosen γ = 4.56 by itself, close to the census tail."))

# ---- D7 rationing and the quota: Ministry reply
MIN = json.load(open(os.path.join(HERE, "..", "..", "data_requests", "ministry_response_2026-11-30.json")))
yrs = [str(y) for y in range(2015, 2026)]
ap, iss = MIN["new_permits_all"]["applied"], MIN["new_permits_all"]["issued"]
q, qi = MIN["mfg_quota"], MIN["mfg_new_permits_issued"]
tab = "| Year | " + " | ".join(yrs) + " |\n|---|" + "---|" * len(yrs)
tab += "\n| Manufacturing permits issued ÷ manufacturing quota | " + " | ".join(f"{100 * qi[y] / q[y]:.0f}%" for y in yrs) + " |"
tab += "\n| New permits issued ÷ applied (all sectors) | " + " | ".join(f"{100 * iss[y] / ap[y]:.0f}%" for y in yrs) + " |"
items.append(dict(
    title="D7. Is EPS rationed? (Ministry reply, Nov 30, 2026, items 4 and 5)",
    text=("The model assumes more plants want EPS workers than get them; the eligible share e clears the E-9 stock. "
          "The Ministry data show two regimes. Up to 2019, and again in 2023, manufacturing permits filled the quota "
          "(99-113%), and in 2016-2017 only 41-61% of applied-for workers were issued: access was rationed. In 2024 and 2025 "
          "the manufacturing quota was not filled (58% and 42%), and about 81% of applications were granted. "
          "The applications count only plants that applied; plants deterred by the rules or by the odds are not in them."),
    table=tab,
    verdict=("Supported for 2019, the year of the survey and of the Lee-Peri-Yang shock design. Not supported as quota rationing "
             "in 2024-25: the binding limit then is who can and does apply (eligibility rules, the recruitment test, the cost of "
             "using EPS), not the quota. In the model, e is therefore read as the share of plants for which EPS is available, "
             "and 'more EPS workers' experiments as wider access, not a larger quota.")))

# ---- D8 cap uplifts: Ministry annex 1 and the survey tail above 100%
kor, e9 = num("korean"), num("q13_1a")
base19 = pd.Series(np.select([kor <= 5, kor <= 10, kor <= 30, kor <= 50, kor <= 100, kor <= 150, kor <= 200],
                             [5, 7, 10, 12, 15, 20, 25], default=30), index=df.index)
use = (e9 / base19)[e9 >= 1]
over = use[use > 1 + 1e-9]
capital = num("aq4").isin([1, 4, 9])[e9 >= 1]          # Seoul, Incheon, Gyeonggi in the standard province order (codes are unlabeled)
up_eff = (e9 / (base19 * np.where(num("aq4").isin([1, 4, 9]), 1.0, 1.2)))[e9 >= 1]
UPL = {"2019": ["식료품", "섬유제품", "고무", "금속가공제품", "기타 기계 및 장비"],
       "2024": ["식료품", "섬유제품", "화학물질", "고무", "금속가공제품", "기타 기계 및 장비", "선박 및 보트"]}
def up_share(year):
    x = pd.read_excel(os.path.join(HERE, "..", "..", "MINISTRY DATA ACQUIRED NOV 30", "[붙임3] 외국인(E-9) 고용사업장 중분류별 현황.xlsx"),
                      sheet_name=year + "년", header=None).dropna(how="all")
    x.columns = ["name", "n"]
    x["short"] = x["name"].astype(str).str.split("_", n=1).str[-1]
    m = x[x["short"].map(lambda n: "제조업" in n or n.startswith(("인쇄 및 기록매체", "산업용 기계 및 장비 수리업", "선박 및 보트 건조업")))]
    u = m[m["short"].map(lambda n: any(k in n for k in UPL[year]))]
    return float(pd.to_numeric(u["n"]).sum() / pd.to_numeric(m["n"]).sum())
items.append(dict(
    title="D8. Cap uplifts and the survey firms above their cap (Ministry annex 1, survey 2019)",
    text=(f"The legal cap is 20% higher in listed industries and root industries, and 20% higher outside Seoul, Incheon and "
          f"Gyeonggi; the two stack (up to 1.44 times the base cap). Listed industries alone hold {100 * up_share('2019'):.0f}% of "
          f"manufacturing E-9 workplaces in 2019 and {100 * up_share('2024'):.0f}% in 2024 (a lower bound: root-industry plants in other "
          f"divisions also qualify). In the survey, {100 * (~capital).mean():.0f}% of EPS firms are outside the capital area. "
          f"Of the {len(over)} survey firms above 100% of the base cap, {100 * (over <= 1.2 + 1e-9).mean():.0f}% are within 1.2 times it "
          f"and {100 * (over <= 1.44 + 1e-9).mean():.0f}% within 1.44 times; their median is {over.median():.2f}. "
          f"Above-cap firms are as common inside the capital area ({100 * (use[capital] > 1 + 1e-9).mean():.1f}%) as outside it "
          f"({100 * (use[~capital] > 1 + 1e-9).mean():.1f}%), so the industry uplift does most of the work. "
          f"Average cap use falls from {100 * use.mean():.1f}% to {100 * up_eff.mean():.1f}% when only the regional uplift is applied."),
    numbers=dict(over_cap_firms=int(len(over)), over_within_1_2=float((over <= 1.2 + 1e-9).mean()), over_within_1_44=float((over <= 1.44 + 1e-9).mean()),
                 over_median=float(over.median()), uplift_industry_share_2019=up_share("2019"), uplift_industry_share_2024=up_share("2024"),
                 noncapital_share_survey=float((~capital).mean()), mean_use_region_uplift=float(up_eff.mean())),
    verdict=("Most of the survey's \"above the cap\" tail is legal: firms with uplifted caps. The model's single base schedule "
             "understates actual caps by about 20% on average, which makes caps bind even less than the model says. "
             "Test A4 reruns the model with caps 1.2 times the base.")))

# ---- D9 the intensive margin: E-9 workers per workplace, 2019 to 2024 (caps roughly doubled in 2023)
wp, wk = MIN["e9_workplaces_mfg"], MIN["e9_workers_mfg"]
items.append(dict(
    title="D9. When caps more than doubled in 2023, did EPS firms fill them? (Ministry items 2 and 14)",
    text=("Manufacturing E-9 workplaces and workers, year-end (our sums of the Ministry's industry tables, KSIC C incl. shipbuilding):\n\n"
          "| Year | " + " | ".join(sorted(wp)) + " |\n|---|" + "---|" * len(wp) +
          "\n| Workplaces | " + " | ".join(f"{wp[y]:,}" for y in sorted(wp)) + " |" +
          "\n| E-9 workers | " + " | ".join(f"{wk[y]:,}" for y in sorted(wp)) + " |" +
          "\n| Workers per workplace | " + " | ".join(f"{wk[y] / wp[y]:.2f}" for y in sorted(wp)) + " |\n\n"
          "The September 2023 schedule multiplied the caps of plants with 1-50 Korean workers by 2.2 to 3 (2019: 5-12 workers; "
          "from 2023: 11-30), and the per-round limit on new permits (3-6 per plant) was abolished in 2023. Supply did not hold "
          "plants back in 2024-25: the manufacturing quota was not filled (D7). Yet workers per E-9 workplace rose only from "
          f"{wk['2019'] / wp['2019']:.2f} to {wk['2024'] / wp['2024']:.2f} (+{100 * (wk['2024'] / wp['2024'] / (wk['2019'] / wp['2019']) - 1):.0f}%) "
          f"and {wk['2025'] / wp['2025']:.2f} in 2025. Caveat: the stock adjusts slowly (permits last about three years), and the "
          "2019-2024 change also reflects demand."),
    verdict="Supports the main result: caps were not the binding limit for most EPS firms. Both years are calibration targets; "
            "the model's 2019-to-2024 change is reported next to the data in TESTS.md.")) 

# ---- D10 mobility of E-9 workers
chg = MIN["workplace_changes_approved_all"]
items.append(dict(
    title="D10. Do EPS workers move between workplaces? (Ministry item 13)",
    text=(f"Approved workplace changes: {chg['2024']:,} in 2024 against {MIN['e9_workers_all']['2024']:,} E-9 workers at year-end "
          f"(all sectors), about {100 * chg['2024'] / MIN['e9_workers_all']['2024']:.0f}% a year. Workers cannot choose their first "
          "workplace, and changes need approval, but a quarter of the stock moves each year."),
    verdict="The model treats EPS workers as allocated by plants' access, not by workers' choice. The mobility figure says the "
            "allocation is not frozen; a price regime that moves workers toward plants that value them is not far from what "
            "workplace changes already do at the margin. Stated as context, not a model input."))

pending = [
    dict(what="Cap use by size, and whether caps bind in 2024", item="Ministry item 3", why="The Ministry does not hold it (부존재). The 2019 survey and the 2019-to-2024 change in workers per workplace (D9) are our evidence."),
    dict(what="Applications and allocations by size", item="Ministry item 4", why="Only totals were disclosed (D7)."),
    dict(what="Exits of EPS users and non-users", item="Ministry items 7 and 8", why="Not held. The closure check stays with Lee, Peri and Yang."),
    dict(what="Size transitions", item="Ministry item 9", why="Not held."),
    dict(what="Share of manual-intensive plants", item="Ministry item 10", why="Not held; the public labor force survey report has no manufacturing-by-occupation table. Stays calibrated."),
    dict(what="Korean recruitment before applying, by size", item="Ministry item 11", why="Not held. The survey's unfilled shares (D2) remain the evidence on ξ."),
    dict(what="Pay of Korean and E-9 workers", item="Ministry item 12", why="Not held. The survey's wage ratio (D1) remains the evidence."),
]
json.dump(dict(items=items, pending=pending, zeta_census=float(zeta)), open(os.path.join(HERE, "tests_data.json"), "w"), indent=1, ensure_ascii=False)
print("zeta", zeta, "eps prod", eps_prod, "kor prod", kor_prod, "both", prod_both)
